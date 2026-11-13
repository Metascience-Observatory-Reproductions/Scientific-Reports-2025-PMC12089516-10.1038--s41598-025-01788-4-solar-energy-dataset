"""Consistency checks on the Table S1 dataset of PMC12089516 (no random-number generator needed).

1. Layout: one row per day, 2024-01-01 to 2024-12-31; no gaps; digits stored.
2. Values held at a bound.
3. Column means and SDs.
4. Seasonal pattern: monthly means and the correlation with the day number.
5. Relations between columns: correlations; do the energy outputs follow irradiance?
6. AI-based versus conventional output, row by row, against the paper's reported improvements.
7. Units: daily "kWh/m²" values against the paper's annual "kWh/m²/year" figures.
8. What the paper itself reports about this dataset.

Run:  python checks.py      (numpy only)
"""

import csv
import datetime as dt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "solar_energy_dataset.csv", encoding="utf-8")))
COLS = [c for c in rows[0] if c != "Date"]
short = {c: c.split(" (")[0] for c in COLS}
X = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
dates = [dt.date.fromisoformat(r["Date"]) for r in rows]


def sig_digits(text):
    d = text.replace("-", "").replace(".", "").lstrip("0")
    return len(d)


print("1. Layout")
gaps = sum((b - a).days != 1 for a, b in zip(dates, dates[1:]))
print(f"   {len(rows)} rows, {dates[0]} to {dates[-1]}, {gaps} gaps in the daily sequence; "
      f"2024 is a leap year; the paper describes 'January 2024-January 2025'.")
print(f"   empty cells: {sum(v == '' for r in rows for v in r.values())}")
sd = [sig_digits(r[c]) for r in rows for c in COLS]
print(f"   significant digits per cell: median {int(np.median(sd))}, minimum {min(sd)}, "
      f"cells with 12 or more: {sum(s >= 12 for s in sd)} of {len(sd)}")
print("   (no value is rounded to a sensor resolution; the cells with fewer digits are those held at a bound)")

print("\n2. Values held at a round-number bound (the same value repeated; none lies beyond it)")
BOUNDS = {0: (200, 1100), 1: (None, 45), 2: (20, None), 3: (0, None), 4: (None, 1800), 5: (None, 1600)}
total = 0
for k, c in enumerate(COLS):
    v = X[c]
    lo, hi = BOUNDS[k]
    n_lo = int((v == lo).sum()) if lo is not None else 0
    n_hi = int((v == hi).sum()) if hi is not None else 0
    beyond = int(((v < lo) if lo is not None else np.zeros(len(v), bool)).sum()
                 + ((v > hi) if hi is not None else np.zeros(len(v), bool)).sum())
    total += n_lo + n_hi
    print(f"   {short[c]:26s} at lower bound {lo}: {n_lo:2d}   at upper bound {hi}: {n_hi:2d}   "
          f"beyond a bound: {beyond}   (smallest {v.min():.6g}, largest {v.max():.6g})")
print(f"   total cells at a bound: {total} of 2196")

print("\n3. Column means and standard deviations")
for c in COLS:
    print(f"   {short[c]:26s} mean {X[c].mean():10.3f}  sd {X[c].std(ddof=1):9.3f}")

print("\n4. Seasonal pattern (the paper: 'hot summers, monsoons, and winters')")
month = np.array([d.month for d in dates])
day = np.arange(len(dates))
for c in COLS[:4]:
    mm = [X[c][month == m].mean() for m in range(1, 13)]
    r = np.corrcoef(day, X[c])[0, 1]
    print(f"   {short[c]:26s} monthly means {min(mm):9.2f} to {max(mm):9.2f}  "
          f"(range {max(mm) - min(mm):.2f}, sd of daily values {X[c].std(ddof=1):.2f});  r(day number) = {r:+.3f}")

print("\n5. Correlations between columns (15 pairs)")
pairs = []
for i, a in enumerate(COLS):
    for b in COLS[i + 1:]:
        pairs.append((abs(np.corrcoef(X[a], X[b])[0, 1]), np.corrcoef(X[a], X[b])[0, 1], a, b))
pairs.sort(reverse=True)
print(f"   largest |r| = {pairs[0][0]:.3f} ({short[pairs[0][2]]} vs {short[pairs[0][3]]}); "
      f"{sum(p[0] < 0.1 for p in pairs)} of 15 pairs have |r| < 0.1")
ai, cv, irr = (X[COLS[4]], X[COLS[5]], X[COLS[0]])
print(f"   irradiance vs AI-based output r = {np.corrcoef(irr, ai)[0, 1]:+.3f}; "
      f"vs conventional output r = {np.corrcoef(irr, cv)[0, 1]:+.3f}")
print(f"   (the paper's Eq. 1 makes PV power proportional to irradiance)")

print("\n6. AI-based versus conventional output")
d = ai - cv
print(f"   AI-based greater on {int((d > 0).sum())} of {len(d)} days; mean difference {d.mean():.1f}; "
      f"mean ratio of means {ai.mean() / cv.mean():.4f} ({(ai.mean() / cv.mean() - 1) * 100:.1f}% higher)")
print(f"   the paper reports improvements of 20% and 35% (Table 7), 41.4% (Abstract, Fig. 7d), "
      f"45.8% (Table 10); none equals {(ai.mean() / cv.mean() - 1) * 100:.1f}%")

print("\n7. Units")
print(f"   sum of the 366 daily AI-based values = {ai.sum():,.0f} 'kWh/m²'; mean daily value {ai.mean():.0f}")
print("   the paper's Tables 7 and 8 give 'Energy yield (kWh/m2/year)' of 1,620 (proposed system),")
print("   1,640 (simulated) and 1,350 (MPPT): figures of the size of one daily row, not of the 366-day sum.")

print("\n8. Summary statistics of this dataset in the paper")
print("   The article reports no mean, SD, range or test statistic computed from Table S1; it cites the")
print("   table once, in 'Dataset collection and preprocessing'. Nothing here can be recomputed.")
