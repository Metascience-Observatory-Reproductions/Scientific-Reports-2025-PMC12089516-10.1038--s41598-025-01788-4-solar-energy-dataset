# Reproducing data in "Artificial intelligence based hybrid solar energy systems with smart materials and adaptive photovoltaics for sustainable power generation" with a random number generator

**Summary**

- All **2,196 cells** of the paper's supplementary Table S1 (6 numeric columns x 366 daily rows, 1 January to 31 December 2024) are reproduced by one seeded NumPy stream: `np.random.seed(42)`, then six `np.random.normal(mean, sd, 366)` draws in column order, each clipped to a bound.
- 2,157 cells equal the raw draw to about 15 significant digits (largest difference 7e-12). The other 39 cells sit exactly on a bound (200, 1100, 45, 20, 0, 1800, 1600), and in every one of them the raw draw lies beyond that bound.
- The paper presents Table S1 as the dataset from a year of on-site measurement at Sitapura, Jaipur. It does not say any column was simulated or generated.
- Supporting observations: the six columns are statistically independent of each other and of the calendar (all 15 pairwise |r| < 0.1). Irradiance is uncorrelated with either energy output, although the paper's own Eq. 1 makes PV power proportional to irradiance.

## Paper

Udit Mamodiya, Indra Kishor, Ramakrishna Garine, Priyam Ganguly, Nithesh Naik. "Artificial
intelligence based hybrid solar energy systems with smart materials and adaptive photovoltaics for
sustainable power generation." *Scientific Reports* 2025; 15: 17370 (published 19 May 2025).
[doi:10.1038/s41598-025-01788-4](https://doi.org/10.1038/s41598-025-01788-4) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12089516).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The supplementary workbook `41598_2025_1788_MOESM1_ESM.xlsx` has one sheet,
`solar_energy_dataset_jan2024_ja`, titled "Table S1: Environmental Parameters and Energy Output
Comparison for AI-Based and Conventional Solar Systems Dataset". It has a date column and six
numeric columns: solar irradiance, ambient temperature, humidity, wind speed, and "AI-Based" and
"Conventional" energy output. `solar_energy_dataset.csv` transcribes it (366 rows). The workbook's
headers are double-encoded text (`mÂ²`); the CSV uses the repaired names.

What the paper says about it (Methods, "Dataset collection and preprocessing"): "A 12-month data
acquisition period (January 2024–January 2025) was selected to record seasonal changes, real-time
environmental factors, and past energy trends at the experimental site in Sitapura, Jaipur,
Rajasthan, India (302022). Table S1 shows the Environmental Parameters and Energy Output Comparison
for AI-Based and Conventional Solar Systems Dataset." Under "Real-time environmental data": "A
real-time environmental dataset was collected for this study." Under "Simulation setup and
parameters": "The simulation was conducted using real-world meteorological data collected over 12
months (January 2024–January 2025)." The Table 10 footnote says: "Experimental metrics are drawn
from one-year field deployment (Sitapura, Jaipur, 2024–25), while additional validations were
supported via simulation in MATLAB/Python." The Data availability statement says: "The data
required to reproduce these findings are available in this article."

The paper describes software ("MATLAB R2023b (MathWorks, USA) and Python 3.9") but does not say
that random numbers were used to build any dataset.

## Finding

```python
import numpy as np

np.random.seed(42)
irradiance   = np.clip(np.random.normal(600, 200, 366), 200, 1100)   # stream draws    0-365
temperature  = np.clip(np.random.normal(30, 5, 366),   None, 45)     # stream draws  366-731
humidity     = np.clip(np.random.normal(50, 15, 366),  20, None)     # stream draws  732-1097
wind         = np.clip(np.random.normal(3, 2, 366),    0, None)      # stream draws 1098-1463
ai_output    = np.clip(np.random.normal(1600, 100, 366), None, 1800) # stream draws 1464-1829
conv_output  = np.clip(np.random.normal(1350, 100, 366), None, 1600) # stream draws 1830-2195
```

- **Columns and order.** The six blocks are consecutive stream positions 0-2195, in the
  workbook's column order (irradiance, temperature, humidity, wind, AI-based, conventional). One
  program seeded once and drew them in order.
- **Distributions.** Normal, with round means and SDs: 600 +/- 200 W/m2, 30 +/- 5 C, 50 +/- 15 %,
  3 +/- 2 m/s, 1600 +/- 100 and 1350 +/- 100 kWh/m2.
- **No rounding.** Published cells carry about 15 significant digits. `replay.py` accepts a cell
  only if it is within 1e-9 of the generator's output.
- **Bounds.** Where a draw falls outside a bound, the published cell holds the bound exactly: 3
  and 2 irradiance cells at 200 and 1100, 1 temperature cell at 45, 4 humidity cells at 20, 18
  wind cells at 0, 8 AI-based cells at 1800, 3 conventional cells at 1600. Each bound is read off
  the published values, so these 39 cells are a consistency check on the clip, not independent
  evidence; but all 39 raw draws lie beyond the bound, and no published cell lies beyond a bound.
  The unreached side of a bound, if any, cannot be known (smallest temperature 16.5, largest
  humidity 89.5).
- **Not stated.** The paper does not say any of these columns was simulated or generated.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, and exits
non-zero on any mismatch. It prints:

    2196 of 2196 published cells reproduced (2157 equal the raw draw, 39 equal the bound the draw was clipped to).

## Published vs generated values

First rows, one clipped row (row 75: irradiance 200, from a raw draw of 76.05) and the last row.
Values are shown to 9 significant digits; `compare.csv` has all 2,196 pairs with the exact
generated value and the difference.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Date</th><th colspan="2">Solar Irradiance (W/m²)</th><th colspan="2">Ambient Temperature (°C)</th><th colspan="2">Humidity (%)</th><th colspan="2">Wind Speed (m/s)</th><th colspan="2">AI-Based Energy Output (kWh/m²)</th><th colspan="2">Conventional Energy Output (kWh/m²)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>2024-01-01</td><td>699.342831</td><td>699.342831</td><td>31.1204624</td><td>31.1204624</td><td>56.1237913</td><td>56.1237913</td><td>4.83265535</td><td>4.83265535</td><td>1541.94766</td><td>1541.94766</td><td>1420.82144</td><td>1420.82144</td></tr>
<tr><td>2</td><td>2024-01-02</td><td>572.34714</td><td>572.34714</td><td>30.062962</td><td>30.062962</td><td>24.4612459</td><td>24.4612459</td><td>3.69297695</td><td>3.69297695</td><td>1658.85784</td><td>1658.85784</td><td>1373.32161</td><td>1373.32161</td></tr>
<tr><td>3</td><td>2024-01-03</td><td>729.537708</td><td>729.537708</td><td>30.4883805</td><td>30.4883805</td><td>65.4373346</td><td>65.4373346</td><td>4.99602022</td><td>4.99602022</td><td>1766.99045</td><td>1766.99045</td><td>1445.31366</td><td>1445.31366</td></tr>
<tr><td>75</td><td>2024-03-15</td><td>200</td><td>200</td><td>31.9203272</td><td>31.9203272</td><td>53.3320066</td><td>53.3320066</td><td>3.20840221</td><td>3.20840221</td><td>1483.00832</td><td>1483.00832</td><td>1339.26979</td><td>1339.26979</td></tr>
<tr><td>366</td><td>2024-12-31</td><td>519.755906</td><td>519.755906</td><td>25.1081361</td><td>25.1081361</td><td>20.0269897</td><td>20.0269897</td><td>1.29895909</td><td>1.29895909</td><td>1601.88496</td><td>1601.88496</td><td>1283.80178</td><td>1283.80178</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Layout.** 366 consecutive daily rows, 2024-01-01 to 2024-12-31 (a leap year), no empty
   cells. The paper describes the acquisition as "January 2024–January 2025". Cells have a median
   of 15 significant digits (2,156 of 2,196 have at least 12).
2. **Round-number bounds.** 39 cells sit on 200, 1100, 45, 20, 0, 1800 or 1600; no cell lies
   beyond them.
3. **Round-number parameters.** Column means are 601.9, 29.8, 51.9, 3.21, 1603.7 and 1348.9, with
   SDs 183.8, 5.09, 14.2, 1.94, 98.1 and 97.4.
4. **No clear seasonal pattern.** The paper says the site has "hot summers, monsoons, and winters". Monthly
   mean temperature ranges only from 28.3 to 31.4 C (daily SD 5.1), and the correlation of each
   weather column with the day number is between -0.03 and +0.06.
5. **Independence between columns.** All 15 pairwise correlations have |r| < 0.1 (largest 0.076).
   Irradiance vs AI-based output is r = -0.042 and vs conventional output r = +0.001, although
   Eq. 1 in the paper gives PV power as proportional to irradiance.
6. **AI-based vs conventional.** AI-based output is higher on 354 of 366 days; the means differ by
   18.9%. The paper's reported improvements (20% and 35% in Table 7, 41.4%, 45.8% in Table 10) do
   not equal this figure, and the paper does not say which of them, if any, is computed from Table S1.
7. **Units.** The daily columns are labelled kWh/m2 with a mean near 1,600 and a 366-day sum of
   586,941. Tables 7 and 8 give "Energy yield (kWh/m2/year)" of 1,620 (proposed), 1,640
   (simulated) and 1,350 (MPPT), which are the size of a single daily row.
8. **No summaries to recompute.** The article reports no mean, SD, range or test statistic
   computed from Table S1.

## Not explained

- How the column parameters (means and SDs) and the bounds were chosen. They are read off the
  published values; the paper does not mention them.
- The paper's Table 2 says irradiance, temperature and humidity were recorded at 1-minute and wind
  speed at 5-minute intervals, and Table S1 has one row per day. How the daily values would be
  derived from such records is not stated.
- Whether the "AI-Based" and "Conventional" columns come from measurements, a simulation or
  neither; the paper's text gives annual yields only.
- Whether other results in the paper (Tables 7-10, Figs. 5-8) use these values. The article does
  not show any plot or statistic that can be traced to Table S1.

## Open checks

- No earlier version (preprint, thesis or conference paper) was found in a web search; none is
  compared.
- The authors' underlying records, if any exist, were not available. A comparison with them would
  show whether any of Table S1 matches measurements.

## Technical notes

- Generator: `numpy_legacy:normal:even` in the detector's naming, i.e. `np.random.RandomState(42)`
  with the legacy polar (Box-Muller) `normal`, which produces values in pairs. Each block has an
  even length (366), so no cached value carries over from one column to the next and the blocks
  are exactly 366 draws apart.
- `np.random.normal(mean, sd, n)` equals `mean + sd * standard_normal(n)`; `replay.py` uses
  `normal` directly.
- Row 1 irradiance: the first draw of seed 42 is 0.4967141530112327, and 600 + 200 x 0.49671415 =
  699.3428306022465; the published cell is 699.342830602246.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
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
| F1B1 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'Ambient Temperature (Â°C)' | `np.random.seed(42)`, then `np.random.normal(30, 5, 732)` | — | 366–731 | 365 of 365 |
| F1B2 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'Conventional Energy Output (kWh/mÂ² | `np.random.seed(42)`, then `np.random.normal(1350, 100, 2196)` | — | 1830–2195 | 363 of 363 |
| F1B3 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'Humidity (%)' | `np.random.seed(42)`, then `np.random.normal(50, 15, 1098)` | — | 732–1097 | 362 of 362 |
| F1B4 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'Solar Irradiance (W/mÂ²)' | `np.random.seed(42)`, then `np.random.normal(600, 200, 366)` | — | 0–365 | 361 of 361 |
| F1B5 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'AI-Based Energy Output (kWh/mÂ²)' | `np.random.seed(42)`, then `np.random.normal(1600, 100, 1830)` | — | 1464–1829 | 358 of 358 |
| F1B6 | 41598_2025_1788_MOESM1_ESM.xlsx [solar_energy_dataset_jan2024_ja], column 'Wind Speed (m/s)' | `np.random.seed(42)`, then `np.random.normal(3, 2, 1464)` | — | 1098–1463 | 348 of 348 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `solar_energy_dataset.csv` | Table S1 of the supplementary workbook, transcribed (366 rows) |
| `replay.py` | regenerates the values with NumPy and compares every cell; exits non-zero on any mismatch |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published - generated), written by `replay.py` |
| `sources/` | the downloaded workbook, for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "Open access funding provided by Manipal Academy of Higher Education, Manipal."
