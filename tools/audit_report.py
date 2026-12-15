"""Compile audit/paper_XX_audit.csv files into audit/AUDIT.md (summary + every issue).

    python tools/audit_report.py

Audit file columns: Sheet, Item, Field, Current, Verdict, Correct value, Quote, Location, Reason
Verdict: OK / Fix / Remove / Missing / Unsure
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "audit"


def main():
    files = sorted(A.glob("paper_*_audit.csv"))
    rows = []
    for f in files:
        d = pd.read_csv(f, dtype=str, keep_default_na=False)
        d.insert(0, "Paper", int(f.name[6:8]))
        rows.append(d)
    d = pd.concat(rows, ignore_index=True)
    d["Verdict"] = d["Verdict"].str.strip().str.capitalize()
    sec = d["Sheet"].str.split(" ").str[0]
    out = ["# Extraction audit", "",
           f"{len(files)} papers, {len(d)} items checked against the PDFs. Verdicts: "
           + ", ".join(f"{k} {v}" for k, v in d["Verdict"].value_counts().items()) + ".", "",
           "| Paper | Overview issues | Indicator issues | Limitation issues | OK |", "|---|---|---|---|---|"]
    for pid, g in d.groupby("Paper"):
        s = g["Sheet"].str.split(" ").str[0]
        bad = g["Verdict"] != "Ok"
        out.append(f"| {pid} | {(bad & (s == 'Overview')).sum()} | {(bad & (s == 'Indicators')).sum()} | "
                   f"{(bad & (s == 'Limitations')).sum()} | {(~bad).sum()} |")
    out += ["", "## Issues", ""]
    for pid, g in d[d["Verdict"] != "Ok"].groupby("Paper"):
        out.append(f"### Paper {pid}")
        out.append("| Item | Field | Verdict | Current | Correct value | Evidence | Reason |")
        out.append("|---|---|---|---|---|---|---|")
        for _, r in g.iterrows():
            ev = (f"“{r['Quote']}” ({r['Location']})" if r["Quote"] else r["Location"]).replace("|", "/")
            out.append("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ") for x in
                       [r["Item"], r["Field"], r["Verdict"], r["Current"][:120], r["Correct value"], ev, r["Reason"]]) + " |")
        out.append("")
    (A / "AUDIT.md").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote audit/AUDIT.md: {len(d)} items, {(d['Verdict'] != 'Ok').sum()} issues")


if __name__ == "__main__":
    main()
