"""Consistency checks on Supplementary Table S2 (table_s2.csv) that need no generator
except where stated: the paper's summaries recomputed from the sheet, patterns in the
generated columns, and the one control row the generator does not give.

Table S1 (10020_2026_1607_MOESM2_ESM.xlsx, "Table S1 Baseline characteristics") is typed in
below as TABLE_S1, cell text as printed.
"""

import csv
import random
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_s2.csv", encoding="utf-8")))
S = [r for r in rows if r["grade"] == "sepsis"]
C = [r for r in rows if r["grade"] == "control"]


def col(rs, name):
    return np.array([float(r[name]) for r in rs])


# Table S1, as printed: (sepsis, control, p, statistic)
TABLE_S1 = {
    "n": ("50", "31", "", ""),
    "Female": ("19 (23.5%)", "5 (6.2%)", "0.036", "4.39"),
    "Male": ("31 (38.3%)", "26 (32.1%)", "", ""),
    "age, mean ± sd": ("61.56 ± 12.08", "53.742 ± 15.273", "0.02", "2.556"),
    "WBC, median (IQR)": ("9.91 (7.1, 16.3)", "6.1 (4.9, 6.81)", "<0.001", ""),
    "N%, median (IQR)": ("91.7 (88.7, 95.325)", "62.9 (53.88, 71.94)", "<0.001", ""),
    "L%, median (IQR)": ("3.735 (2.2, 7)", "26.8 (17.575, 33.345)", "<0.001", ""),
    "N, median (IQR)": ("9.01 (6.25, 14.35)", "3.7 (2.765, 4.72)", "<0.001", ""),
    "L, median (IQR)": ("0.425 (0.2, 0.6)", "1.5 (1.165, 1.77)", "<0.001", ""),
    "CD4, median (IQR)": ("282 (125.5, 395.25)", "516 (392.5, 651.5)", "<0.001", ""),
    "CD8, median (IQR)": ("320.5 (145.75, 422)", "427 (291.5, 512.5)", "0.025", ""),
    "Ca2+, mean ± sd": ("2.006 ± 0.11766", "2.37 ± 0.085401", "<0.001", "-14.941"),
    "SOFA, mean ± sd": ("3.92 ± 1.2591", "0 ± 0", "<0.001", "22.0148"),
    "MPO-DNA, mean ± sd": ("3.508 ± 0.90478", "1.5703 ± 0.58107", "<0.001", "11.735"),
    "NE-DNA, mean ± sd": ("3.4742 ± 1.1015", "1.7806 ± 0.83742", "<0.001", "7.34"),
    "dsDNA, median (IQR)": ("1.475 (1.0175, 2.0575)", "0.42 (0.285, 0.79)", "<0.001", ""),
    "CRP, median (IQR)": ("32.9 (28.7, 36.8)", "7.3 (3.65, 11.35)", "<0.001", ""),
    "PCT, median (IQR)": ("10.05 (5.825, 13.6)", "0.3 (0.2, 0.3)", "<0.001", ""),
    "lactate, median (IQR)": ("3.4 (2.5, 4.15)", "0.9 (0.7, 1.4)", "<0.001", ""),
}


def nums(text):
    return [float(t) for t in text.replace("(", " ").replace(")", " ").replace(",", " ")
            .replace("±", " ").replace("%", " ").split()]


def summary(x, kind):
    if kind == "mean":
        return [x.mean(), x.std(ddof=1)]
    q1, q3 = np.percentile(x, [25, 75])   # R's default quantile (type 7)
    return [np.median(x), q1, q3]


print("1. Table S1 recomputed from all 81 rows of Table S2 (50 sepsis, 31 control).")
n_ok = n_all = 0
for label, (ts, tc, p, stat) in TABLE_S1.items():
    name = label.split(",")[0]
    if name in ("n", "Female", "Male"):
        continue
    kind = "mean" if "mean" in label else "median"
    for rs, printed in ((S, ts), (C, tc)):
        got = summary(col(rs, name), kind)
        want = nums(printed)
        # agreement at the printed precision of each number
        ok = all(abs(g - w) <= 0.5 * 10 ** -max(0, len(t.split(".")[1]) if "." in t else 0) + 1e-9
                 for g, w, t in zip(got, want, printed.replace("(", " ").replace(")", " ")
                                    .replace(",", " ").replace("±", " ").split()))
        n_ok += ok
        n_all += 1
        if not ok:
            print(f"   differs: {label}: printed {printed}, from S2 {[round(g, 4) for g in got]}")
print(f"   {n_ok} of {n_all} summaries (16 variables, two groups) equal the sheet at the printed precision,")
print("   including CRP, PCT and lactate (sepsis CRP median {:.1f}, IQR {:.1f}-{:.1f}).".format(
    *summary(col(S, "CRP"), "median")))
fem = [sum(r["sex"] == "Female" for r in g) for g in (S, C)]
chi = stats.chi2_contingency([[fem[0], 50 - fem[0]], [fem[1], 31 - fem[1]]], correction=False)
print(f"   sex: {fem[0]} and {fem[1]} women; chi-square {chi[0]:.2f}, p = {chi[1]:.3f} (printed 4.39, 0.036);")
print(f"   the printed percentages are of all 81 people: {100 * fem[0] / 81:.1f}% and {100 * fem[1] / 81:.1f}%.")
for name, printed_t in (("age", 2.556), ("Ca2+", -14.941), ("NE-DNA", 7.34)):
    t = stats.ttest_ind(col(S, name), col(C, name))
    print(f"   {name}: Student t = {t.statistic:.3f}, p = {t.pvalue:.2g} (printed statistic {printed_t}"
          + (", p 0.02)" if name == "age" else ")"))
for name, printed_t in (("SOFA", 22.0148), ("MPO-DNA", 11.735)):
    t = stats.ttest_ind(col(S, name), col(C, name), equal_var=False)
    print(f"   {name}: Welch t = {t.statistic:.4f} (printed {printed_t})")
for name in ("CRP", "PCT", "lactate"):
    mw = stats.mannwhitneyu(col(S, name), col(C, name))
    print(f"   {name}: Mann-Whitney p = {mw.pvalue:.1e} (printed <0.001)")

print("\n2. The Results text and Fig. 1B follow from the sheet.")
for name, printed in (("MPO-DNA", "1.570 vs. 3.508"), ("NE-DNA", "1.781 vs. 3.474"), ("dsDNA", "0.638 vs. 1.491")):
    print(f"   {name} means, control vs sepsis: {col(C, name).mean():.3f} vs {col(S, name).mean():.3f} (text: {printed})")
r = stats.pearsonr(col(S, "MPO-DNA"), col(S, "SOFA"))
print(f"   MPO-DNA vs SOFA, sepsis n = 50: R^2 = {r[0] ** 2:.4f} (Fig. 1B legend: R2 = 0.4874)")

print("\n3. In each group, PCT and lactate are one draw seen through two scales.")
for g, rs in (("sepsis", S), ("control rows 53-82", C[:30])):
    p, l = col(rs, "PCT"), col(rs, "lactate")
    viol = sum(1 for i in range(len(p)) for j in range(len(p)) if p[i] > p[j] and l[i] < l[j])
    print(f"   {g}: {len(p)} patients, pairs where higher PCT has lower lactate: {viol}; "
          f"Spearman rho = {stats.spearmanr(p, l)[0]:.4f}")
p, l = col(C, "PCT"), col(C, "lactate")
viol = sum(1 for i in range(len(p)) for j in range(len(p)) if p[i] > p[j] and l[i] < l[j])
print(f"   all 31 controls: {viol} such pairs, all involving row 83 (PCT 0.4, lactate 0.4)")
ps, ls = col(S, "PCT"), col(S, "lactate")
from_rounded = np.round(1.8 + 3.6 * (ps - 2.8) / 16.6, 1)
print(f"   sepsis lactate recomputed from the rounded PCT values: {int(np.sum(from_rounded == ls))} of 50 equal "
      "(from the unrounded draw: 50 of 50, replay.py)")

print("\n4. Ranges of the generated columns (rows that the generator gives).")
for g, rs, rng in (("sepsis", S, "CRP 25-42, PCT 2.8-19.4, lactate 1.8-5.4"),
                   ("control", C[:30], "CRP 1-16, PCT 0.1-0.4, lactate 0.5-1.6")):
    print(f"   {g}: " + ", ".join(f"{c} {col(rs, c).min():g}-{col(rs, c).max():g}" for c in ("CRP", "PCT", "lactate"))
          + f"   (recipe ranges: {rng})")

print("\n5. Control PCT has only 4 distinct values (0.1-0.4); the map is pinned down by the lactate draws.")
u = np.random.RandomState(42).random_sample(80)[50:80]
pc = col(C[:30], "PCT")
fits = [(float(a), float(b)) for a in np.round(np.arange(0, 0.31, 0.01), 2) for b in np.round(np.arange(0.05, 0.61, 0.01), 2)
        if np.all(np.abs(a + b * u - pc) < 0.05)]
print(f"   on a 0.01 grid, {len(fits)} (a, b) pairs reproduce all 30 cells as round(a + b*u, 1): {fits}")

print("\n6. Sheet row 83, the 31st control, is not the next draw of either stream.")
u80 = np.random.RandomState(42).random_sample(81)[80]
rr = random.Random(42)
v30 = [rr.random() for _ in range(31)][30]
print(f"   next NumPy draw (80): PCT {0.1 + 0.3 * u80:.2f}, lactate {0.5 + 1.1 * u80:.2f}; "
      f"next Python draw (30): CRP {1 + 15 * v30:.2f}")
print(f"   published: CRP {C[30]['CRP']}, PCT {C[30]['PCT']}, lactate {C[30]['lactate']} "
      "(lactate 0.4 is below the 0.5-1.6 range of the other 30 controls)")

print("\n7. CD4 and CD8 counts are identical in many sepsis rows.")
for g, rs in (("sepsis", S), ("control", C)):
    same = sum(r["CD4"] == r["CD8"] for r in rs)
    print(f"   {g}: CD4 = CD8 in {same} of {len(rs)} rows")

print("\n8. Absolute neutrophils N against WBC x N% / 100 (within 0.05).")
for g, rs in (("sepsis", S), ("control", C)):
    d = np.abs(col(rs, "WBC") * col(rs, "N%") / 100 - col(rs, "N"))
    print(f"   {g}: {int(np.sum(d <= 0.05 + 1e-9))} of {len(rs)} rows agree; largest gap {d.max():.2f}")
