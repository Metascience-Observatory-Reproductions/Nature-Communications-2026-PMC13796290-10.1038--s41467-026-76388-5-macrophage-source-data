"""Consistency checks for the Source Data of Zhang et al. 2026 (Nat Commun) that need no search.

Reads source_data_values.csv (the transcribed workbook), blocks.csv and compare.csv (written by
replay.py; run that first). Prints numbered observations:

  1. where the 189 groups sit in the seed-123 runif() stream;
  2. the bounds of the groups;
  3. groups whose two genotypes share the same bounds;
  4. near-misses: groups next to reproduced ones that are close to, but not equal to, the stream;
  5. the P-value tables printed in the Source Data (Supplementary Fig. 10) recomputed;
  6. the P values printed on reproduced main-figure panels recomputed with the tests the legends name;
  7. the P values printed in Supplementary Fig. 3f;
  8. group sizes against the legends' n.

Needs numpy and scipy.
"""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
VALUES = {(r["sheet"], r["cell"]): r for r in csv.DictReader(open(HERE / "source_data_values.csv", encoding="utf-8"))}
BLOCKS = list(csv.DictReader(open(HERE / "blocks.csv", encoding="utf-8")))
COMPARE = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
GEN = {(r["sheet"], r["cell"]): float(r["generated"]) for r in COMPARE}


# ------------------------------------------------------------ R's runif(), as in replay.py --
def r_runif_stream(seed, n):
    s = seed & 0xFFFFFFFF
    for _ in range(50):
        s = (69069 * s + 1) & 0xFFFFFFFF
    words = []
    for _ in range(625):
        s = (69069 * s + 1) & 0xFFFFFFFF
        words.append(s)
    rs = np.random.RandomState()
    rs.set_state(("MT19937", np.array(words[1:], dtype=np.uint32), 624, 0, 0.0))
    w = rs.randint(0, 2**32, size=n, dtype=np.uint32).astype(np.float64)
    return w * 2.3283064365386963e-10


U = r_runif_stream(123, 30000)       # U[k - 1] is R's draw k


def cells(rng):
    a, b = rng.split(":")
    col = a.rstrip("0123456789")
    return [f"{col}{k}" for k in range(int(a[len(col):]), int(b[len(col):]) + 1)]


def pub(sheet, rng):
    return np.array([float(VALUES[(sheet, c)]["value"]) for c in cells(rng)])


def gen_or_pub(sheet, rng):
    """Unrounded generated value where the cell is reproduced, else the published value."""
    return np.array([GEN.get((sheet, c), float(VALUES[(sheet, c)]["value"])) for c in cells(rng)])


def sig(p, d=2):
    return float(f"{p:.{d - 1}e}")


n_obs = 0


def obs(title):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {title}")


# ------------------------------------------------------------ 1. stream layout -------------
obs("Stream layout")
draws = sorted((int(b["first_draw"]), int(b["last_draw"])) for b in BLOCKS)
used = set()
for f, l in draws:
    used |= set(range(f, l + 1))
span = (draws[0][0], max(l for _, l in draws))
n_cells = sum(int(b["n"]) for b in BLOCKS)
print(f"   {len(BLOCKS)} groups, {n_cells} cells, {len(set(b['sheet'] for b in BLOCKS))} sheets; "
      f"{len(used)} distinct draws used, between draws {span[0]} and {span[1]}.")
overl = [(a, b) for a in BLOCKS for b in BLOCKS if a["block"] < b["block"]
         and int(a["first_draw"]) <= int(b["last_draw"]) and int(b["first_draw"]) <= int(a["last_draw"])]
for a, b in overl:
    lo = max(int(a["first_draw"]), int(b["first_draw"]))
    hi = min(int(a["last_draw"]), int(b["last_draw"]))
    print(f"   overlap: {a['panel']} {a['group']} ({a['sheet']} {a['cells']}) and {b['panel']} {b['group']} "
          f"({b['sheet']} {b['cells']}) both use draws {lo}-{hi}")
gaps = []
ordered = sorted(BLOCKS, key=lambda b: int(b["first_draw"]))
for a, b in zip(ordered, ordered[1:]):
    g = int(b["first_draw"]) - int(a["last_draw"]) - 1
    if g >= 0:
        gaps.append(g)
print(f"   gaps between consecutive groups: {sum(1 for g in gaps if g == 0)} of {len(gaps)} are 0 "
      f"(the next group starts at the next draw); the other {sum(1 for g in gaps if g > 0)} gaps are "
      f"{min(g for g in gaps if g > 0)}-{max(gaps)} draws long; {sum(gaps)} draws in all.")
# within one panel variable, are the groups drawn in row order?
by_var = defaultdict(list)
for b in BLOCKS:
    by_var[(b["sheet"], b["panel"], b["variable"], b["cells"].split(":")[0].rstrip("0123456789"))].append(b)
rev = []
n_pairs = 0
for k, bl in by_var.items():
    col = k[3]
    bl = sorted(bl, key=lambda b: int(b["cells"].split(":")[0][len(col):]))
    for a, b in zip(bl, bl[1:]):
        n_pairs += 1
        if int(b["first_draw"]) < int(a["first_draw"]):
            rev.append((a, b))
print(f"   within one variable, {n_pairs - len(rev)} of {n_pairs} pairs of neighbouring groups are drawn in row order; the others:")
for a, b in rev:
    print(f"     {b['panel']} {b['variable']}: group {b['group']} ({b['cells']}, draws {b['first_draw']}-{b['last_draw']}) "
          f"is drawn before group {a['group']} ({a['cells']}, draws {a['first_draw']}-{a['last_draw']})")

# ------------------------------------------------------------ 2. bounds --------------------
obs("Bounds of runif(n, min, max)")
ints = [b for b in BLOCKS if float(b["min"]).is_integer() and float(b["max"]).is_integer()]
print(f"   {len(ints)} of {len(BLOCKS)} groups have whole-number min and max; "
      f"{sum(1 for b in BLOCKS if float(b['min']) == 0)} start at 0. The others:")
for b in BLOCKS:
    if b not in ints:
        print(f"     {b['panel']} {b['variable']} {b['group']}: runif({b['n']}, {b['min']}, {b['max']})")

# ------------------------------------------------------------ 3. same bounds ---------------
obs("Columns whose groups share the same bounds")
same = defaultdict(list)
for b in BLOCKS:
    same[(b["sheet"], b["panel"], b["variable"])].append(b)
for (s, p, v), bl in same.items():
    if len(bl) > 1 and len({(b["min"], b["max"]) for b in bl}) == 1:
        print(f"   {p} {v}: groups {', '.join(b['group'] for b in bl)} all runif(6, {bl[0]['min']}, {bl[0]['max']})")

# ------------------------------------------------------------ 4. near-misses ---------------
obs("Near-misses: groups at a stream position next to a reproduced group (not counted as reproduced)")
NEAR = [  # sheet, cells, panel / group, first draw, min, max
    ("Supplementary Figure 19", "G15:G20", "Supplementary Figure 19n ratio ACT3", 23224, 14, 22),
    ("Fig2", "J4:J9", "Fig2c il17 wt", 7646, 0, 3),
    ("Supplementary Figure 4", "J3:J8", "Supplementary Figure 4b neu N", 17750, 0, 1),
    ("Supplementary Figure 4", "M9:M14", "Supplementary Figure 4b cd3 T", 17800, 0, 1),
    ("Supplementary Figure 4", "A20:A25", "Supplementary Figure 4c spleen N", 12806, 0, 1.5),
    ("Supplementary Figure 4", "A26:A31", "Supplementary Figure 4c spleen T", 12812, 0, 1.5),
    ("Supplementary Figure 4", "G20:G25", "Supplementary Figure 4c Lymph node N", 13498, 0, 0.5),
    ("Supplementary Figure 4", "G26:G31", "Supplementary Figure 4c Lymph node T", 13504, 0, 0.5),
]
for sheet, rng, name, first, lo, hi in NEAR:
    y = pub(sheet, rng)
    g = lo + (hi - lo) * U[first - 1:first - 1 + len(y)]
    eq = int(np.sum(np.round(g, 2) == y))
    print(f"   {name} ({sheet} {rng}), draws {first}-{first + len(y) - 1}, runif({len(y)}, {lo}, {hi}): "
          f"{eq} of {len(y)} equal at 2 decimals; largest |published - generated| = {np.max(np.abs(y - g)):.4f}")
print("   (The spleen N and Lymph node N groups of Supplementary Fig. 4c equal the stream in all six cells "
      "but are listed here, not counted: each is a short group with a narrow range (0-1.5, 0-0.5), so on "
      "its own it could match by chance, and the T group drawn right after it misses.)")

# ------------------------------------------------------------ 5. Supp Fig 10 p tables ------
obs("Supplementary Fig. 10 P-value tables in the Source Data (two-sided Student's t-tests, per the legend)")
S10 = "Supplementary Figure 10"
COLS = {"e": ("F", "G"), "h": ("I", "J"), "i": ("L", "M"), "k": ("O", "P"), "l": ("R", "S")}
# rows 34-43 of each table, labelled "d0 vs d3", "d0 vs d7", ... "d11 vs d18" in the sheet
PAIRS = [(0, 3), (0, 7), (0, 11), (0, 18), (3, 7), (3, 11), (3, 18), (7, 11), (7, 18), (11, 18)]
DAY_ROWS = {0: (3, 8), 3: (9, 14), 7: (15, 20), 11: (21, 26), 18: (27, 32)}
tot_r = tot_u = tot = 0
for panel, (vc, pc) in COLS.items():
    rnd = {d: pub(S10, f"{vc}{a}:{vc}{b}") for d, (a, b) in DAY_ROWS.items()}
    unr = {d: gen_or_pub(S10, f"{vc}{a}:{vc}{b}") for d, (a, b) in DAY_ROWS.items()}
    n_r = n_u = 0
    for row, (a, b) in zip(range(34, 44), PAIRS):
        p_pub = float(VALUES[(S10, f"{pc}{row}")]["value"])
        p_r = stats.ttest_ind(rnd[a], rnd[b]).pvalue
        p_u = stats.ttest_ind(unr[a], unr[b]).pvalue
        n_r += sig(p_r, 3) == p_pub
        n_u += sig(p_u, 3) == p_pub
    tot_r += n_r
    tot_u += n_u
    tot += 10
    rep = sum(1 for b in BLOCKS if b["sheet"] == S10 and b["panel"].endswith(panel))
    print(f"   10{panel}: printed P equals the t-test to all 3 printed digits for {n_r} of 10 pairs with the "
          f"published (2-decimal) values, {n_u} of 10 with the unrounded runif() values ({rep} of 5 days reproduced)")
print(f"   all five panels: {tot_r} of {tot} with published values, {tot_u} of {tot} with unrounded generated values")

# ------------------------------------------------------------ 6. P values on main figures --
obs("P values printed on main-figure panels (text of the article PDF), recomputed from the Source Data")
# Printed P values, read from the article PDF's figure text (Fig. 1 on p. 3, Fig. 2 on p. 5,
# Fig. 5 on p. 10, Fig. 6 on p. 12). Tests as named in each legend. Fig. 5p prints 0.016 (ACT1 vs
# ACT2), 0.18 (ACT1 vs ACT3) and 0.019 (ACT2 vs ACT3). The Fig. 6n KI67 plot is left out: its
# groups are not reproduced.
FIG = [
    # label, test, printed, [(sheet, cells group 1), (sheet, cells group 2)]
    ("Fig. 1d SDC3+Mac prop. (paired t)", "paired", [5.1e-05], [("Fig1", "A3:A8", "A9:A14")]),
    ("Fig. 1k SDC3+CD68+ Prop. (paired t)", "paired", [6.9e-09], [("Fig1", "A34:A44", "A45:A55")]),
    ("Fig. 1f, six cell types (paired t)", "paired", [0.00044, 0.35, 0.63, 0.24, 0.97, 0.41],
     [("Fig1", f"{c}19:{c}24", f"{c}25:{c}30") for c in "ADGJMP"]),
    ("Fig. 2b IFNG+ CD8 (Welch)", "welch", [0.003], [("Fig2", "A4:A9", "A10:A15")]),
    ("Fig. 2b PDCD1+ CD8 (Welch)", "welch", [0.025], [("Fig2", "D4:D9", "D10:D15")]),
    ("Fig. 2c Treg (Welch)", "welch", [0.041], [("Fig2", "G4:G9", "G10:G15")]),
    ("Fig. 2c IFNG+ CD4 (Welch)", "welch", [0.021], [("Fig2", "M4:M9", "M10:M15")]),
    ("Fig. 2c IL17+ CD4 (Welch; wt group not reproduced)", "welch", [0.074], [("Fig2", "J4:J9", "J10:J15")]),
    ("Fig. 2e CD3+ T cells (Welch)", "welch", [3.4e-06], [("Fig2", "D20:D25", "D26:D31")]),
    ("Fig. 2g distance (Welch)", "welch", [0.002], [("Fig2", "G20:G25", "G26:G31")]),
    ("Fig. 5p CD8+:CD45+, three pairwise (Welch)", "welch", [0.016, 0.18, 0.019],
     [("Fig5", "L3:L8", "L9:L14"), ("Fig5", "L3:L8", "L15:L20"), ("Fig5", "L9:L14", "L15:L20")]),
]
F6 = {"ifng": "M", "gzmb": "P", "tnfa": "S"}
F6P = {"ifng": [0.012, 2.9e-05, 0.0029, 0.00073, 0.00028, 0.001],
       "gzmb": [0.0056, 9.4e-06, 0.00047, 0.0028, 3.8e-05, 8.3e-07],
       "tnfa": [0.26, 0.00024, 0.0011, 0.01, 2.6e-05, 0.001]}
GROUP_ROWS6 = [(4, 9), (10, 15), (16, 21), (22, 27)]
for name, c in F6.items():
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    FIG.append((f"Fig. 6n {name.upper()}, six pairwise (Welch)", "welch", F6P[name],
                [("Fig6", f"{c}{GROUP_ROWS6[i][0]}:{c}{GROUP_ROWS6[i][1]}",
                  f"{c}{GROUP_ROWS6[j][0]}:{c}{GROUP_ROWS6[j][1]}") for i, j in pairs]))


def test(kind, x, y):
    if kind == "paired":
        return stats.ttest_rel(x, y).pvalue
    return stats.ttest_ind(x, y, equal_var=False).pvalue


def same_printed(p, printed):
    for d in (1, 2):
        if float(f"{p:.{d - 1}e}") == printed:
            return True
    return False


all_r = all_u = all_n = 0
for name, kind, printed, groups in FIG:
    pr = [test(kind, pub(s, a), pub(s, b)) for s, a, b in groups]
    pu = [test(kind, gen_or_pub(s, a), gen_or_pub(s, b)) for s, a, b in groups]
    left_r, left_u = list(printed), list(printed)
    m_r = m_u = 0
    for p in pr:
        hit = next((q for q in left_r if same_printed(p, q)), None)
        if hit is not None:
            left_r.remove(hit)
            m_r += 1
    for p in pu:
        hit = next((q for q in left_u if same_printed(p, q)), None)
        if hit is not None:
            left_u.remove(hit)
            m_u += 1
    all_r += m_r
    all_u += m_u
    all_n += len(printed)
    shown = ", ".join(f"{p:.2g}" for p in pu)
    print(f"   {name}: printed {', '.join(f'{p:g}' for p in printed)}; recomputed {shown}; "
          f"{m_r} of {len(printed)} equal with published values, {m_u} with unrounded values")
print(f"   in all: {all_r} of {all_n} printed P values equal the test on the published values, "
      f"{all_u} of {all_n} on the unrounded generated values")

# ------------------------------------------------------------ 7. Supp Fig 3f --------------
obs("Supplementary Fig. 3f P values (read off the figure image: 3.8e-07 h_Normal, 8.4e-13 h_Tumor)")
S3 = "Supplementary Figure 3"
S3_CELLS = {"Nn": "A4:A14", "Np": "A15:A25", "Tn": "D4:D14", "Tp": "D15:D25"}
groups = {k: gen_or_pub(S3, r) for k, r in S3_CELLS.items()}
published = {k: pub(S3, r) for k, r in S3_CELLS.items()}
sse = sum(((x - x.mean()) ** 2).sum() for x in groups.values())
mse, df = sse / 40, 40
for name, a, b, printed in (("h_Normal", "Nn", "Np", 3.8e-07), ("h_Tumor", "Tn", "Tp", 8.4e-13)):
    t = (groups[b].mean() - groups[a].mean()) / np.sqrt(mse * 2 / 11)
    p_sidak = 1 - (1 - 2 * stats.t.sf(abs(t), df)) ** 2
    print(f"   {name}: printed {printed:g}; two-way ANOVA (no repeated measures) + Sidak {p_sidak:.2g}; "
          f"paired t {stats.ttest_rel(groups[a], groups[b]).pvalue:.2g}; "
          f"Student t {stats.ttest_ind(groups[a], groups[b]).pvalue:.2g}  (none equals the printed value); "
          f"Welch t {stats.ttest_ind(groups[a], groups[b], equal_var=False).pvalue:.2g} on the unrounded "
          f"values, {stats.ttest_ind(published[a], published[b], equal_var=False).pvalue:.2g} on the published values")

# ------------------------------------------------------------ 8. group sizes ---------------
obs("Group sizes")
sizes = defaultdict(int)
for b in BLOCKS:
    sizes[int(b["n"])] += 1
print("   " + ", ".join(f"{k} cells: {v} groups" for k, v in sorted(sizes.items())))
print("   The 11-cell groups are Fig. 1k and Supplementary Fig. 3f (legend: n = 11 patients); "
      "Fig. 1d and 1f have 6 cells per group (legend: n = 6 patients); the mouse groups have 6 "
      "(legends: n = 6 mice per genotype or time point).")
