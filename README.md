# Reproducing data in "Syndecan-3 couples tumor mechanics to immunosuppressive macrophage identity" with a random number generator

## Summary

- 1,170 numeric cells of the article's Source Data workbook (`41467_2026_76388_MOESM6_ESM.xlsx`) equal R's `runif()` output after `set.seed(123)`, rounded to the decimals the workbook prints. They are 189 group columns in 16 sheets: Figs. 1d, 1f, 1k, 2b, 2c, 2e, 2g, 3i, 5p, 6n and Supplementary Figs. 3, 4, 5, 6, 7, 10, 12, 13, 16, 19 and 22.
- Each group is one call `runif(n, min, max)` with round bounds (for example `runif(11, 34, 56)` for the 11 tumour values of Fig. 1k). All 189 groups come from one stream, draws 4,914 to 24,323; 110 of the 186 steps from one group to the next are consecutive draws.
- The paper presents these values as measurements: flow cytometry and immunofluorescence of paired patient tissue ("n = 6 patients", "n = 11 patients with paired tumor and adjacent-normal specimens"), healthy-donor T cells ("n = 6 healthy donors") and mice ("n = 6 mice per genotype"). We found no statement that any values were simulated.
- 35 of the 36 P values printed for reproduced groups on main-figure panels (the exception: Fig. 5p ACT1 vs ACT2, printed 0.016 where the test gives 0.0016), and 48 of the 50 P values in the Supplementary Fig. 10 tables, equal the test the legend names applied to the unrounded `runif()` values. The two Supplementary Fig. 3f P values equal Welch's t-tests on the unrounded values, not the test the legend names. The six plotted panels we digitised show the file values as their dots.

## Paper

Caihua Zhang, Kang Li, Maosheng Cheng, Shuang Chen, Gan Xiong, Xin Liu, Rongsong Ling, Jiayue Su, Cheng Wang, Cun-Yu Wang, Demeng Chen. "Syndecan-3 couples tumor mechanics to immunosuppressive macrophage identity". *Nature Communications* (2026). DOI: [10.1038/s41467-026-76388-5](https://doi.org/10.1038/s41467-026-76388-5). Europe PMC: [PMC13796290](https://europepmc.org/article/PMC/PMC13796290). Licence: CC BY-NC-ND 4.0.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** They are in the article's Source Data file, `41467_2026_76388_MOESM6_ESM.xlsx`, listed under "Source data" on the article page ([doi.org/10.1038/s41467-026-76388-5](https://doi.org/10.1038/s41467-026-76388-5)); the PMC Open Access copy is at <https://pmc-oa-opendata.s3.amazonaws.com/PMC13796290.1/41467_2026_76388_MOESM6_ESM.xlsx>. `blocks.csv` lists the 189 cell ranges by sheet, for example sheet `Fig1`, cells A45:A55 (Fig. 1k "SDC3+CD68+ Prop.", tumour) or sheet `Supplementary Figure 10`, cells F3:F8 (Supplementary Fig. 10e, day 0). `source_data_values.csv` is a transcription of every numeric cell of the 16 sheets involved (8,187 cells, values as stored), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2026-PMC13796290-10.1038--s41467-026-76388-5-macrophage-source-data.git
   cd Nature-Communications-2026-PMC13796290-10.1038--s41467-026-76388-5-macrophage-source-data
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   `replay.py` needs only NumPy. It reimplements R's default generator: `set.seed()` scrambling, the Mersenne-Twister (NumPy's `RandomState` with R's state loaded) and R's `unif_rand()`. `checks.py` also needs SciPy; `make_overlays.py` needs PyMuPDF and Matplotlib and the two PDFs in `sources/`. `replay.R` and `generate.R` need R.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   R set.seed(123); runif(): 189 groups, draws 4914-24323 of the stream
     Fig1                        106 cells
     Fig2                         78 cells
     Fig3                         18 cells
     Fig5                         18 cells
     Fig6                         72 cells
     Supplementary Figure 3       44 cells
     Supplementary Figure 4      102 cells
     Supplementary Figure 5       54 cells
     Supplementary Figure 6       48 cells
     Supplementary Figure 7      144 cells
     Supplementary Figure 10     138 cells
     Supplementary Figure 12      54 cells
     Supplementary Figure 13     162 cells
     Supplementary Figure 16     108 cells
     Supplementary Figure 19      12 cells
     Supplementary Figure 22      12 cells
   1170 of 1170 Source Data values reproduced at their printed precision.
   ```
   Success is the last line and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain R session:
   ```r
   set.seed(123)
   u <- runif(5115)
   cat(sprintf("%.2f", round(34 + 22 * u[5105:5109], 2)), sep = "\n")
   ```
   It prints:
   ```
   51.72
   43.35
   37.63
   47.29
   52.17
   ```
   These are the first five tumour values of Fig. 1k ("SDC3+CD68+ Prop."): sheet `Fig1`, cells A45 = 51.72, A46 = 43.35, A47 = 37.63, A48 = 47.29, A49 = 52.17. `34 + 22 * u` is what `runif(n, 34, 56)` returns.
6. **The other language.** `Rscript replay.R` takes the same draws from R's own `runif()` and prints `1170 of 1170 Source Data values reproduced at their printed precision in R.` `Rscript generate.R` is the complete generating program (see "Finding").

## Dataset

The Data availability statement says "Source data are provided with this paper." The workbook has one sheet per figure, with the per-patient, per-mouse or per-preparation values of each panel. The reproduced columns are presented as measurements:

- **Patients (Fig. 1d, 1f, 1k; Supplementary Fig. 3f).** Fig. 1 legend: "Flow-cytometric analysis of SDC3+ macrophages in paired human adjacent-normal (hNormal) and HNSCC tumor (hTumour) tissues (n = 6 patients)", "SDC3 expression across the indicated immune populations in paired hNormal and hTumour tissues (n = 6 patients)" and "quantification of CD68+SDC3+ macrophages (k) in matched hNormal and HNSCC sections (n = 11 patients with paired tumor and adjacent-normal specimens)"; "Two-sided paired Student’s t-tests (d, f, k)"; "Bar graphs show mean ± s.d."
- **Mice (Figs. 2, 5p; Supplementary Figs. 4–7, 10, 12, 13, 16, 19, 22).** For example Fig. 2: "For b–e n = 6 mice per genotype", "Two-sided unpaired Welch’s t-tests (b–e, g, i, k)". Supplementary Information file (`41467_2026_76388_MOESM1_ESM.pdf`), Supplementary Fig. 13 legend: "For a–d, n = 6 mice per genotype"; Supplementary Fig. 10: "n = 6 mice per time point", and its legend in the same file: "all ten pairwise comparisons ... two-sided unpaired Student's t-tests assuming equal variances ... exact unadjusted P values for all comparisons are provided in the Source Data file".
- **Cell preparations (Fig. 3i; Fig. 6n).** Fig. 3: "Flow-cytometric expression of the SDC3 tension sensor and force-insensitive control in BMDMs (n = 6 independent BMDM preparations)". Fig. 6n: "(n = 6 healthy donors)", "pairwise two-sided unpaired Welch’s t-tests (n)".

The Methods (Statistics) describe Welch, paired Student and ANOVA tests. The words simulated, synthetic, seed, hypothetical, illustrative and random appear in the article only for unrelated things ("seeded" cells). We found no mention of simulated or example values.

## Finding

The complete program is `generate.R` (473 lines: one `runif()` call per group, in stream order, with `invisible(runif(k))` for the draws in between). Its first part:

```r
# Generates the 1,170 Source Data values of Zhang et al. 2026 (Nat Commun) that equal R runif() draws.
# Each group is runif(n, min, max) at its place in the seed-123 stream. Draws in between that
# match no Source Data cell are skipped with invisible(runif(k)). Values are rounded to the
# printed decimals: 2, except Fig3i and Fig6n (1) and Fig2g (3).
# Each comment names the panel, variable and group, and the sheet and cells of the Source Data
# workbook (41467_2026_76388_MOESM6_ESM.xlsx) that the group equals.

source_data <- list()
set.seed(123)
invisible(runif(4913))   # draws 1-4913: no Source Data cell identified
# Supplementary Figure 10e, ratio, 0: sheet "Supplementary Figure 10", cells F3:F8, draws 4914-4919
source_data[["Supplementary Figure 10!F3:F8"]] <- round(runif(6, 0, 4.5), 2)
# Supplementary Figure 10e, ratio, 3: sheet "Supplementary Figure 10", cells F9:F14, draws 4920-4925
source_data[["Supplementary Figure 10!F9:F14"]] <- round(runif(6, 0, 5), 2)
# Supplementary Figure 10e, ratio, 7: sheet "Supplementary Figure 10", cells F15:F20, draws 4926-4931
source_data[["Supplementary Figure 10!F15:F20"]] <- round(runif(6, 21, 33), 2)
# Supplementary Figure 10e, ratio, 11: sheet "Supplementary Figure 10", cells F21:F26, draws 4932-4937
source_data[["Supplementary Figure 10!F21:F26"]] <- round(runif(6, 45, 67), 2)
# Supplementary Figure 10e, ratio, 18: sheet "Supplementary Figure 10", cells F27:F32, draws 4938-4943
source_data[["Supplementary Figure 10!F27:F32"]] <- round(runif(6, 0, 5), 2)
invisible(runif(150))   # draws 4944-5093: no Source Data cell identified
# Fig1k, SDC3+CD68+ Prop., N: sheet "Fig1", cells A34:A44, draws 5094-5104
source_data[["Fig1!A34:A44"]] <- round(runif(11, 3, 7), 2)
# Fig1k, SDC3+CD68+ Prop., T: sheet "Fig1", cells A45:A55, draws 5105-5115
source_data[["Fig1!A45:A55"]] <- round(runif(11, 34, 56), 2)
# first 25 of 473 lines; the full program is generate.R
```

- **Ranges.** 179 of the 189 groups have whole-number bounds (53 start at 0); the other ten use bounds such as 0–4.5, 1.5–5 or 0.13–0.35. All cells lie inside their bounds.
- **Stream positions.** Draws are counted from 1. The groups use draws 4,914 to 24,323 of one `set.seed(123)` stream, mostly two groups of a panel back to back (control, then knockout or tumour). Panels follow each other in an order unrelated to the figure numbering (Supplementary Fig. 10e first, Fig. 6n last).
- **One overlap.** Supplementary Fig. 16f "pd1" wt (AB5:AB10) uses draws 20,988–20,993, which are also the last three Uninfected and first three SDC3-TSMod values of Fig. 3i (R6:R11), scaled to a different range. `generate.R` starts the stream again for that group.
- **Precision.** Values are stored rounded to 2 decimals, except Fig. 3i and Fig. 6n (1 decimal) and Fig. 2g (3 decimals). `replay.py` compares each cell at its column's precision.
- The paper does not say that any of these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

The first and last cell of the first reproduced group on each of the 16 sheets, from `compare.csv` (generated values to 6 decimals). All 1,170 cells are in `compare.csv`.

| Group (sheet) | First cell | Published | Generated | Last cell | Published | Generated |
|---|---|---|---|---|---|---|
| Fig. 1k SDC3+CD68+ Prop., N (Fig1) | A34 | 5 | 5.003989 | A44 | 4.07 | 4.074151 |
| Fig. 2c Treg ratio, wt (Fig2) | G4 | 4.41 | 4.412027 | G9 | 3.35 | 3.346996 |
| Fig. 3i tsmod, Uninfected (Fig3) | R3 | 1258.8 | 1258.786575 | R8 | 1243.3 | 1243.318731 |
| Fig. 5p ratio, ACT1 (Fig5) | L3 | 13.74 | 13.741222 | L8 | 14.04 | 14.043338 |
| Fig. 6n TNFA, ctl (Fig6) | S4 | 456.5 | 456.527549 | S9 | 433.3 | 433.296487 |
| Supp. Fig. 3f h_Normal, HIF1A neg (Supplementary Figure 3) | A4 | 6.25 | 6.253021 | A14 | 2.1 | 2.097132 |
| Supp. Fig. 4f ratio, N (Supplementary Figure 4) | A35 | 1.68 | 1.679899 | A40 | 0.92 | 0.915362 |
| Supp. Fig. 5d Flt3 blood (Supplementary Figure 5) | A4 | 1.06 | 1.064282 | A9 | 2.98 | 2.983689 |
| Supp. Fig. 6d blood, ctl (Supplementary Figure 6) | A5 | 1.16 | 1.156578 | A10 | 0.28 | 0.284956 |
| Supp. Fig. 7d FOLR2+Mac Prop., wt (Supplementary Figure 7) | A3 | 9.98 | 9.984222 | A8 | 8.08 | 8.082307 |
| Supp. Fig. 10e ratio, day 0 (Supplementary Figure 10) | F3 | 2.12 | 2.120315 | F8 | 0.27 | 0.265227 |
| Supp. Fig. 12c,d B ratio, wt (Supplementary Figure 12) | J4 | 11.37 | 11.370643 | J9 | 8.05 | 8.050586 |
| Supp. Fig. 13a IL1B ratio, wt (Supplementary Figure 13) | G4 | 13.65 | 13.654154 | G9 | 16.2 | 16.196949 |
| Supp. Fig. 16c lesion area, wt (Supplementary Figure 16) | D3 | 17.08 | 17.078140 | D8 | 14.13 | 14.126243 |
| Supp. Fig. 19n ratio, ACT1 (Supplementary Figure 19) | G3 | 19.82 | 19.824647 | G8 | 22.3 | 22.303115 |
| Supp. Fig. 22a lesion area, wt (Supplementary Figure 22) | A3 | 16.09 | 16.094095 | A8 | 15.81 | 15.805106 |

## Figure comparison

`make_overlays.py` renders six plotted panels from the article and Supplementary Information PDFs, finds the plotted dots, converts their centres to axis units using the panel's own tick marks, and pairs them with the Source Data values (`figure_points.csv`, summary in `figure_comparison.csv`). A file value counts as shown if a dot lies within 1.5 dot radii of it in its group's column.

| Panel | Reproduced cells shown as a dot | Other cells of the panel shown | Dots with no file value |
|---|---|---|---|
| Fig. 1f (bars, six cell types) | 67 of 72 | — | 0 |
| Fig. 6n (boxes, IFNG/GZMB/TNFA) | 70 of 72 | — | 0 |
| Supplementary Fig. 3f | 44 of 44 | — | 0 |
| Supplementary Fig. 7j | 72 of 72 | — | 0 |
| Supplementary Fig. 13a | 60 of 60 | — | 0 |
| Supplementary Fig. 16f | 84 of 84 | 36 of 36 (IFNG⁺ CD4 column, not reproduced) | 0 |

For Figs. 1f and 6n the script reads the axis from the centres of the tick labels, which sit slightly off the tick marks, so its list of unmatched values is approximate. Read against the tick marks, 67 of the 72 Fig. 1f values again lie on a measured dot (within 0.9 pt). Of the other 5, 3 have dots partly hidden by the black error bars (macrophages, tumour, 12.32; CD3, normal, 1.08; CD3, tumour, 1.71), and the published panel shows no dot for 2 (neutrophils, normal, 0.95; NK cells, normal, 0.82). The 2 Fig. 6n values the script leaves unmatched (TNFa, group 4, 587.1 and 426) both have a visible dot in the published panel. In Fig. 1f the error bars are as long as the standard error of the six file values (12 of 12 bars; for example macrophages, tumour: bar 1.61, s.e.m. 1.58, s.d. 3.86), while the legend says "Bar graphs show mean ± s.d." (`figure_error_bars.csv`).

## Figure overlays

The article is CC BY-NC-ND 4.0, so the committed images are replots, not copies of the published panels: grey circles are the dot centres measured on the published panel, red dashes are the values reproduced by `runif()`, in the panel's own axis units. The side-by-side overlays on the published pixels are written to `sources/overlays_local/` and not committed.

![Fig. 1f replot](overlays/figure_1f_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Fig. 1f (CC BY-NC-ND 4.0), replotted with the Source Data values.

![Fig. 6n replot](overlays/figure_6n_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Fig. 6n (CC BY-NC-ND 4.0), replotted with the Source Data values.

![Supplementary Fig. 3f replot](overlays/figure_S3f_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Supplementary Fig. 3f (CC BY-NC-ND 4.0), replotted with the Source Data values.

![Supplementary Fig. 7j replot](overlays/figure_S7j_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Supplementary Fig. 7j (CC BY-NC-ND 4.0), replotted with the Source Data values.

![Supplementary Fig. 13a replot](overlays/figure_S13a_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Supplementary Fig. 13a (CC BY-NC-ND 4.0), replotted with the Source Data values.

![Supplementary Fig. 16f replot](overlays/figure_S16f_replot.png)

Dot positions measured from Zhang et al., *Nature Communications* 2026, Supplementary Fig. 16f (CC BY-NC-ND 4.0), replotted with the Source Data values.

## Blocks by seed

One generator (R `runif`, default Mersenne-Twister) and one seed, 123. By sheet (`blocks.csv` has one row per group):

| Sheet | Panels | Groups | Cells | Draws used |
|---|---|---|---|---|
| Fig1 | 1d, 1f, 1k | 16 | 106 | 5094-12645 |
| Fig2 | 2b, 2c, 2e, 2g | 13 | 78 | 7348-16799 |
| Fig3 | 3i | 3 | 18 | 20985-21002 |
| Fig5 | 5p | 3 | 18 | 23234-23251 |
| Fig6 | 6n | 12 | 72 | 23334-24323 |
| Supplementary Figure 3 | 3f | 4 | 44 | 6114-6177 |
| Supplementary Figure 4 | 4a, 4b, 4c, 4f, 4j | 16 | 102 | 5178-18051 |
| Supplementary Figure 5 | 5d, 5e | 9 | 54 | 5466-13531 |
| Supplementary Figure 6 | 6d | 8 | 48 | 5260-5443 |
| Supplementary Figure 7 | 7d, 7e, 7h, 7j | 24 | 144 | 5598-14203 |
| Supplementary Figure 10 | 10e, 10h, 10i, 10k, 10l | 23 | 138 | 4914-6389 |
| Supplementary Figure 12 | 12c,d | 9 | 54 | 6636-7915 |
| Supplementary Figure 13 | 13a, 13b, 13c, 13d | 27 | 162 | 15116-18499 |
| Supplementary Figure 16 | 16c, 16f | 18 | 108 | 19418-21011 |
| Supplementary Figure 19 | 19n | 2 | 12 | 23212-23223 |
| Supplementary Figure 22 | 22a | 2 | 12 | 11052-11063 |
| **Total** | | **189** | **1170** | 4914-24323 |

The "Draws used" column gives each sheet's first and last draw; sheets interleave within the stream. 1,164 distinct draws are used, and 18,246 draws between the groups are not found in the workbook.

## Supporting observations (`python checks.py`)

1. **Stream layout.** 110 of the 186 steps from one group to the next are consecutive draws. Within a variable, 111 of 112 neighbouring group pairs are drawn in row order (the exception: Fig. 2g distance, cKO before WT).
2. **Shared bounds.** Both groups of a variable often share one range, for example all five non-macrophage cell types of Fig. 1f (`runif(6, 0, 1)` to `runif(6, 0, 3)` for normal and tumour alike) and four of the five Supplementary Fig. 13a populations.
3. **P values in the Source Data (Supplementary Fig. 10).** The workbook's tables of ten pairwise P values per panel equal two-sided Student's t-tests on the unrounded `runif()` values for 48 of 50 pairs (all 10 in panels e, i, k), against 23 of 50 on the published 2-decimal values. The two exceptions are one pair each in panels h and l, whose day-0 groups are not reproduced.
4. **P values printed on the main figures.** Fig. 1d, 1f, 1k (paired t), Fig. 2b, 2c, 2e, 2g, Fig. 5p and the IFNG, GZMB and TNFa plots of Fig. 6n (Welch): 35 of 36 printed P values equal the named test on the unrounded generated values, 33 of 36 on the published values. Fig. 2c IL17⁺ CD4 (printed 0.074) also matches, although its wt group is not reproduced. The exception is Fig. 5p ACT1 vs ACT2, printed 0.016, where the test gives 0.0016 (ACT1 vs ACT3 0.18 and ACT2 vs ACT3 0.019 agree). The six P values of the Fig. 6n KI67 plot are not tested: its groups are not reproduced.
   **Supplementary Fig. 3f.** The figure prints 3.8e-07 (h_Normal) and 8.4e-13 (h_Tumor). Two-sided Welch's t-tests of HIF1A⁻ against HIF1A⁺ on the unrounded generated values give 3.8e-07 and 8.4e-13; on the 2-decimal file values they give 3.7e-07 and 8.5e-13.
5. **Group sizes** match the legends: 11 cells per group in Fig. 1k and Supplementary Fig. 3f ("n = 11"), 6 in Fig. 1d and 1f ("n = 6 patients") and in the mouse and cell-preparation panels (182 groups of 6, 6 of 11, one 12-cell column holding N and T of Supplementary Fig. 4b).
6. **The figures plot these values.** See "Figure comparison".

## Not explained

- **Unused draws.** 76 gaps of 3 to 2,964 draws (18,246 in all) separate the reproduced groups, and draws 1–4,913 precede them. They may belong to panels not found, or to values in a form we did not test.
- **Near-misses.** Eight groups at a stream position next to a reproduced group equal it in some cells only, with differences up to 0.016: Supplementary Fig. 19n ACT3 (5 of 6), Fig. 2c IL17 wt (3 of 6), Supplementary Fig. 4b Neu N (4 of 6) and CD3 T (5 of 6), and Supplementary Fig. 4c spleen and lymph-node N and T (6, 4, 6 and 3 of 6). They are not counted as reproduced; `checks.py` lists them.
- **Other columns on the same sheets** (for example Supplementary Fig. 16f IFNG⁺ CD4, the day-0 groups of Supplementary Fig. 10h and 10l) are not reproduced; `compare.csv` lists only reproduced cells and `source_data_values.csv` all cells.
- **Supplementary Fig. 3f test.** The printed P values equal Welch's t-tests (see "Supporting observations"), but the legend names a two-way ANOVA with Šídák's test, which gives other numbers (5.1e-15 for h_Normal); paired and Student's t-tests on the unrounded generated values also differ (4.0e-07 and 1.1e-09 for h_Normal).
- **Fig. 5p ACT1 vs ACT2** is printed 0.016; the legend's Welch's t-test gives 0.0016.
- **Fig. 1f error bars** match the standard error, not the standard deviation the legend names.

## Open checks

- Columns of the workbook outside the 16 sheets were not searched for this stream, and the reproduced sheets' other columns were searched only for `runif()` from `set.seed(123)`, not other seeds or `rnorm()`.
- Panels other than the six in "Figure comparison" were not digitised.
- A Europe PMC title search found no preprint; theses and other earlier versions were not searched.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20). The screen claimed 139 cells in 12 blocks; this repository extends that to 1,170 cells in 189 groups.
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

- [Nature-Communications-2024-PMC11329676-10.1038--s41467-024-51096-0-hnscc-source-data](https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2024-PMC11329676-10.1038--s41467-024-51096-0-hnscc-source-data): Zhang et al., "ITGB6 modulates resistance to anti-CD276 therapy in head and neck cancer by promoting PF4⁺ macrophage infiltration", *Nature Communications* 2024. Seven authors in common (Caihua Zhang, Kang Li, Maosheng Cheng, Shuang Chen, Rongsong Ling, Cheng Wang, Demeng Chen). 1,148 Source Data cells equal R `runif()` after `set.seed(42)` and `set.seed(123)`.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(5115, 34, 56.0)` | 5104–5114 | 11 of 11 |
| F2B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6245, 8, 15.0)` | 6233–6244 | 12 of 12 |
| F3B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6889, 10, 15.0)` | 6877–6888 | 12 of 12 |
| F4B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(15483, 8, 14.0)` | 15471–15482 | 12 of 12 |
| F4B2 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(15499, 2, 8.0)` | 15487–15498 | 12 of 12 |
| F4B3 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(15127, 8, 19.0)` | 15115–15126 | 12 of 12 |
| F4B4 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(15269, 6, 12.0)` | 15257–15268 | 12 of 12 |
| F5B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6124, 0, 9.0)` | 6113–6123 | 11 of 11 |
| F5B2 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6135, 24, 56.0)` | 6124–6134 | 11 of 11 |
| F5B3 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6166, 0, 8.0)` | 6155–6165 | 11 of 11 |
| F5B4 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(6177, 69, 94.0)` | 6166–6176 | 11 of 11 |
| F6B1 | 41467_2026_76388_MOESM6_ESM.xlsx  | — (R's generator) | R: `set.seed(123)`, then `runif(5621, 6, 16.0)` | 5609–5620 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `source_data_values.csv` | every numeric cell of the 16 sheets: sheet, cell, panel, variable, group, value as stored |
| `blocks.csv` | the 189 groups: sheet, panel, variable, group, cells, first and last draw, bounds |
| `generate.R` | the complete generating program |
| `replay.py` | NumPy replay; writes `compare.csv`, exits non-zero on a mismatch |
| `replay.R` | the same comparison in base R |
| `compare.csv` | published, generated and difference for every reproduced cell |
| `checks.py` | stream layout, bounds, near-misses, P values, group sizes |
| `make_overlays.py` | digitises six plotted panels and compares them with the file |
| `fetch_sources.py` | downloads the published PDFs that the figure scripts read into `sources/` (public PMC Open Access copy, SHA-256 checked); the scripts call it themselves |
| `figure_points.csv`, `figure_comparison.csv`, `figure_error_bars.csv` | measured dots, per-panel summary, Fig. 1f error bars |
| `overlays/` | replots of the measured dots with the reproduced values |
| `requirements.txt` | `numpy`, `scipy`, `pymupdf`, `matplotlib` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
Rscript generate.R
python make_overlays.py   # first downloads what it reads into sources/ (fetch_sources.py)
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Funding). "This work is supported by the National Natural Science Foundation of China (82304069, 824B2086, 82600022, 82673410) and the Guangzhou Municipal Science and Technology Bureau (2024B03J1384)."
