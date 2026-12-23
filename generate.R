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
invisible(runif(62))   # draws 5116-5177: no Source Data cell identified
# Supplementary Figure 4f, ratio, N: sheet "Supplementary Figure 4", cells A35:A40, draws 5178-5183
source_data[["Supplementary Figure 4!A35:A40"]] <- round(runif(6, 0, 8), 2)
# Supplementary Figure 4f, ratio, T: sheet "Supplementary Figure 4", cells A41:A46, draws 5184-5189
source_data[["Supplementary Figure 4!A41:A46"]] <- round(runif(6, 35, 62), 2)
invisible(runif(70))   # draws 5190-5259: no Source Data cell identified
# Supplementary Figure 6d, blood / ratio, ctl: sheet "Supplementary Figure 6", cells A5:A10, draws 5260-5265
source_data[["Supplementary Figure 6!A5:A10"]] <- round(runif(6, 0, 2), 2)
# Supplementary Figure 6d, blood / ratio, cre: sheet "Supplementary Figure 6", cells A11:A16, draws 5266-5271
source_data[["Supplementary Figure 6!A11:A16"]] <- round(runif(6, 79, 94), 2)
invisible(runif(86))   # draws 5272-5357: no Source Data cell identified
# Supplementary Figure 6d, blood / ratio, ctl: sheet "Supplementary Figure 6", cells G5:G10, draws 5358-5363
source_data[["Supplementary Figure 6!G5:G10"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 6d, blood / ratio, cre: sheet "Supplementary Figure 6", cells G11:G16, draws 5364-5369
source_data[["Supplementary Figure 6!G11:G16"]] <- round(runif(6, 0, 7), 2)
invisible(runif(16))   # draws 5370-5385: no Source Data cell identified
# Supplementary Figure 6d, tissue / ratio, ctl: sheet "Supplementary Figure 6", cells J5:J10, draws 5386-5391
source_data[["Supplementary Figure 6!J5:J10"]] <- round(runif(6, 0, 3), 2)
# Supplementary Figure 6d, tissue / ratio, cre: sheet "Supplementary Figure 6", cells J11:J16, draws 5392-5397
source_data[["Supplementary Figure 6!J11:J16"]] <- round(runif(6, 62, 82), 2)
invisible(runif(34))   # draws 5398-5431: no Source Data cell identified
# Supplementary Figure 6d, tissue / ratio, ctl: sheet "Supplementary Figure 6", cells D5:D10, draws 5432-5437
source_data[["Supplementary Figure 6!D5:D10"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 6d, tissue / ratio, cre: sheet "Supplementary Figure 6", cells D11:D16, draws 5438-5443
source_data[["Supplementary Figure 6!D11:D16"]] <- round(runif(6, 18, 32), 2)
invisible(runif(22))   # draws 5444-5465: no Source Data cell identified
# Supplementary Figure 5d, flt3 / SDC3+Mac Prop., blood: sheet "Supplementary Figure 5", cells A4:A9, draws 5466-5471
source_data[["Supplementary Figure 5!A4:A9"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 5d, flt3 / SDC3+Mac Prop., normal: sheet "Supplementary Figure 5", cells A10:A15, draws 5472-5477
source_data[["Supplementary Figure 5!A10:A15"]] <- round(runif(6, 0, 3), 2)
# Supplementary Figure 5d, flt3 / SDC3+Mac Prop., tumor: sheet "Supplementary Figure 5", cells A16:A21, draws 5478-5483
source_data[["Supplementary Figure 5!A16:A21"]] <- round(runif(6, 37, 54), 2)
invisible(runif(28))   # draws 5484-5511: no Source Data cell identified
# Supplementary Figure 5e, folr2 / SDC3+Mac Prop., blood: sheet "Supplementary Figure 5", cells D4:D9, draws 5512-5517
source_data[["Supplementary Figure 5!D4:D9"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 5e, folr2 / SDC3+Mac Prop., normal: sheet "Supplementary Figure 5", cells D10:D15, draws 5518-5523
source_data[["Supplementary Figure 5!D10:D15"]] <- round(runif(6, 0, 3), 2)
# Supplementary Figure 5e, folr2 / SDC3+Mac Prop., tumor: sheet "Supplementary Figure 5", cells D16:D21, draws 5524-5529
source_data[["Supplementary Figure 5!D16:D21"]] <- round(runif(6, 42, 75), 2)
invisible(runif(68))   # draws 5530-5597: no Source Data cell identified
# Supplementary Figure 7d, FOLR2+Mac Prop., wt: sheet "Supplementary Figure 7", cells A3:A8, draws 5598-5603
source_data[["Supplementary Figure 7!A3:A8"]] <- round(runif(6, 7, 15), 2)
# Supplementary Figure 7d, FOLR2+Mac Prop., flt3: sheet "Supplementary Figure 7", cells A9:A14, draws 5604-5609
source_data[["Supplementary Figure 7!A9:A14"]] <- round(runif(6, 7, 16), 2)
# Supplementary Figure 7d, FOLR2+Mac Prop., folr2: sheet "Supplementary Figure 7", cells A15:A20, draws 5610-5615
source_data[["Supplementary Figure 7!A15:A20"]] <- round(runif(6, 6, 16), 2)
# Supplementary Figure 7d, FOLR2+Mac Prop., lyz2: sheet "Supplementary Figure 7", cells A21:A26, draws 5616-5621
source_data[["Supplementary Figure 7!A21:A26"]] <- round(runif(6, 6, 16), 2)
invisible(runif(30))   # draws 5622-5651: no Source Data cell identified
# Supplementary Figure 7e, CCR2+ Mac, wt: sheet "Supplementary Figure 7", cells D3:D8, draws 5652-5657
source_data[["Supplementary Figure 7!D3:D8"]] <- round(runif(6, 1.5, 4), 2)
# Supplementary Figure 7e, CCR2+ Mac, flt3: sheet "Supplementary Figure 7", cells D9:D14, draws 5658-5663
source_data[["Supplementary Figure 7!D9:D14"]] <- round(runif(6, 1.5, 5), 2)
# Supplementary Figure 7e, CCR2+ Mac, folr2: sheet "Supplementary Figure 7", cells D15:D20, draws 5664-5669
source_data[["Supplementary Figure 7!D15:D20"]] <- round(runif(6, 1.5, 3.8), 2)
# Supplementary Figure 7e, CCR2+ Mac, lyz2: sheet "Supplementary Figure 7", cells D21:D26, draws 5670-5675
source_data[["Supplementary Figure 7!D21:D26"]] <- round(runif(6, 1.5, 4), 2)
invisible(runif(4))   # draws 5676-5679: no Source Data cell identified
# Supplementary Figure 7j, mac, wt: sheet "Supplementary Figure 7", cells O3:O8, draws 5680-5685
source_data[["Supplementary Figure 7!O3:O8"]] <- round(runif(6, 75, 92), 2)
# Supplementary Figure 7j, mac, flt3: sheet "Supplementary Figure 7", cells O9:O14, draws 5686-5691
source_data[["Supplementary Figure 7!O9:O14"]] <- round(runif(6, 52, 68), 2)
# Supplementary Figure 7j, mac, folr2: sheet "Supplementary Figure 7", cells O15:O20, draws 5692-5697
source_data[["Supplementary Figure 7!O15:O20"]] <- round(runif(6, 24, 38), 2)
# Supplementary Figure 7j, mac, lyz2: sheet "Supplementary Figure 7", cells O21:O26, draws 5698-5703
source_data[["Supplementary Figure 7!O21:O26"]] <- round(runif(6, 0, 6), 2)
invisible(runif(264))   # draws 5704-5967: no Source Data cell identified
# Supplementary Figure 7j, trm, wt: sheet "Supplementary Figure 7", cells R3:R8, draws 5968-5973
source_data[["Supplementary Figure 7!R3:R8"]] <- round(runif(6, 74, 82), 2)
# Supplementary Figure 7j, trm, flt3: sheet "Supplementary Figure 7", cells R9:R14, draws 5974-5979
source_data[["Supplementary Figure 7!R9:R14"]] <- round(runif(6, 65, 85), 2)
# Supplementary Figure 7j, trm, folr2: sheet "Supplementary Figure 7", cells R15:R20, draws 5980-5985
source_data[["Supplementary Figure 7!R15:R20"]] <- round(runif(6, 0, 7), 2)
# Supplementary Figure 7j, trm, lyz2: sheet "Supplementary Figure 7", cells R21:R26, draws 5986-5991
source_data[["Supplementary Figure 7!R21:R26"]] <- round(runif(6, 0, 6), 2)
invisible(runif(14))   # draws 5992-6005: no Source Data cell identified
# Supplementary Figure 7j, mo-mac, wt: sheet "Supplementary Figure 7", cells U3:U8, draws 6006-6011
source_data[["Supplementary Figure 7!U3:U8"]] <- round(runif(6, 74, 82), 2)
# Supplementary Figure 7j, mo-mac, flt3: sheet "Supplementary Figure 7", cells U9:U14, draws 6012-6017
source_data[["Supplementary Figure 7!U9:U14"]] <- round(runif(6, 0, 8), 2)
# Supplementary Figure 7j, mo-mac, folr2: sheet "Supplementary Figure 7", cells U15:U20, draws 6018-6023
source_data[["Supplementary Figure 7!U15:U20"]] <- round(runif(6, 60, 90), 2)
# Supplementary Figure 7j, mo-mac, lyz2: sheet "Supplementary Figure 7", cells U21:U26, draws 6024-6029
source_data[["Supplementary Figure 7!U21:U26"]] <- round(runif(6, 0, 6), 2)
invisible(runif(14))   # draws 6030-6043: no Source Data cell identified
# Supplementary Figure 4j, Tumor, HIF1A-: sheet "Supplementary Figure 4", cells D50:D55, draws 6044-6049
source_data[["Supplementary Figure 4!D50:D55"]] <- round(runif(6, 0, 9), 2)
# Supplementary Figure 4j, Tumor, HIF1A+: sheet "Supplementary Figure 4", cells D56:D61, draws 6050-6055
source_data[["Supplementary Figure 4!D56:D61"]] <- round(runif(6, 64, 82), 2)
invisible(runif(20))   # draws 6056-6075: no Source Data cell identified
# Supplementary Figure 4j, m_Normal, HIF1A-: sheet "Supplementary Figure 4", cells A50:A55, draws 6076-6081
source_data[["Supplementary Figure 4!A50:A55"]] <- round(runif(6, 0, 6), 2)
# Supplementary Figure 4j, m_Normal, HIF1A+: sheet "Supplementary Figure 4", cells A56:A61, draws 6082-6087
source_data[["Supplementary Figure 4!A56:A61"]] <- round(runif(6, 68, 86), 2)
invisible(runif(26))   # draws 6088-6113: no Source Data cell identified
# Supplementary Figure 3f, h_Normal / SDC3+ macrophage proportion, HIF1A neg: sheet "Supplementary Figure 3", cells A4:A14, draws 6114-6124
source_data[["Supplementary Figure 3!A4:A14"]] <- round(runif(11, 0, 9), 2)
# Supplementary Figure 3f, h_Normal / SDC3+ macrophage proportion, HIF1A pos: sheet "Supplementary Figure 3", cells A15:A25, draws 6125-6135
source_data[["Supplementary Figure 3!A15:A25"]] <- round(runif(11, 24, 56), 2)
invisible(runif(20))   # draws 6136-6155: no Source Data cell identified
# Supplementary Figure 3f, h_Tumor / SDC3+ macrophage proportion, HIF1A neg: sheet "Supplementary Figure 3", cells D4:D14, draws 6156-6166
source_data[["Supplementary Figure 3!D4:D14"]] <- round(runif(11, 0, 8), 2)
# Supplementary Figure 3f, h_Tumor / SDC3+ macrophage proportion, HIF1A pos: sheet "Supplementary Figure 3", cells D15:D25, draws 6167-6177
source_data[["Supplementary Figure 3!D15:D25"]] <- round(runif(11, 69, 94), 2)
invisible(runif(20))   # draws 6178-6197: no Source Data cell identified
# Supplementary Figure 10h, ratio, 3: sheet "Supplementary Figure 10", cells I9:I14, draws 6198-6203
source_data[["Supplementary Figure 10!I9:I14"]] <- round(runif(6, 28, 42), 2)
# Supplementary Figure 10h, ratio, 7: sheet "Supplementary Figure 10", cells I15:I20, draws 6204-6209
source_data[["Supplementary Figure 10!I15:I20"]] <- round(runif(6, 13, 25), 2)
# Supplementary Figure 10h, ratio, 11: sheet "Supplementary Figure 10", cells I21:I26, draws 6210-6215
source_data[["Supplementary Figure 10!I21:I26"]] <- round(runif(6, 9, 25), 2)
# Supplementary Figure 10h, ratio, 18: sheet "Supplementary Figure 10", cells I27:I32, draws 6216-6221
source_data[["Supplementary Figure 10!I27:I32"]] <- round(runif(6, 0, 6), 2)
invisible(runif(6))   # draws 6222-6227: no Source Data cell identified
# Supplementary Figure 10k, ratio, 0: sheet "Supplementary Figure 10", cells O3:O8, draws 6228-6233
source_data[["Supplementary Figure 10!O3:O8"]] <- round(runif(6, 0, 3), 2)
# Supplementary Figure 10k, ratio, 3: sheet "Supplementary Figure 10", cells O9:O14, draws 6234-6239
source_data[["Supplementary Figure 10!O9:O14"]] <- round(runif(6, 8, 15), 2)
# Supplementary Figure 10k, ratio, 7: sheet "Supplementary Figure 10", cells O15:O20, draws 6240-6245
source_data[["Supplementary Figure 10!O15:O20"]] <- round(runif(6, 8, 15), 2)
# Supplementary Figure 10k, ratio, 11: sheet "Supplementary Figure 10", cells O21:O26, draws 6246-6251
source_data[["Supplementary Figure 10!O21:O26"]] <- round(runif(6, 6, 10), 2)
# Supplementary Figure 10k, ratio, 18: sheet "Supplementary Figure 10", cells O27:O32, draws 6252-6257
source_data[["Supplementary Figure 10!O27:O32"]] <- round(runif(6, 0, 3), 2)
invisible(runif(10))   # draws 6258-6267: no Source Data cell identified
# Supplementary Figure 10l, ratio, 3: sheet "Supplementary Figure 10", cells R9:R14, draws 6268-6273
source_data[["Supplementary Figure 10!R9:R14"]] <- round(runif(6, 45, 65), 2)
# Supplementary Figure 10l, ratio, 7: sheet "Supplementary Figure 10", cells R15:R20, draws 6274-6279
source_data[["Supplementary Figure 10!R15:R20"]] <- round(runif(6, 35, 60), 2)
# Supplementary Figure 10l, ratio, 11: sheet "Supplementary Figure 10", cells R21:R26, draws 6280-6285
source_data[["Supplementary Figure 10!R21:R26"]] <- round(runif(6, 20, 30), 2)
# Supplementary Figure 10l, ratio, 18: sheet "Supplementary Figure 10", cells R27:R32, draws 6286-6291
source_data[["Supplementary Figure 10!R27:R32"]] <- round(runif(6, 0, 10), 2)
invisible(runif(68))   # draws 6292-6359: no Source Data cell identified
# Supplementary Figure 10i, ratio, 0: sheet "Supplementary Figure 10", cells L3:L8, draws 6360-6365
source_data[["Supplementary Figure 10!L3:L8"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 10i, ratio, 3: sheet "Supplementary Figure 10", cells L9:L14, draws 6366-6371
source_data[["Supplementary Figure 10!L9:L14"]] <- round(runif(6, 10, 20), 2)
# Supplementary Figure 10i, ratio, 7: sheet "Supplementary Figure 10", cells L15:L20, draws 6372-6377
source_data[["Supplementary Figure 10!L15:L20"]] <- round(runif(6, 18, 25), 2)
# Supplementary Figure 10i, ratio, 11: sheet "Supplementary Figure 10", cells L21:L26, draws 6378-6383
source_data[["Supplementary Figure 10!L21:L26"]] <- round(runif(6, 7, 15), 2)
# Supplementary Figure 10i, ratio, 18: sheet "Supplementary Figure 10", cells L27:L32, draws 6384-6389
source_data[["Supplementary Figure 10!L27:L32"]] <- round(runif(6, 0, 10), 2)
invisible(runif(246))   # draws 6390-6635: no Source Data cell identified
# Supplementary Figure 12c and d, b / ratio, wt: sheet "Supplementary Figure 12", cells J4:J9, draws 6636-6641
source_data[["Supplementary Figure 12!J4:J9"]] <- round(runif(6, 6, 12), 2)
# Supplementary Figure 12c and d, b / ratio, cko: sheet "Supplementary Figure 12", cells J10:J15, draws 6642-6647
source_data[["Supplementary Figure 12!J10:J15"]] <- round(runif(6, 6, 13), 2)
invisible(runif(230))   # draws 6648-6877: no Source Data cell identified
# Supplementary Figure 12c and d, neu / ratio, wt: sheet "Supplementary Figure 12", cells M4:M9, draws 6878-6883
source_data[["Supplementary Figure 12!M4:M9"]] <- round(runif(6, 10, 15), 2)
# Supplementary Figure 12c and d, neu / ratio, cko: sheet "Supplementary Figure 12", cells M10:M15, draws 6884-6889
source_data[["Supplementary Figure 12!M10:M15"]] <- round(runif(6, 10, 15), 2)
invisible(runif(216))   # draws 6890-7105: no Source Data cell identified
# Supplementary Figure 12c and d, cd4 / ratio, wt: sheet "Supplementary Figure 12", cells A4:A9, draws 7106-7111
source_data[["Supplementary Figure 12!A4:A9"]] <- round(runif(6, 6, 12), 2)
# Supplementary Figure 12c and d, cd4 / ratio, cko: sheet "Supplementary Figure 12", cells A10:A15, draws 7112-7117
source_data[["Supplementary Figure 12!A10:A15"]] <- round(runif(6, 9, 19), 2)
invisible(runif(116))   # draws 7118-7233: no Source Data cell identified
# Supplementary Figure 12c and d, cd8 / ratio, wt: sheet "Supplementary Figure 12", cells D4:D9, draws 7234-7239
source_data[["Supplementary Figure 12!D4:D9"]] <- round(runif(6, 5, 11), 2)
# Supplementary Figure 12c and d, cd8 / ratio, cko: sheet "Supplementary Figure 12", cells D10:D15, draws 7240-7245
source_data[["Supplementary Figure 12!D10:D15"]] <- round(runif(6, 10, 22), 2)
invisible(runif(102))   # draws 7246-7347: no Source Data cell identified
# Fig2c, treg / ratio, wt: sheet "Fig2", cells G4:G9, draws 7348-7353
source_data[["Fig2!G4:G9"]] <- round(runif(6, 2, 5), 2)
# Fig2c, treg / ratio, cko: sheet "Fig2", cells G10:G15, draws 7354-7359
source_data[["Fig2!G10:G15"]] <- round(runif(6, 3, 7), 2)
invisible(runif(242))   # draws 7360-7601: no Source Data cell identified
# Fig2c, ifng / ratio, wt: sheet "Fig2", cells M4:M9, draws 7602-7607
source_data[["Fig2!M4:M9"]] <- round(runif(6, 2, 5), 2)
# Fig2c, ifng / ratio, cko: sheet "Fig2", cells M10:M15, draws 7608-7613
source_data[["Fig2!M10:M15"]] <- round(runif(6, 3, 6), 2)
invisible(runif(38))   # draws 7614-7651: no Source Data cell identified
# Fig2c, il17 / ratio, cko: sheet "Fig2", cells J10:J15, draws 7652-7657
source_data[["Fig2!J10:J15"]] <- round(runif(6, 0, 4), 2)
invisible(runif(116))   # draws 7658-7773: no Source Data cell identified
# Fig2b, ifng / ratio, wt: sheet "Fig2", cells A4:A9, draws 7774-7779
source_data[["Fig2!A4:A9"]] <- round(runif(6, 4, 7), 2)
# Fig2b, ifng / ratio, cko: sheet "Fig2", cells A10:A15, draws 7780-7785
source_data[["Fig2!A10:A15"]] <- round(runif(6, 6, 12), 2)
invisible(runif(18))   # draws 7786-7803: no Source Data cell identified
# Fig2b, pdcd1 / ratio, wt: sheet "Fig2", cells D4:D9, draws 7804-7809
source_data[["Fig2!D4:D9"]] <- round(runif(6, 2, 6), 2)
# Fig2b, pdcd1 / ratio, cko: sheet "Fig2", cells D10:D15, draws 7810-7815
source_data[["Fig2!D10:D15"]] <- round(runif(6, 3, 7), 2)
invisible(runif(94))   # draws 7816-7909: no Source Data cell identified
# Supplementary Figure 12c and d, tam / ratio, cko: sheet "Supplementary Figure 12", cells P10:P15, draws 7910-7915
source_data[["Supplementary Figure 12!P10:P15"]] <- round(runif(6, 17, 28), 2)
invisible(runif(160))   # draws 7916-8075: no Source Data cell identified
# Fig2g, distance, cko: sheet "Fig2", cells G26:G31, draws 8076-8081
source_data[["Fig2!G26:G31"]] <- round(runif(6, 0.13, 0.35), 3)
# Fig2g, distance, wt: sheet "Fig2", cells G20:G25, draws 8082-8087
source_data[["Fig2!G20:G25"]] <- round(runif(6, 0.25, 0.65), 3)
invisible(runif(2964))   # draws 8088-11051: no Source Data cell identified
# Supplementary Figure 22a, lesion area, wt: sheet "Supplementary Figure 22", cells A3:A8, draws 11052-11057
source_data[["Supplementary Figure 22!A3:A8"]] <- round(runif(6, 15, 25), 2)
# Supplementary Figure 22a, lesion area, cko: sheet "Supplementary Figure 22", cells A9:A14, draws 11058-11063
source_data[["Supplementary Figure 22!A9:A14"]] <- round(runif(6, 6, 18), 2)
invisible(runif(1348))   # draws 11064-12411: no Source Data cell identified
# Fig1f, Mac / ratio, Normal: sheet "Fig1", cells A19:A24, draws 12412-12417
source_data[["Fig1!A19:A24"]] <- round(runif(6, 0, 2), 2)
# Fig1f, Mac / ratio, Tumor: sheet "Fig1", cells A25:A30, draws 12418-12423
source_data[["Fig1!A25:A30"]] <- round(runif(6, 7, 18), 2)
invisible(runif(4))   # draws 12424-12427: no Source Data cell identified
# Fig1f, Mono / ratio, Normal: sheet "Fig1", cells G19:G24, draws 12428-12433
source_data[["Fig1!G19:G24"]] <- round(runif(6, 0, 2), 2)
# Fig1f, Mono / ratio, Tumor: sheet "Fig1", cells G25:G30, draws 12434-12439
source_data[["Fig1!G25:G30"]] <- round(runif(6, 0, 2), 2)
invisible(runif(4))   # draws 12440-12443: no Source Data cell identified
# Fig1f, CD3 / ratio, Normal: sheet "Fig1", cells D19:D24, draws 12444-12449
source_data[["Fig1!D19:D24"]] <- round(runif(6, 0, 3), 2)
# Fig1f, CD3 / ratio, Tumor: sheet "Fig1", cells D25:D30, draws 12450-12455
source_data[["Fig1!D25:D30"]] <- round(runif(6, 0, 3), 2)
invisible(runif(4))   # draws 12456-12459: no Source Data cell identified
# Fig1f, Neu / ratio, Normal: sheet "Fig1", cells J19:J24, draws 12460-12465
source_data[["Fig1!J19:J24"]] <- round(runif(6, 0, 1), 2)
# Fig1f, Neu / ratio, Tumor: sheet "Fig1", cells J25:J30, draws 12466-12471
source_data[["Fig1!J25:J30"]] <- round(runif(6, 0, 1), 2)
invisible(runif(4))   # draws 12472-12475: no Source Data cell identified
# Fig1f, B / ratio, Normal: sheet "Fig1", cells P19:P24, draws 12476-12481
source_data[["Fig1!P19:P24"]] <- round(runif(6, 0, 1), 2)
# Fig1f, B / ratio, Tumor: sheet "Fig1", cells P25:P30, draws 12482-12487
source_data[["Fig1!P25:P30"]] <- round(runif(6, 0, 1), 2)
invisible(runif(4))   # draws 12488-12491: no Source Data cell identified
# Fig1f, NK / ratio, Normal: sheet "Fig1", cells M19:M24, draws 12492-12497
source_data[["Fig1!M19:M24"]] <- round(runif(6, 0, 1), 2)
# Fig1f, NK / ratio, Tumor: sheet "Fig1", cells M25:M30, draws 12498-12503
source_data[["Fig1!M25:M30"]] <- round(runif(6, 0, 1), 2)
invisible(runif(130))   # draws 12504-12633: no Source Data cell identified
# Fig1d, SDC3+Mac prop., hNormal: sheet "Fig1", cells A3:A8, draws 12634-12639
source_data[["Fig1!A3:A8"]] <- round(runif(6, 0, 5), 2)
# Fig1d, SDC3+Mac prop., hTumor: sheet "Fig1", cells A9:A14, draws 12640-12645
source_data[["Fig1!A9:A14"]] <- round(runif(6, 20, 36), 2)
invisible(runif(442))   # draws 12646-13087: no Source Data cell identified
# Supplementary Figure 4c, marrow / ratio, N: sheet "Supplementary Figure 4", cells D20:D25, draws 13088-13093
source_data[["Supplementary Figure 4!D20:D25"]] <- round(runif(6, 0, 1.5), 2)
# Supplementary Figure 4c, marrow / ratio, T: sheet "Supplementary Figure 4", cells D26:D31, draws 13094-13099
source_data[["Supplementary Figure 4!D26:D31"]] <- round(runif(6, 0, 2), 2)
invisible(runif(414))   # draws 13100-13513: no Source Data cell identified
# Supplementary Figure 5e, lyz2 / SDC3+Mac Prop., blood: sheet "Supplementary Figure 5", cells G4:G9, draws 13514-13519
source_data[["Supplementary Figure 5!G4:G9"]] <- round(runif(6, 0, 4), 2)
# Supplementary Figure 5e, lyz2 / SDC3+Mac Prop., normal: sheet "Supplementary Figure 5", cells G10:G15, draws 13520-13525
source_data[["Supplementary Figure 5!G10:G15"]] <- round(runif(6, 0, 3), 2)
# Supplementary Figure 5e, lyz2 / SDC3+Mac Prop., tumor: sheet "Supplementary Figure 5", cells G16:G21, draws 13526-13531
source_data[["Supplementary Figure 5!G16:G21"]] <- round(runif(6, 24, 45), 2)
invisible(runif(648))   # draws 13532-14179: no Source Data cell identified
# Supplementary Figure 7h, area, wt: sheet "Supplementary Figure 7", cells J3:J8, draws 14180-14185
source_data[["Supplementary Figure 7!J3:J8"]] <- round(runif(6, 18, 29), 2)
# Supplementary Figure 7h, area, flt3: sheet "Supplementary Figure 7", cells J9:J14, draws 14186-14191
source_data[["Supplementary Figure 7!J9:J14"]] <- round(runif(6, 15, 21), 2)
# Supplementary Figure 7h, area, folr2: sheet "Supplementary Figure 7", cells J15:J20, draws 14192-14197
source_data[["Supplementary Figure 7!J15:J20"]] <- round(runif(6, 15, 24), 2)
# Supplementary Figure 7h, area, lyz2: sheet "Supplementary Figure 7", cells J21:J26, draws 14198-14203
source_data[["Supplementary Figure 7!J21:J26"]] <- round(runif(6, 6, 16), 2)
invisible(runif(912))   # draws 14204-15115: no Source Data cell identified
# Supplementary Figure 13a, il1b / ratio, wt: sheet "Supplementary Figure 13", cells G4:G9, draws 15116-15121
source_data[["Supplementary Figure 13!G4:G9"]] <- round(runif(6, 8, 19), 2)
# Supplementary Figure 13a, il1b / ratio, cko: sheet "Supplementary Figure 13", cells G10:G15, draws 15122-15127
source_data[["Supplementary Figure 13!G10:G15"]] <- round(runif(6, 8, 19), 2)
invisible(runif(130))   # draws 15128-15257: no Source Data cell identified
# Supplementary Figure 13a, b / ratio, wt: sheet "Supplementary Figure 13", cells J4:J9, draws 15258-15263
source_data[["Supplementary Figure 13!J4:J9"]] <- round(runif(6, 6, 12), 2)
# Supplementary Figure 13a, b / ratio, cko: sheet "Supplementary Figure 13", cells J10:J15, draws 15264-15269
source_data[["Supplementary Figure 13!J10:J15"]] <- round(runif(6, 6, 12), 2)
invisible(runif(32))   # draws 15270-15301: no Source Data cell identified
# Supplementary Figure 13a, neu / ratio, wt: sheet "Supplementary Figure 13", cells M4:M9, draws 15302-15307
source_data[["Supplementary Figure 13!M4:M9"]] <- round(runif(6, 38, 52), 2)
# Supplementary Figure 13a, neu / ratio, cko: sheet "Supplementary Figure 13", cells M10:M15, draws 15308-15313
source_data[["Supplementary Figure 13!M10:M15"]] <- round(runif(6, 36, 52), 2)
invisible(runif(158))   # draws 15314-15471: no Source Data cell identified
# Supplementary Figure 13a, cd3 / ratio, wt: sheet "Supplementary Figure 13", cells A4:A9, draws 15472-15477
source_data[["Supplementary Figure 13!A4:A9"]] <- round(runif(6, 8, 14), 2)
# Supplementary Figure 13a, cd3 / ratio, cko: sheet "Supplementary Figure 13", cells A10:A15, draws 15478-15483
source_data[["Supplementary Figure 13!A10:A15"]] <- round(runif(6, 8, 14), 2)
invisible(runif(4))   # draws 15484-15487: no Source Data cell identified
# Supplementary Figure 13a, nk / ratio, wt: sheet "Supplementary Figure 13", cells D4:D9, draws 15488-15493
source_data[["Supplementary Figure 13!D4:D9"]] <- round(runif(6, 2, 8), 2)
# Supplementary Figure 13a, nk / ratio, cko: sheet "Supplementary Figure 13", cells D10:D15, draws 15494-15499
source_data[["Supplementary Figure 13!D10:D15"]] <- round(runif(6, 2, 8), 2)
invisible(runif(174))   # draws 15500-15673: no Source Data cell identified
# Supplementary Figure 13c, il1b / ratio, wt: sheet "Supplementary Figure 13", cells G20:G25, draws 15674-15679
source_data[["Supplementary Figure 13!G20:G25"]] <- round(runif(6, 8, 18), 2)
# Supplementary Figure 13c, il1b / ratio, cko: sheet "Supplementary Figure 13", cells G26:G31, draws 15680-15685
source_data[["Supplementary Figure 13!G26:G31"]] <- round(runif(6, 8, 16), 2)
invisible(runif(88))   # draws 15686-15773: no Source Data cell identified
# Supplementary Figure 13c, b / ratio, wt: sheet "Supplementary Figure 13", cells J20:J25, draws 15774-15779
source_data[["Supplementary Figure 13!J20:J25"]] <- round(runif(6, 6, 11), 2)
# Supplementary Figure 13c, b / ratio, cko: sheet "Supplementary Figure 13", cells J26:J31, draws 15780-15785
source_data[["Supplementary Figure 13!J26:J31"]] <- round(runif(6, 8, 13), 2)
invisible(runif(288))   # draws 15786-16073: no Source Data cell identified
# Supplementary Figure 13b, cd3 / ratio, wt: sheet "Supplementary Figure 13", cells A20:A25, draws 16074-16079
source_data[["Supplementary Figure 13!A20:A25"]] <- round(runif(6, 11, 19), 2)
# Supplementary Figure 13b, cd3 / ratio, cko: sheet "Supplementary Figure 13", cells A26:A31, draws 16080-16085
source_data[["Supplementary Figure 13!A26:A31"]] <- round(runif(6, 14, 26), 2)
invisible(runif(32))   # draws 16086-16117: no Source Data cell identified
# Supplementary Figure 13b, nk / ratio, wt: sheet "Supplementary Figure 13", cells D20:D25, draws 16118-16123
source_data[["Supplementary Figure 13!D20:D25"]] <- round(runif(6, 4, 9), 2)
# Supplementary Figure 13b, nk / ratio, cko: sheet "Supplementary Figure 13", cells D26:D31, draws 16124-16129
source_data[["Supplementary Figure 13!D26:D31"]] <- round(runif(6, 6, 10), 2)
invisible(runif(190))   # draws 16130-16319: no Source Data cell identified
# Supplementary Figure 13d, b / ratio, wt: sheet "Supplementary Figure 13", cells D36:D41, draws 16320-16325
source_data[["Supplementary Figure 13!D36:D41"]] <- round(runif(6, 4, 9), 2)
# Supplementary Figure 13d, b / ratio, cko: sheet "Supplementary Figure 13", cells D42:D47, draws 16326-16331
source_data[["Supplementary Figure 13!D42:D47"]] <- round(runif(6, 5, 9), 2)
invisible(runif(256))   # draws 16332-16587: no Source Data cell identified
# Supplementary Figure 13d, neu / ratio, wt: sheet "Supplementary Figure 13", cells G36:G41, draws 16588-16593
source_data[["Supplementary Figure 13!G36:G41"]] <- round(runif(6, 14, 26), 2)
# Supplementary Figure 13d, neu / ratio, cko: sheet "Supplementary Figure 13", cells G42:G47, draws 16594-16599
source_data[["Supplementary Figure 13!G42:G47"]] <- round(runif(6, 15, 29), 2)
invisible(runif(188))   # draws 16600-16787: no Source Data cell identified
# Fig2e, ratio, wt: sheet "Fig2", cells D20:D25, draws 16788-16793
source_data[["Fig2!D20:D25"]] <- round(runif(6, 5, 13), 2)
# Fig2e, ratio, cko: sheet "Fig2", cells D26:D31, draws 16794-16799
source_data[["Fig2!D26:D31"]] <- round(runif(6, 18, 31), 2)
invisible(runif(288))   # draws 16800-17087: no Source Data cell identified
# Supplementary Figure 13d, il1b / ratio, wt: sheet "Supplementary Figure 13", cells A36:A41, draws 17088-17093
source_data[["Supplementary Figure 13!A36:A41"]] <- round(runif(6, 3, 9), 2)
invisible(runif(234))   # draws 17094-17327: no Source Data cell identified
# Supplementary Figure 13c, neu / ratio, wt: sheet "Supplementary Figure 13", cells M20:M25, draws 17328-17333
source_data[["Supplementary Figure 13!M20:M25"]] <- round(runif(6, 33, 42), 2)
# Supplementary Figure 13c, neu / ratio, cko: sheet "Supplementary Figure 13", cells M26:M31, draws 17334-17339
source_data[["Supplementary Figure 13!M26:M31"]] <- round(runif(6, 33, 42), 2)
invisible(runif(270))   # draws 17340-17609: no Source Data cell identified
# Supplementary Figure 4b, Mac, T: sheet "Supplementary Figure 4", cells D9:D14, draws 17610-17615
source_data[["Supplementary Figure 4!D9:D14"]] <- round(runif(6, 12, 19), 2)
invisible(runif(96))   # draws 17616-17711: no Source Data cell identified
# Supplementary Figure 4b, mono, T: sheet "Supplementary Figure 4", cells G9:G14, draws 17712-17717
source_data[["Supplementary Figure 4!G9:G14"]] <- round(runif(6, 0, 4), 2)
invisible(runif(38))   # draws 17718-17755: no Source Data cell identified
# Supplementary Figure 4b, neu, T: sheet "Supplementary Figure 4", cells J9:J14, draws 17756-17761
source_data[["Supplementary Figure 4!J9:J14"]] <- round(runif(6, 0, 1), 2)
invisible(runif(32))   # draws 17762-17793: no Source Data cell identified
# Supplementary Figure 4b, cd3, N: sheet "Supplementary Figure 4", cells M3:M8, draws 17794-17799
source_data[["Supplementary Figure 4!M3:M8"]] <- round(runif(6, 0, 1), 2)
invisible(runif(30))   # draws 17800-17829: no Source Data cell identified
# Supplementary Figure 4b, nk, T: sheet "Supplementary Figure 4", cells P9:P14, draws 17830-17835
source_data[["Supplementary Figure 4!P9:P14"]] <- round(runif(6, 0, 1), 2)
invisible(runif(74))   # draws 17836-17909: no Source Data cell identified
# Supplementary Figure 4b, b, N/T: sheet "Supplementary Figure 4", cells S3:S14, draws 17910-17921
source_data[["Supplementary Figure 4!S3:S14"]] <- round(runif(12, 0, 1.5), 2)
invisible(runif(118))   # draws 17922-18039: no Source Data cell identified
# Supplementary Figure 4a, ratio, N: sheet "Supplementary Figure 4", cells A3:A8, draws 18040-18045
source_data[["Supplementary Figure 4!A3:A8"]] <- round(runif(6, 0, 5), 2)
# Supplementary Figure 4a, ratio, T: sheet "Supplementary Figure 4", cells A9:A14, draws 18046-18051
source_data[["Supplementary Figure 4!A9:A14"]] <- round(runif(6, 26, 36), 2)
invisible(runif(436))   # draws 18052-18487: no Source Data cell identified
# Supplementary Figure 13d, nk / ratio, wt: sheet "Supplementary Figure 13", cells J36:J41, draws 18488-18493
source_data[["Supplementary Figure 13!J36:J41"]] <- round(runif(6, 2, 5), 2)
# Supplementary Figure 13d, nk / ratio, cko: sheet "Supplementary Figure 13", cells J42:J47, draws 18494-18499
source_data[["Supplementary Figure 13!J42:J47"]] <- round(runif(6, 3, 6.5), 2)
invisible(runif(918))   # draws 18500-19417: no Source Data cell identified
# Supplementary Figure 16c, lesion area, wt: sheet "Supplementary Figure 16", cells D3:D8, draws 19418-19423
source_data[["Supplementary Figure 16!D3:D8"]] <- round(runif(6, 13, 28), 2)
# Supplementary Figure 16c, lesion area, cko: sheet "Supplementary Figure 16", cells D9:D14, draws 19424-19429
source_data[["Supplementary Figure 16!D9:D14"]] <- round(runif(6, 8, 18), 2)
# Supplementary Figure 16c, lesion area, wt+loxi: sheet "Supplementary Figure 16", cells D15:D20, draws 19430-19435
source_data[["Supplementary Figure 16!D15:D20"]] <- round(runif(6, 8, 18), 2)
# Supplementary Figure 16c, lesion area, cko+loxi: sheet "Supplementary Figure 16", cells D21:D26, draws 19436-19441
source_data[["Supplementary Figure 16!D21:D26"]] <- round(runif(6, 6, 14), 2)
invisible(runif(656))   # draws 19442-20097: no Source Data cell identified
# Supplementary Figure 16f, foxp3 / ratio, wt: sheet "Supplementary Figure 16", cells S5:S10, draws 20098-20103
source_data[["Supplementary Figure 16!S5:S10"]] <- round(runif(6, 0, 6), 2)
# Supplementary Figure 16f, foxp3 / ratio, cko: sheet "Supplementary Figure 16", cells S11:S16, draws 20104-20109
source_data[["Supplementary Figure 16!S11:S16"]] <- round(runif(6, 3, 9), 2)
# Supplementary Figure 16f, foxp3 / ratio, wt+loxi: sheet "Supplementary Figure 16", cells S17:S22, draws 20110-20115
source_data[["Supplementary Figure 16!S17:S22"]] <- round(runif(6, 3, 9), 2)
# Supplementary Figure 16f, foxp3 / ratio, cko+loxi: sheet "Supplementary Figure 16", cells S23:S28, draws 20116-20121
source_data[["Supplementary Figure 16!S23:S28"]] <- round(runif(6, 4, 10), 2)
invisible(runif(108))   # draws 20122-20229: no Source Data cell identified
# Supplementary Figure 16f, il17 / ratio, wt: sheet "Supplementary Figure 16", cells V5:V10, draws 20230-20235
source_data[["Supplementary Figure 16!V5:V10"]] <- round(runif(6, 0, 5), 2)
# Supplementary Figure 16f, il17 / ratio, cko: sheet "Supplementary Figure 16", cells V11:V16, draws 20236-20241
source_data[["Supplementary Figure 16!V11:V16"]] <- round(runif(6, 3, 7), 2)
# Supplementary Figure 16f, il17 / ratio, wt+loxi: sheet "Supplementary Figure 16", cells V17:V22, draws 20242-20247
source_data[["Supplementary Figure 16!V17:V22"]] <- round(runif(6, 3, 7), 2)
# Supplementary Figure 16f, il17 / ratio, cko+loxi: sheet "Supplementary Figure 16", cells V23:V28, draws 20248-20253
source_data[["Supplementary Figure 16!V23:V28"]] <- round(runif(6, 4, 8), 2)
invisible(runif(472))   # draws 20254-20725: no Source Data cell identified
# Supplementary Figure 16f, ifng / ratio, wt: sheet "Supplementary Figure 16", cells Y5:Y10, draws 20726-20731
source_data[["Supplementary Figure 16!Y5:Y10"]] <- round(runif(6, 3, 7), 2)
# Supplementary Figure 16f, ifng / ratio, cko: sheet "Supplementary Figure 16", cells Y11:Y16, draws 20732-20737
source_data[["Supplementary Figure 16!Y11:Y16"]] <- round(runif(6, 6, 13), 2)
# Supplementary Figure 16f, ifng / ratio, wt+loxi: sheet "Supplementary Figure 16", cells Y17:Y22, draws 20738-20743
source_data[["Supplementary Figure 16!Y17:Y22"]] <- round(runif(6, 6, 13), 2)
# Supplementary Figure 16f, ifng / ratio, cko+loxi: sheet "Supplementary Figure 16", cells Y23:Y28, draws 20744-20749
source_data[["Supplementary Figure 16!Y23:Y28"]] <- round(runif(6, 7, 15), 2)
invisible(runif(235))   # draws 20750-20984: no Source Data cell identified
# Fig3i, tsmod, Uninfected: sheet "Fig3", cells R3:R8, draws 20985-20990
source_data[["Fig3!R3:R8"]] <- round(runif(6, 1000, 1500), 1)
# Fig3i, tsmod, SDC3-TSMod: sheet "Fig3", cells R9:R14, draws 20991-20996
source_data[["Fig3!R9:R14"]] <- round(runif(6, 20000, 30000), 1)
# Fig3i, tsmod, ctl: sheet "Fig3", cells R15:R20, draws 20997-21002
source_data[["Fig3!R15:R20"]] <- round(runif(6, 20000, 30000), 1)

# Supplementary Figure 16f pd1 wt uses draws 20988-20993, which Fig3i (above) also uses:
# start the stream again.
set.seed(123)
invisible(runif(20987))   # skip draws 1-20987 again
# Supplementary Figure 16f, pd1 / ratio, wt: sheet "Supplementary Figure 16", cells AB5:AB10, draws 20988-20993
source_data[["Supplementary Figure 16!AB5:AB10"]] <- round(runif(6, 3, 7), 2)
invisible(runif(12))   # draws 20994-21005: no Source Data cell identified
# Supplementary Figure 16f, pd1 / ratio, cko+loxi: sheet "Supplementary Figure 16", cells AB23:AB28, draws 21006-21011
source_data[["Supplementary Figure 16!AB23:AB28"]] <- round(runif(6, 5, 12), 2)
invisible(runif(2200))   # draws 21012-23211: no Source Data cell identified
# Supplementary Figure 19n, ratio, ACT1: sheet "Supplementary Figure 19", cells G3:G8, draws 23212-23217
source_data[["Supplementary Figure 19!G3:G8"]] <- round(runif(6, 15, 24), 2)
# Supplementary Figure 19n, ratio, ACT2: sheet "Supplementary Figure 19", cells G9:G14, draws 23218-23223
source_data[["Supplementary Figure 19!G9:G14"]] <- round(runif(6, 8, 18), 2)
invisible(runif(10))   # draws 23224-23233: no Source Data cell identified
# Fig5p, ratio, ACT1: sheet "Fig5", cells L3:L8, draws 23234-23239
source_data[["Fig5!L3:L8"]] <- round(runif(6, 12, 18), 2)
# Fig5p, ratio, ACT2: sheet "Fig5", cells L9:L14, draws 23240-23245
source_data[["Fig5!L9:L14"]] <- round(runif(6, 8, 15), 2)
# Fig5p, ratio, ACT3: sheet "Fig5", cells L15:L20, draws 23246-23251
source_data[["Fig5!L15:L20"]] <- round(runif(6, 11, 16), 2)
invisible(runif(82))   # draws 23252-23333: no Source Data cell identified
# Fig6n, tnfa / con, ctl: sheet "Fig6", cells S4:S9, draws 23334-23339
source_data[["Fig6!S4:S9"]] <- round(runif(6, 300, 500), 1)
# Fig6n, tnfa / con, CD58-Fc: sheet "Fig6", cells S10:S15, draws 23340-23345
source_data[["Fig6!S10:S15"]] <- round(runif(6, 500, 800), 1)
# Fig6n, tnfa / con, TREM2-Fc: sheet "Fig6", cells S16:S21, draws 23346-23351
source_data[["Fig6!S16:S21"]] <- round(runif(6, 100, 300), 1)
# Fig6n, tnfa / con, Combo-Fc: sheet "Fig6", cells S22:S27, draws 23352-23357
source_data[["Fig6!S22:S27"]] <- round(runif(6, 300, 600), 1)
invisible(runif(238))   # draws 23358-23595: no Source Data cell identified
# Fig6n, ifng / con, ctl: sheet "Fig6", cells M4:M9, draws 23596-23601
source_data[["Fig6!M4:M9"]] <- round(runif(6, 500, 1000), 1)
# Fig6n, ifng / con, CD58-Fc: sheet "Fig6", cells M10:M15, draws 23602-23607
source_data[["Fig6!M10:M15"]] <- round(runif(6, 1000, 2000), 1)
# Fig6n, ifng / con, TREM2-Fc: sheet "Fig6", cells M16:M21, draws 23608-23613
source_data[["Fig6!M16:M21"]] <- round(runif(6, 100, 400), 1)
# Fig6n, ifng / con, Combo-Fc: sheet "Fig6", cells M22:M27, draws 23614-23619
source_data[["Fig6!M22:M27"]] <- round(runif(6, 400, 800), 1)
invisible(runif(680))   # draws 23620-24299: no Source Data cell identified
# Fig6n, gzmb / con, ctl: sheet "Fig6", cells P4:P9, draws 24300-24305
source_data[["Fig6!P4:P9"]] <- round(runif(6, 400, 800), 1)
# Fig6n, gzmb / con, CD58-Fc: sheet "Fig6", cells P10:P15, draws 24306-24311
source_data[["Fig6!P10:P15"]] <- round(runif(6, 750, 1300), 1)
# Fig6n, gzmb / con, TREM2-Fc: sheet "Fig6", cells P16:P21, draws 24312-24317
source_data[["Fig6!P16:P21"]] <- round(runif(6, 150, 350), 1)
# Fig6n, gzmb / con, Combo-Fc: sheet "Fig6", cells P22:P27, draws 24318-24323
source_data[["Fig6!P22:P27"]] <- round(runif(6, 500, 750), 1)

# One row per cell, in the order generated
out <- data.frame(group = rep(names(source_data), lengths(source_data)), value = unlist(source_data, use.names = FALSE))
write.csv(out, "generated_values.csv", row.names = FALSE)
