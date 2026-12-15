"""Print one paper's current extraction (every sheet), as a checklist for an independent audit.

    python tools/audit_dump.py 22

Items are named as in the audit file: Overview fields by code (O3, O14, ...), indicator rows
V1, V2, ... (order in the sheet), limitation rows Lim1 / FR1 (their own numbers).
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def dump(pid):
    x = pd.ExcelFile(ROOT / "organised_extraction.xlsx")
    for s in x.sheet_names:
        d = x.parse(s, keep_default_na=False)
        d = d[d.iloc[:, 0] == pid]
        if not len(d):
            continue
        print(f"\n=== {s} ===")
        if s.startswith("Overview"):
            for col in d.columns[1:]:
                print(f"{str(col).split(' ')[0]:6} {col[len(str(col).split(' ')[0]) + 1:][:40]:40} | {d.iloc[0][col]}")
        elif s.startswith("Indicators"):
            for i, (_, r) in enumerate(d.iterrows(), 1):
                print(f"V{i:<4} " + " | ".join(f"{str(c).split(' ')[0]}={r[c]}" for c in d.columns[2:]))
        else:
            for _, r in d.iterrows():
                tag = ("Lim" if r.iloc[2] == "Limitation" else "FR") + str(r.iloc[3])
                print(f"{tag:6} {r.iloc[4]}" + (f"  [note: {r.iloc[5]}]" if str(r.iloc[5]).strip() else ""))


if __name__ == "__main__":
    for a in sys.argv[1:]:
        dump(int(a))
