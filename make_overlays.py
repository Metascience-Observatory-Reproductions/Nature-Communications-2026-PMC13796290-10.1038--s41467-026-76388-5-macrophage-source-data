"""Compare the Source Data values with the published figure panels that plot them.

For each panel below, the script renders the panel from the article PDF or the Supplementary
Information PDF (both kept in sources/, not committed), finds the plotted dots (coloured disks)
in each group's column, converts their centres to axis units with the panel's own tick marks, and
pairs them with the Source Data values of that group (source_data_values.csv; reproduced cells
from compare.csv). It also recomputes the summary the legend names (bars: mean +/- s.d.;
boxes: median and quartiles) from the file.

Axis calibration comes only from the figure's ticks:
  * main-text figures (Fig. 1, Fig. 6): the tick labels are text in the PDF; each tick sits at the
    vertical centre of its label;
  * Supplementary figures (one raster image per page): the pixel rows of two labelled ticks per
    axis, measured on the page image and written below as constants.

Outputs
  figure_points.csv        every dot found: panel, group, centre in axis units
  figure_comparison.csv    per panel: file values, dots found, values with a dot within the
                           tolerance (reproduced cells and other cells counted separately)
  overlays/figure_<id>_replot.png    committed: the file's values and the measured dot positions
                           replotted on the panel's axes (no published pixels; the article is
                           CC BY-NC-ND 4.0)
  sources/overlays_local/figure_<id>_overlay.png   not committed: published panel | panel with
                           the file's values drawn on top

Run after replay.py:  python make_overlays.py
"""

import csv
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import ndimage  # noqa: E402

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
ARTICLE = SRC / "10.1038--s41467-026-76388-5.pdf"
SUPP = SRC / "41467_2026_76388_MOESM1_ESM.pdf"
ZOOM = 6.0                                   # pixels per PDF point

VALUES = {(r["sheet"], r["cell"]): r for r in csv.DictReader(open(HERE / "source_data_values.csv", encoding="utf-8"))}
REPRO = {(r["sheet"], r["cell"]) for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}


def cells(rng):
    a, b = rng.split(":")
    col = a.rstrip("0123456789")
    return [f"{col}{k}" for k in range(int(a[len(col):]), int(b[len(col):]) + 1)]


# ------------------------------------------------------------ panels -----------------------
# Each subplot: the clip on the page (pt), how to calibrate y, the summary drawn, and its
# groups: (label, x centre in pt, sheet, cells). The x centres are the middle of each group's
# column of dots or box on the page (x positions carry no data).
# For text-calibrated subplots, "ticks" is the box (pt) holding the y tick labels.
PANELS = [
    dict(id="1f", title="Fig. 1f", pdf=ARTICLE, page=3, summary="mean_sd", dot_radius=0.9,
         clip=(378, 176, 524, 280),
         subplots=[
             dict(name="Mac.", ticks=(386, 190, 397, 228), plot=(397, 186, 424, 226),
                  groups=[("n", 404.5, "Fig1", "A19:A24"), ("t", 415.7, "Fig1", "A25:A30")]),
             dict(name="Mono.", ticks=(431, 190, 442, 228), plot=(442, 186, 468, 226),
                  groups=[("n", 449.1, "Fig1", "G19:G24"), ("t", 459.5, "Fig1", "G25:G30")]),
             dict(name="Neu.", ticks=(475, 185, 489, 228), plot=(489, 186, 514, 226),
                  groups=[("n", 495.5, "Fig1", "J19:J24"), ("t", 504.8, "Fig1", "J25:J30")]),
             dict(name="CD3.", ticks=(386, 233, 397, 274), plot=(397, 233, 424, 272),
                  groups=[("n", 404.5, "Fig1", "D19:D24"), ("t", 415.7, "Fig1", "D25:D30")]),
             dict(name="NK.", ticks=(431, 233, 442, 274), plot=(442, 233, 468, 272),
                  groups=[("n", 449.1, "Fig1", "M19:M24"), ("t", 459.5, "Fig1", "M25:M30")]),
             dict(name="B.", ticks=(475, 232, 489, 274), plot=(489, 233, 514, 272),
                  groups=[("n", 495.5, "Fig1", "P19:P24"), ("t", 504.8, "Fig1", "P25:P30")]),
         ]),
    dict(id="6n", title="Fig. 6n", pdf=ARTICLE, page=12, summary="box", dot_radius=1.4,
         clip=(170, 540, 470, 650),
         subplots=[
             dict(name="IFNG (pg/ml)", ticks=(183, 562, 205, 625), plot=(205, 562, 262, 640),
                  groups=[("1 ctl", 212.5, "Fig6", "M4:M9"), ("2 CD58-Fc", 225.5, "Fig6", "M10:M15"),
                          ("3 TREM2-Fc", 238.4, "Fig6", "M16:M21"), ("4 Combo-Fc", 251.3, "Fig6", "M22:M27")]),
             dict(name="GZMB (pg/ml)", ticks=(280, 580, 301, 630), plot=(301, 562, 358, 640),
                  groups=[("1 ctl", 309.7, "Fig6", "P4:P9"), ("2 CD58-Fc", 322.6, "Fig6", "P10:P15"),
                          ("3 TREM2-Fc", 335.6, "Fig6", "P16:P21"), ("4 Combo-Fc", 348.5, "Fig6", "P22:P27")]),
             dict(name="TNFa (pg/ml)", ticks=(386, 580, 403, 630), plot=(403, 562, 461, 640),
                  groups=[("1 ctl", 412.1, "Fig6", "S4:S9"), ("2 CD58-Fc", 425.6, "Fig6", "S10:S15"),
                          ("3 TREM2-Fc", 439.2, "Fig6", "S16:S21"), ("4 Combo-Fc", 452.7, "Fig6", "S22:S27")]),
         ]),
    # ---- Supplementary Information PDF: one raster image per page. "calib" holds two labelled
    # ticks per axis as (y in pt, value); each y is the vertical centre of the tick's label,
    # measured on the page image at 6 px/pt (the tick marks themselves are about 1 px long and sit
    # at the label centre). Broken axes: each group carries its own segment (calib, y0, y1).
    dict(id="S3f", title="Supplementary Fig. 3f", pdf=SUPP, page=5, summary="box", dot_radius=1.4,
         clip=(318, 462, 492, 562),
         subplots=[
             dict(name="h_Normal", calib=[(478.33, 50), (498.83, 30), (514.75, 10), (553.17, 0)],
                  plot=(334, 465, 390, 558),
                  groups=[("HIF1A-", 351.5, "Supplementary Figure 3", "A4:A14", ([(514.75, 10), (553.17, 0)], 509, 558)),
                          ("HIF1A+", 376.7, "Supplementary Figure 3", "A15:A25", ([(478.33, 50), (498.83, 30)], 465, 507))]),
             dict(name="h_Tumor", calib=[(480.33, 90), (504.75, 70), (516.42, 10), (554.67, 0)],
                  plot=(437, 465, 490, 558),
                  groups=[("HIF1A-", 452.3, "Supplementary Figure 3", "D4:D14", ([(516.42, 10), (554.67, 0)], 511, 558)),
                          ("HIF1A+", 477.5, "Supplementary Figure 3", "D15:D25", ([(480.33, 90), (504.75, 70)], 465, 509))]),
         ]),
    dict(id="S7j", title="Supplementary Fig. 7j", pdf=SUPP, page=13, summary="box", dot_radius=1.4,
         clip=(225, 560, 578, 676),
         subplots=[
             dict(name="SDC3+Mac Prop.", calib=[(601.25, 100), (665.08, 0)], plot=(253.5, 575, 335, 672),
                  groups=[("Wt", 265, "Supplementary Figure 7", "O3:O8"), ("Flt3", 284.5, "Supplementary Figure 7", "O9:O14"),
                          ("Folr2", 303, "Supplementary Figure 7", "O15:O20"), ("Lyz2", 323, "Supplementary Figure 7", "O21:O26")]),
             dict(name="SDC3+TRM Prop.", calib=[(598.92, 100), (615.5, 80), (650.75, 4), (669.33, 0)], plot=(373.5, 575, 455, 672),
                  groups=[("Wt", 385, "Supplementary Figure 7", "R3:R8", ([(598.92, 100), (615.5, 80)], 575, 630)),
                          ("Flt3", 402, "Supplementary Figure 7", "R9:R14", ([(598.92, 100), (615.5, 80)], 575, 630)),
                          ("Folr2", 423, "Supplementary Figure 7", "R15:R20", ([(650.75, 4), (669.33, 0)], 634, 672)),
                          ("Lyz2", 441, "Supplementary Figure 7", "R21:R26", ([(650.75, 4), (669.33, 0)], 634, 672))]),
             dict(name="SDC3+Mo-Ma Prop.", calib=[(600.75, 100), (627.67, 60), (651.83, 5), (668.5, 0)], plot=(500, 575, 578, 672),
                  groups=[("Wt", 509, "Supplementary Figure 7", "U3:U8", ([(600.75, 100), (627.67, 60)], 575, 636)),
                          ("Flt3", 529.5, "Supplementary Figure 7", "U9:U14", ([(651.83, 5), (668.5, 0)], 640, 672)),
                          ("Folr2", 549, "Supplementary Figure 7", "U15:U20", ([(600.75, 100), (627.67, 60)], 575, 636)),
                          ("Lyz2", 569, "Supplementary Figure 7", "U21:U26", ([(651.83, 5), (668.5, 0)], 640, 672))]),
         ]),
    dict(id="S13a", title="Supplementary Fig. 13a", pdf=SUPP, page=25, summary="box", dot_radius=1.4,
         clip=(40, 70, 432, 182),
         subplots=[
             dict(name="CD3T", calib=[(102.75, 12), (173.17, 8)], plot=(66.5, 85, 130, 178),
                  groups=[("WT", 84, "Supplementary Figure 13", "A4:A9"), ("cKO", 116, "Supplementary Figure 13", "A10:A15")]),
             dict(name="NK", calib=[(96.0, 7), (173.25, 2)], plot=(140.5, 85, 205, 178),
                  groups=[("WT", 161, "Supplementary Figure 13", "D4:D9"), ("cKO", 189, "Supplementary Figure 13", "D10:D15")]),
             dict(name="IL1B+ Mac", calib=[(107.17, 16), (162.83, 10)], plot=(222, 85, 282, 178),
                  groups=[("WT", 241, "Supplementary Figure 13", "G4:G9"), ("cKO", 266.5, "Supplementary Figure 13", "G10:G15")]),
             dict(name="B cell", calib=[(96.17, 12), (150.92, 8)], plot=(297.5, 85, 356, 178),
                  groups=[("WT", 313, "Supplementary Figure 13", "J4:J9"), ("cKO", 345, "Supplementary Figure 13", "J10:J15")]),
             dict(name="Neutrophil", calib=[(91.08, 50), (154.92, 40)], plot=(372, 85, 430, 178),
                  groups=[("WT", 388.5, "Supplementary Figure 13", "M4:M9"), ("cKO", 414, "Supplementary Figure 13", "M10:M15")]),
         ]),
    dict(id="S16f", title="Supplementary Fig. 16f", pdf=SUPP, page=31, summary="box", dot_radius=1.4,
         clip=(42, 328, 545, 424),
         subplots=[
             dict(name="IFNG+ CD4", calib=[(337.92, 10), (398.83, 2.5)], plot=(77, 330, 140, 420),
                  groups=[(k, x, "Supplementary Figure 16", f"O{r0}:O{r0 + 5}") for k, x, r0 in
                          (("1", 85, 5), ("2", 103, 11), ("3", 118, 17), ("4", 134, 23))]),
             dict(name="FOXP3+ CD4", calib=[(340.08, 15), (415.5, 0)], plot=(161.5, 330, 230, 420),
                  groups=[(k, x, "Supplementary Figure 16", f"S{r0}:S{r0 + 5}") for k, x, r0 in
                          (("1", 170, 5), ("2", 188, 11), ("3", 204, 17), ("4", 222, 23))]),
             dict(name="IL17+ CD4", calib=[(354.25, 9), (414.25, 0)], plot=(247.7, 330, 330, 420),
                  groups=[(k, x, "Supplementary Figure 16", f"V{r0}:V{r0 + 5}") for k, x, r0 in
                          (("1", 263, 5), ("2", 281, 11), ("3", 298.5, 17), ("4", 316, 23))]),
             dict(name="IFNG+ CD8", calib=[(342.92, 20), (384.92, 10)], plot=(368, 330, 445, 420),
                  groups=[(k, x, "Supplementary Figure 16", f"Y{r0}:Y{r0 + 5}") for k, x, r0 in
                          (("1", 385, 5), ("2", 402, 11), ("3", 419, 17), ("4", 437, 23))]),
             dict(name="PDCD1+ CD8", calib=[(336.75, 15), (397.58, 6)], plot=(459.5, 330, 530, 420),
                  groups=[(k, x, "Supplementary Figure 16", f"AB{r0}:AB{r0 + 5}") for k, x, r0 in
                          (("1", 469.5, 5), ("2", 488, 11), ("3", 505, 17), ("4", 521, 23))]),
         ]),
]


# ------------------------------------------------------------ helpers ----------------------
def render(pdf, page, clip):
    doc = fitz.open(pdf)
    pg = doc[page - 1]
    rect = fitz.Rect(*clip)
    pix = pg.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=rect, alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    return img.copy(), pg


def text_ticks(pg, box):
    """(y centre in pt, value) of the numeric tick labels inside box."""
    out = []
    for b in pg.get_text("dict", clip=fitz.Rect(*box))["blocks"]:
        for line in b.get("lines", []):
            for s in line["spans"]:
                t = s["text"].strip()
                try:
                    v = float(t)
                except ValueError:
                    continue
                x0, y0, x1, y1 = s["bbox"]
                if fitz.Rect(*box).contains(fitz.Point((x0 + x1) / 2, (y0 + y1) / 2)):
                    out.append(((y0 + y1) / 2, v))
    return sorted(out)


def calibration(ticks):
    """Least-squares line value = a + b * y_pt through the tick labels; returns (a, b, max residual)."""
    y = np.array([t[0] for t in ticks])
    v = np.array([t[1] for t in ticks])
    b, a = np.polyfit(y, v, 1)
    return a, b, float(np.max(np.abs(a + b * y - v)))


def find_dots(img, clip, plot, x_lo, x_hi, radius_pt):
    """Centres (x_pt, y_pt) of coloured disks in [x_lo, x_hi] inside the plot box."""
    r = img.astype(float)
    mx, mn = r.max(axis=2), r.min(axis=2)
    colourful = (mx - mn > 12) & (mn < 225)
    h, w = colourful.shape
    ys, xs = np.mgrid[0:h, 0:w]
    x_pt = clip[0] + xs / ZOOM
    y_pt = clip[1] + ys / ZOOM
    inside = (x_pt >= x_lo) & (x_pt <= x_hi) & (y_pt >= plot[1]) & (y_pt <= plot[3])
    mask = colourful & inside
    rad = radius_pt * ZOOM
    mask = ndimage.binary_opening(mask, structure=disk(max(1, int(rad * 0.6))))
    dist = ndimage.distance_transform_edt(mask)
    peaks = (dist == ndimage.maximum_filter(dist, size=max(3, int(rad * 1.0)))) & (dist >= rad * 0.6)
    lab, n = ndimage.label(peaks)
    cents = ndimage.center_of_mass(peaks, lab, range(1, n + 1))
    return [(clip[0] + cx / ZOOM, clip[1] + cy / ZOOM) for cy, cx in cents]


def disk_cores(img, clip, plot, x_lo, x_hi, radius_pt):
    """Connected regions of points where a marker-sized disk (80 % of the dot radius) of colour
    fits inside [x_lo, x_hi] of the plot box. Overlapping dots merge into one region, but every dot
    centre stays inside it. Returns a list of (y_min_pt, y_max_pt) per region."""
    r = img.astype(float)
    mx, mn = r.max(axis=2), r.min(axis=2)
    colourful = (mx - mn > 12) & (mn < 225)
    h, w = colourful.shape
    ys, xs = np.mgrid[0:h, 0:w]
    x_pt = clip[0] + xs / ZOOM
    y_pt = clip[1] + ys / ZOOM
    inside = (x_pt >= x_lo) & (x_pt <= x_hi) & (y_pt >= plot[1]) & (y_pt <= plot[3])
    core = ndimage.binary_erosion(colourful, structure=disk(max(1, int(radius_pt * ZOOM * 0.8)))) & inside
    lab, n = ndimage.label(core)
    out = []
    for k in range(1, n + 1):
        yy = y_pt[lab == k]
        out.append((float(yy.min()), float(yy.max())))
    return out


def whisker(img, clip, xc, y_mean_pt):
    """Top and bottom (pt) of the black error bar through the bar's mean, in the column near xc."""
    dark = img.astype(float).max(axis=2) < 110
    ym = int(round((y_mean_pt - clip[1]) * ZOOM))
    best = None
    for dx in range(-8, 9):
        col = int(round((xc - clip[0]) * ZOOM)) + dx
        cand = [y for y in range(ym - 6, ym + 7) if dark[y, col]]
        if not cand:
            continue
        top = bot = cand[0]
        while dark[top - 1, col]:
            top -= 1
        while dark[bot + 1, col]:
            bot += 1
        if best is None or bot - top > best[1] - best[0]:
            best = (top, bot)
    return clip[1] + (best[0] + 0.5) / ZOOM, clip[1] + (best[1] + 0.5) / ZOOM


def disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


# ------------------------------------------------------------ main -------------------------
points_rows, comp_rows, bars = [], [], []
(HERE / "overlays").mkdir(exist_ok=True)
(SRC / "overlays_local").mkdir(exist_ok=True)

for P in PANELS:
    DOT_RADIUS_PT = P["dot_radius"]
    img, pg = render(P["pdf"], P["page"], P["clip"])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(2 * img.shape[1] / 150, img.shape[0] / 150 + 0.6), dpi=150)
    ext = (P["clip"][0], P["clip"][2], P["clip"][3], P["clip"][1])
    for ax in (ax0, ax1):
        ax.imshow(img, extent=ext)
        ax.set_axis_off()
    nrep = nrep_ok = noth = noth_ok = ndots = nunpaired = 0
    replot_data = []
    for S in P["subplots"]:
        ticks = S["calib"] if "calib" in S else text_ticks(pg, S["ticks"])
        sub = dict(name=S["name"], ticks=list(ticks), groups=[])
        spacing = np.diff([g[1] for g in S["groups"]]).min() if len(S["groups"]) > 1 else 10
        for grp in S["groups"]:
            gname, xc, sheet, rng = grp[:4]
            seg = grp[4] if len(grp) > 4 else None          # broken axis: (calibration, y0, y1)
            gt = seg[0] if seg else ticks
            plot = (S["plot"][0], seg[1], S["plot"][2], seg[2]) if seg else S["plot"]
            a, b, resid = calibration(gt)
            if seg:
                sub["ticks"] += [t for t in seg[0] if t not in sub["ticks"]]
            vals = np.array([float(VALUES[(sheet, c)]["value"]) for c in cells(rng)])
            is_rep = np.array([(sheet, c) in REPRO for c in cells(rng)])
            dots = find_dots(img, P["clip"], plot, xc - spacing / 2, xc + spacing / 2, DOT_RADIUS_PT)
            dvals = np.array([a + b * y for _, y in dots])
            for (x, y), v in zip(dots, dvals):
                points_rows.append(dict(panel=P["title"], subplot=S["name"], group=gname,
                                        x_pt=round(x, 2), y_pt=round(y, 2), value=round(float(v), 4)))
            cores = disk_cores(img, P["clip"], plot, xc - spacing / 2, xc + spacing / 2, DOT_RADIUS_PT)
            tol_pt = 1.5 * DOT_RADIUS_PT
            ys_val = (vals - a) / b
            matched = np.array([any(lo - tol_pt <= yv <= hi + tol_pt for lo, hi in cores) for yv in ys_val])
            lonely = sum(1 for lo, hi in cores if not np.any((ys_val >= lo - tol_pt) & (ys_val <= hi + tol_pt)))
            nrep += is_rep.sum()
            nrep_ok += (matched & is_rep).sum()
            noth += (~is_rep).sum()
            noth_ok += (matched & ~is_rep).sum()
            ndots += len(dvals)
            nunpaired += lonely
            sub["groups"].append(dict(name=gname, xc=xc, ys=ys_val, rep=is_rep, dot_ys=[y for _, y in dots]))
            # draw file values: short dashes across the group's column
            for v, rp in zip(vals, is_rep):
                yy = (v - a) / b
                ax1.plot([xc - 2.6, xc + 2.6], [yy, yy], color="red" if rp else "blue", lw=0.8)
            # summary recomputed from the file
            if P["summary"] == "mean_sd":
                m, sd = vals.mean(), vals.std(ddof=1)
                sem = sd / np.sqrt(len(vals))
                ax1.plot([xc], [(m - a) / b], marker="o", mfc="none", mec="black", ms=3.5, mew=0.8)
                for e in (m - sd, m + sd):
                    ax1.plot([xc - 1.5, xc + 1.5], [(e - a) / b] * 2, color="black", lw=0.8)
                for e in (m - sem, m + sem):
                    ax1.plot([xc - 1.5, xc + 1.5], [(e - a) / b] * 2, color="darkorange", lw=0.8)
                top, bot = whisker(img, P["clip"], xc, (m - a) / b)
                half = abs(b) * (bot - top) / 2
                bars.append(dict(panel=P["title"], subplot=S["name"], group=gname, mean=round(m, 4),
                                 sd=round(sd, 4), sem=round(sem, 4), published_half_length=round(half, 4)))
            else:
                q1, med, q3 = np.percentile(vals, [25, 50, 75])
                for q, lw in ((q1, 0.6), (med, 1.2), (q3, 0.6)):
                    ax1.plot([xc - 4, xc + 4], [(q - a) / b] * 2, color="black", lw=lw, ls=":")
        replot_data.append(sub)
    title = (f"{P['title']}: {nrep_ok} of {nrep} reproduced cells and {noth_ok} of {noth} other cells "
             f"have a dot centred within 1.5 dot radii")
    ax0.set_title(f"{P['title']} as published", fontsize=7)
    ax1.set_title(title, fontsize=6)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color="red", lw=1, label="file value, reproduced by runif()"),
               Line2D([], [], color="blue", lw=1, label="file value, other"),
               Line2D([], [], color="black", marker="o", mfc="none", lw=0.8,
                      label="mean and +/- s.d. from the file" if P["summary"] == "mean_sd"
                      else "median and quartiles from the file", ls="-" if P["summary"] == "mean_sd" else ":")]
    if P["summary"] == "mean_sd":
        handles.append(Line2D([], [], color="darkorange", lw=1, label="mean +/- s.e.m. from the file"))
    ax1.legend(handles=handles, fontsize=5, loc="lower right", bbox_to_anchor=(1, -0.12), ncol=2, frameon=False)
    fig.tight_layout()
    fig.savefig(SRC / "overlays_local" / f"figure_{P['id']}_overlay.png")
    plt.close(fig)

    # committed replot: no published pixels
    n = len(replot_data)
    fig, axs = plt.subplots(1, n, figsize=(1.7 * n, 2.2), dpi=150)
    axs = np.atleast_1d(axs)
    for ax, sub in zip(axs, replot_data):
        # drawn in the panel's own page coordinates (pt, y down), so broken axes keep their layout
        for k, g in enumerate(sub["groups"]):
            for y, rp in zip(g["ys"], g["rep"]):
                ax.plot([k - 0.3, k - 0.02], [y, y], color="red" if rp else "blue", lw=1)
            ax.plot([k + 0.15] * len(g["dot_ys"]), g["dot_ys"], ls="none", marker="o", ms=3, mfc="none", mec="0.4")
        ax.set_xticks(range(len(sub["groups"])))
        ax.set_xticklabels([g["name"] for g in sub["groups"]], fontsize=5, rotation=30)
        ax.set_yticks([t[0] for t in sub["ticks"]])
        ax.set_yticklabels([f"{t[1]:g}" for t in sub["ticks"]])
        ys = [t[0] for t in sub["ticks"]] + [y for g in sub["groups"] for y in list(g["ys"]) + g["dot_ys"]]
        ax.set_ylim(max(ys) + 3, min(ys) - 3)
        ax.tick_params(labelsize=5)
        ax.set_title(sub["name"], fontsize=6)
    fig.suptitle(f"{title}\nreplotted from the Source Data (dashes; red = reproduced by runif()) "
                 f"with the dot centres measured on the published panel (grey circles)", fontsize=5.5)
    fig.tight_layout()
    fig.savefig(HERE / "overlays" / f"figure_{P['id']}_replot.png")
    plt.close(fig)

    pb = [x for x in bars if x["panel"] == P["title"]]
    near_sem = sum(1 for x in pb if abs(x["published_half_length"] - x["sem"]) < abs(x["published_half_length"] - x["sd"]))
    comp_rows.append(dict(panel=P["title"], summary=P["summary"], dots_found=ndots, reproduced_cells=nrep,
                          reproduced_with_dot=nrep_ok, other_cells=noth, other_with_dot=noth_ok,
                          dots_without_file_value=nunpaired, tolerance="1.5 dot radii (%.1f pt)" % (1.5 * DOT_RADIUS_PT),
                          error_bars_closer_to_sem_than_sd=f"{near_sem} of {len(pb)}" if pb else ""))
    print(title + f"; {ndots} dots found, {nunpaired} dot regions with no file value")

with open(HERE / "figure_points.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(points_rows[0]))
    w.writeheader()
    w.writerows(points_rows)
if bars:
    with open(HERE / "figure_error_bars.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(bars[0]))
        w.writeheader()
        w.writerows(bars)
    for x in bars:
        print(f"  {x['panel']} {x['subplot']} {x['group']}: error-bar half-length {x['published_half_length']:.3f}; "
              f"file s.d. {x['sd']:.3f}, s.e.m. {x['sem']:.3f}")
with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(comp_rows[0]))
    w.writeheader()
    w.writerows(comp_rows)
