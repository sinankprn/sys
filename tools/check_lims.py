"""Check a paper's limitation / future-research evidence.

    python tools/check_lims.py 7 [8 ...]

For every L5 item in evidence/paper_XX.csv: tag, status, basis, whether the quote is found word
for word in the PDF and on which printed page. Also lists workbook Limitations rows that have
no evidence item, and flags any item marked Inferred (not allowed: points must be taken from the
part of the paper where the authors discuss limitations / future research).
"""
import sys
import warnings
from pathlib import Path

import pandas as pd
import pymupdf

sys.path.insert(0, str(Path(__file__).parent))
from evidence import find_quote, page_hint   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main(pid):
    warnings.filterwarnings("ignore")
    doc = pymupdf.open(ROOT / "papers" / f"paper_{pid:02d}.pdf")
    ev = pd.read_csv(ROOT / "evidence" / f"paper_{pid:02d}.csv", dtype=str).fillna("")
    ev = ev[ev["Tag"].str.startswith("L5-")]
    bad = 0
    for _, r in ev.iterrows():
        hit = find_quote(doc, r["Quote"], page_hint(r["Location"], doc)) if r["Quote"] else None
        pg = (doc[hit[0]].get_label() or str(hit[0] + 1)) if hit else "-"
        flag = []
        if r["Quote"] and not hit:
            flag.append("QUOTE NOT FOUND")
        if r["Basis"] == "Inferred":
            flag.append("INFERRED")
        if not r["Quote"] and r["Status"] != "Remove":
            flag.append("NO QUOTE")
        bad += bool(flag)
        print(f"{r['Tag']:10} {r['Status']:15} {r['Basis']:9} p.{pg:5} {' '.join(flag):18} | {r['Quote'][:90]}")
    x = pd.ExcelFile(ROOT / "organised_extraction.xlsx")
    for s in x.sheet_names:
        if s.startswith("Limitations"):
            d = x.parse(s, keep_default_na=False)
            d = d[d.iloc[:, 0] == pid]
            for _, w in d.iterrows():
                tag = f"L5-{'Lim' if w.iloc[2] == 'Limitation' else 'FR'}{w.iloc[3]}"
                if tag not in set(ev["Tag"]):
                    bad += 1
                    print(f"{tag:10} ** workbook row with no evidence item ** | {str(w.iloc[4])[:90]}")
    print(f"paper {pid}: {len(ev)} items, {bad} to fix")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
