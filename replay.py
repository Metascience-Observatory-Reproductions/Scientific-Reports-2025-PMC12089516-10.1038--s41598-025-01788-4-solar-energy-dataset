"""Regenerate the supplementary Table S1 dataset of PMC12089516 from np.random.seed(42).

Paper: "Artificial intelligence based hybrid solar energy systems with smart materials and
adaptive photovoltaics for sustainable power generation", Scientific Reports 15, 17370 (2025).
https://doi.org/10.1038/s41598-025-01788-4

The supplementary workbook (41598_2025_1788_MOESM1_ESM.xlsx, sheet "solar_energy_dataset_jan2024_ja",
transcribed in solar_energy_dataset.csv) has 366 daily rows (2024-01-01 to 2024-12-31) and six
numeric columns. Each column is one block of np.random.normal(mean, sd, 366), drawn in column
order from one seeded stream (draws 0-365, 366-731, ..., 1830-2195), and then clipped to the
bounds that appear in the published values. Nothing is rounded: the published cells carry about
15 significant digits and equal the generator's output to that precision.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 366
TOL = 1e-9   # the published cells have 15 significant digits; the largest difference seen is ~1e-11

# (column, mean, sd, lower bound, upper bound). A bound is listed only where a published value
# sits on it; the other side of the clip, if any, is never reached in this dataset.
RECIPE = [
    ("Solar Irradiance (W/m²)",           600, 200,  200, 1100),
    ("Ambient Temperature (°C)",           30,   5, None,   45),
    ("Humidity (%)",                       50,  15,   20, None),
    ("Wind Speed (m/s)",                    3,   2,    0, None),
    ("AI-Based Energy Output (kWh/m²)",  1600, 100, None, 1800),
    ("Conventional Energy Output (kWh/m²)", 1350, 100, None, 1600),
]

np.random.seed(42)
raw, gen = {}, {}
for col, mean, sd, lo, hi in RECIPE:
    raw[col] = np.random.normal(mean, sd, N)            # draws 0-365, 366-731, ... in order
    gen[col] = np.clip(raw[col], lo, hi)                # a bound of None leaves that side open

# --- compare with the published dataset ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "solar_energy_dataset.csv", encoding="utf-8")))
assert len(rows) == N, len(rows)

out = [{"row": i + 1, "Date": r["Date"]} for i, r in enumerate(rows)]
tally = {}
for col, mean, sd, lo, hi in RECIPE:
    n_exact = n_bound = n_bad = 0
    maxdiff = 0.0
    for i, r in enumerate(rows):
        pub, g, u = float(r[col]), float(gen[col][i]), float(raw[col][i])
        d = pub - g
        at_bound = g != u                                # the draw was outside the bounds and clipped
        if abs(d) <= TOL:
            if at_bound:
                n_bound += 1
            else:
                n_exact += 1
                maxdiff = max(maxdiff, abs(d))
        else:
            n_bad += 1
        out[i][f"{col}_published"] = r[col]
        out[i][f"{col}_generated"] = repr(g)
        out[i][f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    tally[col] = (n_exact, n_bound, n_bad, maxdiff)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{'column':40s} {'draws':>6s} {'clipped':>8s} {'not matched':>12s} {'max |diff| (draws)':>20s}")
for col, (e, b, bad, m) in tally.items():
    print(f"{col:40s} {e:6d} {b:8d} {bad:12d} {m:20.2e}")
n_exact = sum(v[0] for v in tally.values())
n_bound = sum(v[1] for v in tally.values())
n_bad = sum(v[2] for v in tally.values())
n = len(RECIPE) * N
print(f"\n{n_exact + n_bound} of {n} published cells reproduced "
      f"({n_exact} equal the raw draw, {n_bound} equal the bound the draw was clipped to).")
sys.exit(0 if n_bad == 0 else 1)
