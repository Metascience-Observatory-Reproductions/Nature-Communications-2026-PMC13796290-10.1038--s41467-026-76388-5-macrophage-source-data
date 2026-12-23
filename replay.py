"""Regenerate 1,170 Source Data values of Zhang et al. 2026 (Nat Commun) from R's set.seed(123); runif().

Paper: "Syndecan-3 couples tumor mechanics to immunosuppressive macrophage identity",
Nature Communications (2026). https://doi.org/10.1038/s41467-026-76388-5

The Source Data workbook (41467_2026_76388_MOESM6_ESM.xlsx) is transcribed in
source_data_values.csv (one row per numeric cell). blocks.csv lists 189 groups of cells. Each
group equals consecutive draws of one R stream:

    set.seed(123)
    u <- runif(24323)                          # the stream; draw k is u[k]
    group <- min + (max - min) * u[first_draw:last_draw]

which is exactly what runif(n, min, max) returns at that point of the stream. The value is then
rounded to the column's printed decimals (2 for most columns; 1 in Fig. 3i and Fig. 6n; 3 in
Fig. 2g).

R's generator is implemented here from its documented algorithm (set.seed scrambling, then the
Mersenne Twister, unif_rand = 32-bit word * 2^-32). `Rscript replay.R` gives the same numbers from
R itself.

Run:  python replay.py   (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 123


# ------------------------------------------------------------ R's RNG, in NumPy ------------
def r_set_seed(seed):
    """R's set.seed(seed) for the default Mersenne-Twister: scramble, then load the state."""
    s = seed & 0xFFFFFFFF
    for _ in range(50):
        s = (69069 * s + 1) & 0xFFFFFFFF
    words = []
    for _ in range(625):
        s = (69069 * s + 1) & 0xFFFFFFFF
        words.append(s)
    key = np.array(words[1:], dtype=np.uint32)   # words[0] is R's mti slot, reset to 624
    rs = np.random.RandomState()
    rs.set_state(("MT19937", key, 624, 0, 0.0))
    return rs


def r_runif(rs, n):
    """n draws of R's unif_rand(): 32-bit word * 2^-32, nudged off 0 and 1."""
    w = rs.randint(0, 2**32, size=n, dtype=np.uint32).astype(np.float64)
    u = w * 2.3283064365386963e-10
    i32 = 2.328306437080797e-10
    return np.where(u <= 0.0, 0.5 * i32, np.where(1.0 - u <= 0.0, 1.0 - 0.5 * i32, u))


def decimals(text):
    """Decimal places of a stored value, e.g. '51.72' -> 2, '20513.7' -> 1, '5.0' -> 0."""
    if "." not in text or text.endswith(".0"):
        return 0
    return len(text.split(".")[1])


# ------------------------------------------------------------ data ------------------------
values = {(r["sheet"], r["cell"]): r for r in csv.DictReader(open(HERE / "source_data_values.csv", encoding="utf-8"))}
blocks = list(csv.DictReader(open(HERE / "blocks.csv", encoding="utf-8")))

n_draws = max(int(b["last_draw"]) for b in blocks)
u = r_runif(r_set_seed(SEED), n_draws)          # u[k - 1] is R's u[k]


def cells_of(rng):
    """'A34:A44' -> ['A34', ..., 'A44'] (one column)."""
    a, b = rng.split(":")
    col = a.rstrip("0123456789")
    return [f"{col}{k}" for k in range(int(a[len(col):]), int(b[len(col):]) + 1)]


# ------------------------------------------------------------ compare ---------------------
out, ok, total = [], 0, 0
fails = []
for b in blocks:
    lo, hi = float(b["min"]), float(b["max"])
    cells = cells_of(b["cells"])
    first = int(b["first_draw"])
    pubs = [values[(b["sheet"], c)]["value"] for c in cells]
    dec = max(decimals(p) for p in pubs)
    for k, (cell, ptxt) in enumerate(zip(cells, pubs)):
        draw = first + k
        gen = lo + (hi - lo) * float(u[draw - 1])
        pub = float(ptxt)
        same = round(gen, dec) == pub
        ok += same
        total += 1
        if not same:
            fails.append((b["block"], b["sheet"], cell, pub, gen))
        d = pub - gen
        row = values[(b["sheet"], cell)]
        out.append({
            "block": b["block"], "sheet": b["sheet"], "cell": cell, "panel": row["panel"],
            "variable": row["variable"], "group": row["group"], "draw": draw,
            "min": b["min"], "max": b["max"], "decimals": dec,
            "published": ptxt, "generated": repr(gen), "diff": "0" if d == 0 else f"{d:.2e}",
        })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

sheets = {}
for r in out:
    sheets.setdefault(r["sheet"], 0)
    sheets[r["sheet"]] += 1
print(f"R set.seed({SEED}); runif(): {len(blocks)} groups, draws {min(int(b['first_draw']) for b in blocks)}-{n_draws} of the stream")
def sheet_order(s):
    return (s.startswith("Supp"), int(s.split()[-1]) if s.startswith("Supp") else int(s[3:]))


for s, n in sorted(sheets.items(), key=lambda kv: sheet_order(kv[0])):
    print(f"  {s:26s} {n:4d} cells")
for f_ in fails:
    print("MISMATCH", f_)
print(f"{ok} of {total} Source Data values reproduced at their printed precision.")
sys.exit(0 if ok == total else 1)
