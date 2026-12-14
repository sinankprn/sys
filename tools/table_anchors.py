"""Table-row evidence for each indicator.

Optional file evidence/paper_XX_tables.csv (columns: Tag, Table quote, Location, Note) overrides
the automatic search:
  Table quote = a short exact piece of text in the variable's table row (e.g. its label as printed)
  Table quote = none  -> the variable is not in a table row (the card says so, with the Note)
Otherwise the row is found from the indicator's quote (if it sits in a table) or its name.

Check a paper:  python tools/table_anchors.py 17
"""
import sys
import warnings
from pathlib import Path

import pandas as pd
import pymupdf

sys.path.insert(0, str(Path(__file__).parent))
from evidence import find_quote, page_hint   # noqa: E402
from table_rows import Tables, table_row      # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def overrides(pid):
    f = ROOT / "evidence" / f"paper_{pid:02d}_tables.csv"
    if not f.exists():
        return {}
    d = pd.read_csv(f, dtype=str).fillna("")
    return {r["Tag"].strip(): r for _, r in d.iterrows()}


def find_row(doc, tables, r, ov):
    """r = indicator evidence row; ov = override row or None. Returns dict, 'none' or None."""
    if ov is not None:
        q = ov["Table quote"].strip()
        if q.lower() == "none":
            return {"none": True, "note": ov.get("Note", "")}
        res = table_row(doc, tables, [q], page_hint(ov.get("Location", ""), doc))
        if res:
            return res
    hint = page_hint(r["Location"], doc)
    qh = find_quote(doc, r["Quote"], hint) if r["Quote"] else None
    names = [n for n in (r["Indicator"], r.get("Suggested indicator", "")) if n]
    return table_row(doc, tables, [], hint, qh, names)


def main(pid):
    warnings.filterwarnings("ignore")
    doc = pymupdf.open(ROOT / "papers" / f"paper_{pid:02d}.pdf")
    tables, ov = Tables(doc), overrides(pid)
    d = pd.read_csv(ROOT / "evidence" / f"paper_{pid:02d}_indicators.csv", dtype=str).fillna("")
    n = ok = 0
    for _, r in d.iterrows():
        tag = r["Tag"].strip()
        res = find_row(doc, tables, r, ov.get(tag))
        n += 1
        if isinstance(res, dict) and res.get("none"):
            print(f"{tag:8} {r['Indicator'][:34]:34} | not in a table ({res['note']})"); ok += 1
        elif res:
            ok += 1
            src = "override" if tag in ov else res["anchor"]
            print(f"{tag:8} {r['Indicator'][:34]:34} | {res['label']} p.{doc[res['page']].get_label() or res['page'] + 1} [{src}] | {res["text"][:400]}")
        else:
            print(f"{tag:8} {r['Indicator'][:34]:34} | ** NO ROW **")
    print(f"paper {pid}: {ok}/{n} with a table row or 'none'")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
