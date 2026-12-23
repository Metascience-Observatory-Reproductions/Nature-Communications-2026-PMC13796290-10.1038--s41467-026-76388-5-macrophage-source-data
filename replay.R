# Regenerate the 1,170 Source Data values of Zhang et al. 2026 (Nat Commun) in base R.
# Every group in blocks.csv is min + (max - min) * u[first_draw:last_draw], where u is the runif()
# stream after set.seed(123); that is what runif(n, min, max) returns at that point of the stream.
# Compares each value, rounded to the column's printed decimals, with source_data_values.csv.
# Run: Rscript replay.R   (exits non-zero on any mismatch)

vals <- read.csv("source_data_values.csv", colClasses = "character", encoding = "UTF-8")
blocks <- read.csv("blocks.csv", colClasses = "character", encoding = "UTF-8")
key <- paste(vals$sheet, vals$cell)

set.seed(123)
u <- runif(max(as.integer(blocks$last_draw)))

decimals <- function(txt) {
  ifelse(!grepl(".", txt, fixed = TRUE) | grepl("\\.0$", txt), 0L,
         nchar(sub("^[^.]*\\.", "", txt)))
}

ok <- 0L
total <- 0L
for (i in seq_len(nrow(blocks))) {
  b <- blocks[i, ]
  rng <- strsplit(b$cells, ":")[[1]]
  col <- sub("[0-9]+$", "", rng[1])
  rows <- as.integer(sub("^[A-Z]+", "", rng[1])):as.integer(sub("^[A-Z]+", "", rng[2]))
  pub_txt <- vals$value[match(paste(b$sheet, paste0(col, rows)), key)]
  dec <- max(decimals(pub_txt))
  lo <- as.numeric(b$min)
  hi <- as.numeric(b$max)
  gen <- lo + (hi - lo) * u[as.integer(b$first_draw):as.integer(b$last_draw)]
  same <- abs(round(gen, dec) - as.numeric(pub_txt)) < 1e-9
  if (!all(same)) cat("MISMATCH in block", b$block, b$sheet, b$cells, "\n")
  ok <- ok + sum(same)
  total <- total + length(same)
}
cat(sprintf("%d of %d Source Data values reproduced at their printed precision in R.\n", ok, total))
quit(status = if (ok == total) 0 else 1)
