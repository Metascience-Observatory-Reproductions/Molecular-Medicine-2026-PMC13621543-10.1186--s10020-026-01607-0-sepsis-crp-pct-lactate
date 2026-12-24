"""Regenerate the CRP, PCT and lactate columns of Supplementary Table S2
(10020_2026_1607_MOESM3_ESM.xlsx, Sheet1) and compare them cell by cell with table_s2.csv.

NumPy's legacy generator (np.random.seed(42)) gives PCT and lactate: one uniform draw per
patient, used for both columns. Python's `random` module (random.seed(42)) gives CRP.
Every value is rounded to 1 decimal, as printed.

Writes compare.csv (published, generated = exact generator output, diff = published - generated)
and exits non-zero unless every one of the 240 claimed cells is reproduced.
"""

import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---- the generator ---------------------------------------------------------------------
np.random.seed(42)
random.seed(42)

# sepsis patients, sheet rows 3-52 (NumPy draws 0-49, Python draws 0-49)
u_sepsis = np.random.rand(50)
gen = {
    ("sepsis", "PCT"): 2.8 + 16.6 * u_sepsis,
    ("sepsis", "lactate"): 1.8 + 3.6 * u_sepsis,
    ("sepsis", "CRP"): [random.uniform(25, 42) for _ in range(50)],
}

# healthy controls, sheet rows 53-82 (NumPy draws 50-79; Python reseeded, draws 0-29)
random.seed(42)
u_control = np.random.rand(30)
gen[("control", "PCT")] = 0.1 + 0.3 * u_control
gen[("control", "lactate")] = 0.5 + 1.1 * u_control
gen[("control", "CRP")] = [random.uniform(1, 16) for _ in range(30)]

RECIPE = {
    ("sepsis", "PCT"): "NumPy rand() draws 0-49, 2.8 + 16.6u",
    ("sepsis", "lactate"): "NumPy rand() draws 0-49, 1.8 + 3.6u",
    ("sepsis", "CRP"): "Python random.uniform(25, 42), draws 0-49",
    ("control", "PCT"): "NumPy rand() draws 50-79, 0.1 + 0.3u",
    ("control", "lactate"): "NumPy rand() draws 50-79, 0.5 + 1.1u",
    ("control", "CRP"): "Python random.uniform(1, 16) after reseeding, draws 0-29",
}

# ---- compare -------------------------------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
COLS = ["CRP", "PCT", "lactate"]
seen = {"sepsis": 0, "control": 0}
tally = {k: [0, 0] for k in gen}
out = []
for r in rows:
    grade = r["grade"]
    i = seen[grade]
    seen[grade] += 1
    rec = {"sheet_row": r["sheet_row"], "grade": grade, "patient_in_group": i + 1}
    for c in COLS:
        pub = r[c]
        g = gen[(grade, c)]
        if i < len(g):
            x = float(g[i])
            d = float(pub) - x
            rec[f"{c}_published"] = pub
            rec[f"{c}_generated"] = repr(x)
            rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
            tally[(grade, c)][1] += 1
            # the printed value is the generated one rounded to 1 decimal
            tally[(grade, c)][0] += round(x, 1) == float(pub) and abs(d) <= 0.05
        else:  # sheet row 83, the 31st control: no generated value
            rec[f"{c}_published"] = pub
            rec[f"{c}_generated"] = ""
            rec[f"{c}_diff"] = ""
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok = n = 0
for k, (k_ok, k_n) in tally.items():
    print(f"{k[0]:8s} {k[1]:8s} {k_ok:3d} of {k_n:3d} reproduced  ({RECIPE[k]})")
    ok += k_ok
    n += k_n
print("not generated: control row 83 (CRP 11.6, PCT 0.4, lactate 0.4)")
print(f"\n{ok} of {n} claimed cells reproduced to the printed 1 decimal.")
sys.exit(0 if ok == n == 240 else 1)
