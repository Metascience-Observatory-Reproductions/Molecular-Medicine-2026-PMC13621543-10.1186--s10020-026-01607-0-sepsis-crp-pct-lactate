# Reproducing data in "NETs drive CD4⁺ T cell dysfunction in sepsis via mitochondrial ROS and impaired calcium signalling" with a random number generator

**Summary**

- In Supplementary Table S2 ("Baseline clinical data"), the per-patient CRP, PCT and lactate
  values of 50 sepsis patients and 30 of the 31 healthy controls, **240 cells**, are reproduced
  exactly to the printed 1 decimal.
- PCT and lactate come from NumPy's legacy generator with seed 42: one uniform draw per patient,
  used for both columns (sepsis PCT = 2.8 + 16.6u, lactate = 1.8 + 3.6u). CRP comes from Python's
  `random.uniform` with seed 42 (sepsis 25–42, controls 1–16).
- The paper presents these as laboratory measurements of the enrolled patients: "levels of
  C-reactive protein (CRP), procalcitonin (PCT), and lactate, were documented. Further details are
  provided in Table S1 and Table S2." No passage says any value was simulated.
- Table S1's medians and IQRs for CRP, PCT and lactate, like all its other summaries, are
  computed from this sheet.

**Paper.** Hongru Li, Xuan Wang, Keran Sun, Jiachao Wang, Jiao Li, Enhao Zhang, Xiaoqing Li,
Changwei Su, Zixin Li, Yushan Lin, Miao Li, Xiurong Wang, Hong Zhang, Chenhui Li, Lin Wei and
Cuiqing Ma. "NETs drive CD4⁺ T cell dysfunction in sepsis via mitochondrial ROS and impaired
calcium signalling." *Molecular Medicine* 2026; 32: 163.
[doi:10.1186/s10020-026-01607-0](https://doi.org/10.1186/s10020-026-01607-0) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13621543).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open Supplementary Material 3 of the article,
   `10020_2026_1607_MOESM3_ESM.xlsx` (linked from the article page at
   [doi:10.1186/s10020-026-01607-0](https://doi.org/10.1186/s10020-026-01607-0), or from
   [Europe PMC](https://europepmc.org/article/PMC/PMC13621543)). In `Sheet1` ("Table S2 Baseline
   clinical data"), the generated values are columns P (`CRP`), Q (`PCT`) and R (`lactate`), rows
   3–52 (sepsis) and 53–82 (controls); cells P3:R82. `table_s2.csv` in this repository is a
   transcription of the whole sheet (rows 3–83, all 22 columns) with the sheet row number added,
   so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Molecular-Medicine-2026-PMC13621543-10.1186--s10020-026-01607-0-sepsis-crp-pct-lactate.git
   cd Molecular-Medicine-2026-PMC13621543-10.1186--s10020-026-01607-0-sepsis-crp-pct-lactate
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (whose stream has not changed between NumPy
   versions) and Python's built-in `random` module (Mersenne Twister, stable since Python 3.2).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   sepsis   PCT       50 of  50 reproduced  (NumPy rand() draws 0-49, 2.8 + 16.6u)
   sepsis   lactate   50 of  50 reproduced  (NumPy rand() draws 0-49, 1.8 + 3.6u)
   sepsis   CRP       50 of  50 reproduced  (Python random.uniform(25, 42), draws 0-49)
   control  PCT       30 of  30 reproduced  (NumPy rand() draws 50-79, 0.1 + 0.3u)
   control  lactate   30 of  30 reproduced  (NumPy rand() draws 50-79, 0.5 + 1.1u)
   control  CRP       30 of  30 reproduced  (Python random.uniform(1, 16) after reseeding, draws 0-29)
   not generated: control row 83 (CRP 11.6, PCT 0.4, lactate 0.4)

   240 of 240 claimed cells reproduced to the printed 1 decimal.
   ```
   Success is the last line `240 of 240 ...` and exit status 0. It writes `compare.csv` with the
   published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import random
   import numpy as np
   np.random.seed(42)
   random.seed(42)
   u = np.random.rand(3).tolist()
   print([round(2.8 + 16.6 * x, 1) for x in u])          # PCT, sepsis 1-3
   print([round(1.8 + 3.6 * x, 1) for x in u])           # lactate, sepsis 1-3
   print([round(random.uniform(25, 42), 1) for _ in range(3)])  # CRP, sepsis 1-3
   ```
   prints
   ```
   [9.0, 18.6, 15.0]
   [3.1, 5.2, 4.4]
   [35.9, 25.4, 29.7]
   ```
   These equal the published cells Q3:Q5 (PCT 9, 18.6, 15), R3:R5 (lactate 3.1, 5.2, 4.4) and
   P3:P5 (CRP 35.9, 25.4, 29.7) of `Sheet1`.

## Dataset

Table S2 lists, one row per person, 50 sepsis patients (`grade` = sepsis, rows 3–52) and 31
healthy controls (rows 53–83): sex, age, blood counts, CD4 and CD8 counts, calcium, SOFA score,
three NET markers (MPO-DNA, NE-DNA, dsDNA), CRP, PCT, lactate, and for patients vasopressors,
ventilation, renal replacement therapy and the underlying disease.

What the paper says about it:

- Supplementary material caption: "Supplementary Material 3: Table S2. Baseline clinical data."
  Table S1: "The baseline characteristics table contains the basic information of the patients
  mentioned in the article."
- Methods, *Human participants*: "This study included 50 adult patients with sepsis and 31
  healthy controls recruited from the Second Affiliated Hospital of Hebei Medical University."
  "Details of the clinical cohort are provided in the Supplementary Materials." "Laboratory
  parameters, including absolute white blood cell and neutrophil counts as well as levels of
  C-reactive protein (CRP), procalcitonin (PCT), and lactate, were documented. Further details
  are provided in Table S1 and Table S2."
- Declarations: "Written informed consent was obtained from all enrolled patients and healthy
  volunteers prior to sample collection."
- Data availability: "All other raw data and materials supporting the findings of this study are
  available from the corresponding authors upon reasonable request."

The only sentence about simulation concerns mice ("to simulate clinical infection management").

## Finding

```python
import random
import numpy as np

np.random.seed(42)
random.seed(42)

# Sepsis patients, Sheet1 rows 3-52: one uniform draw per patient gives PCT and lactate
u_sepsis = np.random.rand(50)                         # NumPy draws 0-49
pct_sepsis = np.round(2.8 + 16.6 * u_sepsis, 1)       # column Q, "PCT"
lactate_sepsis = np.round(1.8 + 3.6 * u_sepsis, 1)    # column R, "lactate"

# Sepsis patients: CRP from Python's random module
crp_sepsis = []
for i in range(50):                                   # Python draws 0-49
    crp_sepsis.append(round(random.uniform(25, 42), 1))   # column P, "CRP"

# Healthy controls, Sheet1 rows 53-82: Python's generator is seeded again, NumPy's is not
random.seed(42)
u_control = np.random.rand(30)                        # NumPy draws 50-79
pct_control = np.round(0.1 + 0.3 * u_control, 1)      # column Q, "PCT"
lactate_control = np.round(0.5 + 1.1 * u_control, 1)  # column R, "lactate"

crp_control = []
for i in range(30):                                   # Python draws 0-29
    crp_control.append(round(random.uniform(1, 16), 1))   # column P, "CRP"

print("CRP", crp_sepsis + crp_control)
print("PCT", pct_sepsis.tolist() + pct_control.tolist())
print("lactate", lactate_sepsis.tolist() + lactate_control.tolist())
```

- **Ranges.** Each column is uniform on a fixed interval, rounded to 1 decimal: sepsis CRP 25–42,
  PCT 2.8–19.4, lactate 1.8–5.4; controls CRP 1–16, PCT 0.1–0.4, lactate 0.5–1.6.
- **PCT and lactate share one draw per patient**, so within each group lactate is an exact
  increasing function of PCT (check 3). Lactate is computed from the unrounded draw: from the
  rounded PCT values it would come out right in only 45 of 50 sepsis rows.
- **Stream positions.** NumPy is seeded once and runs on from the sepsis rows (draws 0–49) into
  the control rows (50–79). Python's generator is reseeded with 42 before the controls, so control
  CRP repeats the sepsis CRP draws 0–29 on a different scale.
- **Control PCT** takes only four values (0.1–0.4). Its map 0.1 + 0.3u is fixed by the lactate
  draws of the same rows; six (a, b) pairs on a 0.01 grid reproduce all 30 cells (check 5).
- The 31st control (row 83) is not generated (see *Not explained*).
- The paper does not say that any of these values were simulated.

"How to reproduce" above shows how to run and check this.

## Published vs generated values

First and last patients of each group (all 243 cells are in `compare.csv`):

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Group</th><th colspan="2">CRP</th><th colspan="2">PCT</th><th colspan="2">lactate</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>sepsis 1</td><td>35.9</td><td>35.9</td><td>9</td><td>9.0</td><td>3.1</td><td>3.1</td></tr>
<tr><td>4</td><td>sepsis 2</td><td>25.4</td><td>25.4</td><td>18.6</td><td>18.6</td><td>5.2</td><td>5.2</td></tr>
<tr><td>5</td><td>sepsis 3</td><td>29.7</td><td>29.7</td><td>15</td><td>15.0</td><td>4.4</td><td>4.4</td></tr>
<tr><td>51</td><td>sepsis 49</td><td>35.8</td><td>35.8</td><td>11.9</td><td>11.9</td><td>3.8</td><td>3.8</td></tr>
<tr><td>52</td><td>sepsis 50</td><td>31.2</td><td>31.2</td><td>5.9</td><td>5.9</td><td>2.5</td><td>2.5</td></tr>
<tr><td>53</td><td>control 1</td><td>10.6</td><td>10.6</td><td>0.4</td><td>0.4</td><td>1.6</td><td>1.6</td></tr>
<tr><td>54</td><td>control 2</td><td>1.4</td><td>1.4</td><td>0.3</td><td>0.3</td><td>1.4</td><td>1.4</td></tr>
<tr><td>81</td><td>control 29</td><td>13.7</td><td>13.7</td><td>0.2</td><td>0.2</td><td>0.9</td><td>0.9</td></tr>
<tr><td>82</td><td>control 30</td><td>10.1</td><td>10.1</td><td>0.1</td><td>0.1</td><td>0.6</td><td>0.6</td></tr>
<tr><td>83</td><td>control 31</td><td>11.6</td><td>–</td><td>0.4</td><td>–</td><td>0.4</td><td>–</td></tr>
</table>

## Blocks by seed

Two generators are used, each with seed 42 (`python blocks_by_seed.py`):

| seed | generator | blocks | cells | draws used | where (Sheet1) |
|---|---|---|---|---|---|
| 42 | NumPy legacy `np.random.rand` | 4 | 160 | 0-79 | PCT sepsis, rows 3-52 (draws 0-49); lactate sepsis, rows 3-52 (draws 0-49); PCT control, rows 53-82 (draws 50-79); lactate control, rows 53-82 (draws 50-79) |
| 42 | Python `random.uniform` | 2 | 80 | 0-49 | CRP sepsis, rows 3-52 (draws 0-49); CRP control, rows 53-82 (draws 0-29) |
| total | | 6 | 240 | | |

PCT and lactate use the same NumPy draws in each group. Python's generator restarts at seed 42
for the controls, so control CRP and the first 30 sepsis CRP values come from the same draws.

## Supporting observations (`python checks.py`)

1. **Table S1 is computed from this sheet, generated columns included.** All 32 means ± SD and
   medians (IQR) of Table S1 (16 variables, two groups) equal the values recomputed from all 81
   rows of Table S2 at the printed precision. For example, CRP is 32.9 (28.7, 36.8) in sepsis and
   7.3 (3.65, 11.35) in controls, PCT 10.05 (5.825, 13.6) and 0.3 (0.2, 0.3), lactate 3.4
   (2.5, 4.15) and 0.9 (0.7, 1.4). The printed test statistics are reproduced too (sex
   chi-square 4.39, p = 0.036; Ca²⁺ t = −14.941; SOFA Welch t = 22.0148). For age, t = 2.556
   matches, but its Student p is 0.013, against the printed 0.02.
2. **The Results text and Fig. 1B use the same sheet.** The means of MPO-DNA, NE-DNA and dsDNA
   (control vs sepsis: 1.570 vs 3.508, 1.781 vs 3.474, 0.638 vs 1.491) and the Fig. 1B fit of
   MPO-DNA on SOFA (R² = 0.4874) all follow from Table S2.
3. **PCT and lactate move in lockstep.** Among the 50 sepsis patients there is no pair in which
   the patient with higher PCT has lower lactate (Spearman ρ = 0.9988); the same holds for
   controls 1–30 (ρ = 0.9652). Row 83 is the exception (PCT 0.4 with lactate 0.4).
4. **Every generated value lies inside its uniform interval**: sepsis CRP 25.1–41.5, PCT
   3.1–18.9, lactate 1.9–5.3; control CRP 1.1–15.4, PCT 0.1–0.4, lactate 0.5–1.6.
5. **CD4 and CD8 counts are identical** in 41 of the 50 sepsis rows (for example 265 and 265 in
   row 3) and in none of the 31 control rows. These columns are not reproduced by a generator.
6. **Absolute neutrophil count** equals WBC × N% / 100 (within 0.05) in 40 of 50 sepsis and 29 of
   31 control rows; the largest gap is 2.10 (control).

## Other columns and other files

- The other 13 numeric columns of Table S2 (age, WBC, N%, L%, N, L, CD4, CD8, Ca²⁺, SOFA, MPO-DNA,
  NE-DNA, dsDNA) were screened again for this repository, per group and in files of at most three
  columns, with `rngdetect screen`; the saved results are under `screen/`. No column matches.
- CRP, PCT and lactate of patients are not plotted in any figure, so there is no figure
  comparison. Table S1 (summary statistics) and four supplementary figure images
  (Supplementary Material 1) are the paper's other supplementary files.

## Not explained

- **Sheet row 83, the 31st control** (CRP 11.6, PCT 0.4, lactate 0.4). The next draws of the two
  streams give CRP 13.11 (Python draw 30) and PCT 0.36, lactate 1.45 (NumPy draw 80), which do not
  match (check 6). Its lactate of 0.4 lies below the 0.5–1.6 range of the 30 generated controls.
- Why Python's generator is reseeded before the control rows while NumPy's is not.
- The age p-value of 0.02 in Table S1 against 0.013 from Student's t-test on the sheet.

## Open checks

- No published peer-review history was found for this article (the journal page
  [link.springer.com/article/10.1186/s10020-026-01607-0/peer-review](https://link.springer.com/article/10.1186/s10020-026-01607-0/peer-review)
  shows no open reports), so it is not known whether the sheet was supplied at submission or later.
- No earlier version (preprint or thesis) was looked for beyond the article and its supplements.
- The patients' laboratory records, held by the authors ("available from the corresponding
  authors upon reasonable request"), would show the measured CRP, PCT and lactate values.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-24).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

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
| F1B1 | 10020_2026_1607_MOESM3_ESM.xlsx [Sheet1] | `np.random.seed(42)`, then `2.8 + 16.6 * np.random.random_sample(50)` | `rng(42)`, then `2.8 + 16.6 * rand(50, 1)` | 0–49 | 50 of 50 |
| F1B2 | 10020_2026_1607_MOESM3_ESM.xlsx [Sheet1] | `np.random.seed(42)`, then `1.8 + 3.6 * np.random.random_sample(50)` | `rng(42)`, then `1.8 + 3.6 * rand(50, 1)` | 0–49 | 50 of 50 |
| F1B3 | 10020_2026_1607_MOESM3_ESM.xlsx [Sheet1] | `np.random.seed(42)`, then `0.5 + 1.1 * np.random.random_sample(80)` | `rng(42)`, then `0.5 + 1.1 * rand(80, 1)` | 50–79 | 30 of 30 |
| F2B1 | 10020_2026_1607_MOESM3_ESM.xlsx [Sheet1] | `random.seed(42)`, then 50 × `25 + 17 * random.random()` | — | 0–49 | 50 of 50 |
| F2B2 | 10020_2026_1607_MOESM3_ESM.xlsx [Sheet1] | `random.seed(42)`, then 30 × `1 + 15 * random.random()` | — | 0–29 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `table_s2.csv` | Supplementary Table S2 (Sheet1, rows 3–83), transcribed, with the sheet row number |
| `replay.py` | regenerates CRP, PCT and lactate with NumPy and Python `random`, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated (exact) and diff for CRP, PCT and lactate in all 81 rows |
| `checks.py` | Table S1 and the Results text recomputed from the sheet; patterns in the generated columns |
| `blocks_by_seed.py` | prints the "Blocks by seed" table from `compare.csv` |
| `screen/` | `rngdetect screen` inputs and results for the other 13 numeric columns |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python blocks_by_seed.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was supported by the central government guides local funds for science and technology development, China (246Z7709G), Hebei Key R&D Program Project Special Project for the Construction of Beijing-Tianjin-Hebei Collaborative Innovation Community (grant number 22347702D), and Natural Science Youth Foundation of Hebei Province (H2024206108)."
