"""Print the "Blocks by seed" table of README.md: one row per generator and seed, with the
blocks, cells and draws that replay.py reproduces. Cell counts are read from compare.csv."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))

# (generator, seed, column, group, first draw) for each block in replay.py
BLOCKS = [
    ("NumPy legacy `np.random.rand`", 42, "PCT", "sepsis", 0),
    ("NumPy legacy `np.random.rand`", 42, "lactate", "sepsis", 0),
    ("NumPy legacy `np.random.rand`", 42, "PCT", "control", 50),
    ("NumPy legacy `np.random.rand`", 42, "lactate", "control", 50),
    ("Python `random.uniform`", 42, "CRP", "sepsis", 0),
    ("Python `random.uniform`", 42, "CRP", "control", 0),
]

table = {}
for gen, seed, c, grp, first in BLOCKS:
    cells = [r for r in rows if r["grade"] == grp and r[f"{c}_generated"]]
    lo, hi = first, first + len(cells) - 1
    srow = f"{cells[0]['sheet_row']}-{cells[-1]['sheet_row']}"
    t = table.setdefault((gen, seed), {"blocks": 0, "cells": 0, "draws": set(), "where": []})
    t["blocks"] += 1
    t["cells"] += len(cells)
    t["draws"].add((lo, hi))
    t["where"].append(f"{c} {grp}, rows {srow} (draws {lo}-{hi})")

print("| seed | generator | blocks | cells | draws used | where (Sheet1) |")
print("|---|---|---|---|---|---|")
nb = nc = 0
for (gen, seed), t in table.items():
    spans = sorted(t["draws"])
    merged = []
    for lo, hi in spans:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    draws = ", ".join(f"{a}-{b}" for a, b in merged)
    print(f"| {seed} | {gen} | {t['blocks']} | {t['cells']} | {draws} | {'; '.join(t['where'])} |")
    nb += t["blocks"]
    nc += t["cells"]
print(f"| total | | {nb} | {nc} | | |")
