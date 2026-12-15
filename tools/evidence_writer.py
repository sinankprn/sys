"""Small helper for writing evidence/paper_XX.csv and paper_XX_indicators.csv from Python lists.

    from evidence_writer import Paper
    p = Paper(7)
    p.o("O6", "Denmark", quote="...", loc="p.3")                      # matches
    p.o("O14", quote=..., loc=..., sug="20", status="Decision needed", why="...")
    p.v(1, quote=..., loc=..., measure="Likert / rating scale", why="...")   # I-V1 suggestions
    p.v_new(dict(I5=..., I3=..., I4=..., I6=..., I7=...), quote=..., loc=..., why=...)
    p.lim("Lim", 1, quote=..., loc=...)                                 # existing point matches
    p.lim("FR", 3, quote=..., loc=..., sug="new wording", status="Suggest change", why=...)
    p.lim_new("Lim", "text", quote=..., loc=..., why=...)
    p.save()
Current values are read from organised_extraction.xlsx for the Value columns.
"""
from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {}


class Paper:
    def __init__(self, pid: int):
        self.pid = pid
        x = pd.ExcelFile(ROOT / "organised_extraction.xlsx")
        self.ov = self.ind = self.lim_rows = None
        for s in x.sheet_names:
            d = x.parse(s, keep_default_na=False)
            d = d[d.iloc[:, 0] == pid]
            if not len(d):
                continue
            if s.startswith("Overview"):
                self.ov = d.iloc[0]
            elif s.startswith("Indicators"):
                self.ind = d.reset_index(drop=True)
            elif s.startswith("Limitations"):
                self.lim_rows = d.reset_index(drop=True)
        self.rows, self.irows, self.nnew = [], [], 0

    def _ocol(self, code):
        return next(c for c in self.ov.index if str(c).split(" ")[0] == code)

    def o(self, tag, *_, quote="", loc="", sug="", status=None, basis="Stated", why="", cat="Design & methods"):
        code = tag.rstrip("abcdefgh")
        col = self._ocol(code)
        status = status or ("Suggest change" if sug else "Matches")
        self.rows.append(dict(Tag=tag, Section="Overview", Field=col.split(" ", 1)[1], Category=cat,
                              Value=str(self.ov[col]), Suggested=sug, Status=status, Basis=basis,
                              Quote=quote, Location=loc, Reasoning=why))

    def v(self, n, *_, quote="", loc="", role="", dim="", name="", definition="", measure="", status=None,
          basis="Stated", why=""):
        r = self.ind.iloc[n - 1]
        g = lambda code: str(r[next(c for c in r.index if str(c).startswith(code))])
        status = status or ("Suggest change" if any([role, dim, name, definition, measure]) else "Matches")
        self.irows.append({"Tag": f"I-V{n}", "Indicator": g("I5"), "Suggested indicator": name,
                           "Role": g("I3"), "Suggested role": role, "Dimension": g("I4"), "Suggested dimension": dim,
                           "Definition": g("I6"), "Suggested definition": definition, "Measure type": g("I7"),
                           "Suggested measure type": measure, "Status": status, "Basis": basis,
                           "Quote": quote, "Location": loc, "Reasoning": why})

    def v_new(self, vals: dict, *_, quote="", loc="", basis="Stated", why=""):
        self.nnew += 1
        self.irows.append({"Tag": f"I-V{len(self.ind) + self.nnew}+", "Indicator": vals.get("I5", ""),
                           "Suggested indicator": vals.get("I5", ""), "Role": "", "Suggested role": vals.get("I3", ""),
                           "Dimension": "", "Suggested dimension": vals.get("I4", ""), "Definition": "",
                           "Suggested definition": vals.get("I6", ""), "Measure type": "",
                           "Suggested measure type": vals.get("I7", ""), "Status": "Add", "Basis": basis,
                           "Quote": quote, "Location": loc, "Reasoning": why})

    def lim(self, kind, n, *_, quote="", loc="", sug="", status=None, basis="Stated", why=""):
        t = "Limitation" if kind == "Lim" else "Future research"
        d = self.lim_rows
        m = d[(d.iloc[:, 2] == t) & (d.iloc[:, 3].astype(str) == str(n))] if d is not None else []
        self.lim_called = True
        if not len(m):     # the row was deleted from the workbook: nothing left to check
            print(f"  paper {self.pid}: {t} {n} is no longer in the workbook, skipped")
            return
        r = m.iloc[0]
        status = status or ("Suggest change" if sug else "Matches")
        self.rows.append(dict(Tag=f"L5-{kind}{n}", Section="Limitations", Field=f"{t} {n}",
                              Category="Limitations & future research", Value=str(r.iloc[4]), Suggested=sug,
                              Status=status, Basis=basis, Quote=quote, Location=loc, Reasoning=why))

    def lim_new(self, kind, text, *_, quote="", loc="", basis="Stated", why=""):
        t = "Limitation" if kind == "Lim" else "Future research"
        d = self.lim_rows
        n = (d.iloc[:, 2] == t).sum() + 1 + sum(1 for r in self.rows if r["Tag"].startswith(f"L5-{kind}") and r["Tag"].endswith("+"))
        self.rows.append(dict(Tag=f"L5-{kind}{n}+", Section="Limitations", Field=f"{t} (new)",
                              Category="Limitations & future research", Value="", Suggested=text, Status="Add",
                              Basis=basis, Quote=quote, Location=loc, Reasoning=why))

    def save(self):
        ev = ROOT / "evidence"
        cols = ["Tag", "Section", "Field", "Category", "Value", "Suggested", "Status", "Basis", "Quote", "Location", "Reasoning"]
        if self.rows or getattr(self, "lim_called", False):
            out = ev / f"paper_{self.pid:02d}.csv"
            rows = self.rows
            # Limitations-only build (no Overview rows written): keep the file's other rows as they are.
            if out.exists() and not any(r["Section"] == "Overview" for r in rows):
                with open(out, newline="", encoding="utf-8") as f:
                    keep = [r for r in csv.DictReader(f) if not r["Tag"].startswith("L5-")]
                rows = keep + rows
            with open(out, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
        if self.irows:
            with open(ev / f"paper_{self.pid:02d}_indicators.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, list(self.irows[0].keys())); w.writeheader(); w.writerows(self.irows)
        print(f"paper {self.pid}: {len(self.rows)} overview/limitation items, {len(self.irows)} indicator items")
