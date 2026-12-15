"""Build triage/triage.html: a single offline HTML file for checking the extraction against the papers.

    python tools/triage_build.py

Inputs
  organised_extraction.xlsx            the workbook (embedded; the tool writes an updated copy)
  evidence/paper_XX.csv                Overview and Limitations evidence (Tag, Section, Field, Category,
                                       Value, Suggested, Status, Basis, Quote, Location, Reasoning)
  evidence/paper_XX_indicators.csv     one row per variable (see tools/evidence.py)
  papers/paper_XX.pdf                  used here only to find the page and position of each quote;
                                       the PDFs are NOT embedded. In the tool you pick your PDF folder.

Tags
  O<n>[a-z]          Overview column O<n> (a second quote for the same column uses a letter suffix)
  I-V<n>             n-th Indicators row of the paper (sheet order); I-V<n>+ = new variable
  L5-Lim<n>/FR<n>    Limitations row with L3 = Limitation / Future research and L4 = n; '+' = new row
  Status             Matches / Suggest change / Decision needed / Add / Remove
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
from pathlib import Path

import openpyxl
import pandas as pd
import pymupdf

sys.path.insert(0, str(Path(__file__).parent))
from table_anchors import find_row, overrides as table_overrides
from table_rows import Tables
from evidence import find_quote, page_hint, merge_line_rects  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
WB = ROOT / "organised_extraction.xlsx"
OUT = ROOT / "triage" / "triage.html"
TEMPLATE = ROOT / "tools" / "triage_template.html"
VENDOR = ROOT / "tools" / "vendor"
GROUPS = ["quantitative", "qualitative", "mixed methods"]
REVIEWED = "FF92D050"

OPTIONS = {   # allowed values (CODEBOOK.md)
    "O7": ["Yes", "No"],
    "O9": ["Quantitative", "Qualitative", "Mixed methods"],
    "O10": ["Cross-sectional", "Longitudinal", "Both"],
    "O15": ["TRUE", "FALSE"], "O16": ["TRUE", "FALSE"], "O17": ["TRUE", "FALSE"],
    "O18": ["TRUE", "FALSE"], "O19": ["TRUE", "FALSE"], "O20": ["TRUE", "FALSE"],
    "O21": ["Yes", "Partly", "No"],
    "I4": ["Human Resources Capacity", "Financial Capacity", "Infrastructure and Process Capacity",
           "Planning and Development Capacity", "Relationship and Network Capacity", "External", "Other"],
    "I7": ["Binary / dummy", "Likert / rating scale", "Ratio / percentage / share", "Count / amount",
           "Categorical / ordinal bands", "Composite index / factor", "Network ties", "Not stated"],
    "L3": ["Limitation", "Future research"],
}
MULTI = {  # multi-value columns, separated by "; " (ticked in this order)
    "I3": ["Outcome (DV)", "Predictor (IV)", "Control", "Descriptive only"],   # a variable can play several roles (CODEBOOK §3.1)
    "O11": ["Survey: single wave", "Survey: repeated waves (panel)", "Survey: clubs + members (multilevel)",
            "Case study", "Interviews", "Focus groups", "Mixed methods", "Social network analysis"],
    "O12": ["Online survey", "Paper survey", "Telephone survey", "Survey (mode unspecified)", "Interviews",
            "Focus groups", "Observation", "Documents / secondary data"],
    "O22": ["Linear regression (OLS)", "Multilevel / mixed-effects", "Logistic regression", "Probit regression",
            "Ordered logit", "Fractional logit", "Quantile regression", "Social network analysis (QAP)",
            "Factor analysis (EFA/CFA)", "ANOVA", "None", "N/A"],
    "O23": ["Correlation / bivariate tests", "t-test", "Non-parametric tests", "Descriptive statistics",
            "Thematic analysis (qualitative strand)", "Thematic analysis"],
}


def s(v) -> str:
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def read_workbook():
    """Rows with their values and, per cell, whether it is coloured (= reviewed by you).
    A section is 'all' reviewed when every relevant cell of the paper is coloured
    (Overview: every field; Indicators: I3-I7 of every row; Limitations: L5 of every row), else 'part'."""
    wb = openpyxl.load_workbook(WB)
    sheets, reviewed, papers = {}, {}, {}
    for ws in wb:
        head = [s(c.value) for c in ws[1]]
        codes = [h.split(" ")[0] for h in head]
        if ws.title.startswith("Overview"):
            rel = [i for i, c in enumerate(codes) if i >= 1]
        elif ws.title.startswith("Indicators"):
            rel = [codes.index(c) for c in ("I3", "I4", "I5", "I6", "I7")]
        else:
            rel = [codes.index("L5")]
        rows, cells = [], {}
        for r in range(2, ws.max_row + 1):
            vals = [s(ws.cell(r, c).value) for c in range(1, ws.max_column + 1)]
            if not vals[0]:
                continue
            pid = int(float(vals[0]))
            fill = [bool(ws.cell(r, c).fill is not None and ws.cell(r, c).fill.fill_type) for c in range(1, ws.max_column + 1)]
            fill[0] = False
            if ws.title.startswith("Overview"):
                n_done, n_tot = sum(fill[i] for i in rel), len(rel)
                rev = n_done == n_tot
            else:   # a row counts as reviewed when all its fields are coloured, or its reference cell (your row colouring)
                rev = fill[1] or all(fill[i] for i in rel)
                n_done, n_tot = int(rev), 1
            rows.append({"pid": pid, "vals": vals, "fill": fill, "rev": bool(rev), "coloured": any(fill)})
            done, tot = cells.get(pid, (0, 0))
            cells[pid] = (done + n_done, tot + n_tot)
        for pid, (done, tot) in cells.items():
            if done or any(r["coloured"] for r in rows if r["pid"] == pid):
                reviewed[f"{ws.title}|{pid}"] = "all" if done == tot else "part"
        sheets[ws.title] = {"head": head, "codes": codes, "rows": rows}
        if ws.title.startswith("Overview"):
            g = ws.title[10:-1]
            for row in rows:
                papers[row["pid"]] = {"id": row["pid"], "ref": row["vals"][1], "doi": row["vals"][2],
                                      "group": g}
    return sheets, reviewed, papers


def titles():
    raw = ROOT / "archive" / "data" / "raw" / "extraction.xlsx"
    try:
        df = pd.read_excel(raw, "Sheet1")
        return {int(r["ID"]): s(r["Paper Title"]) for _, r in df.iterrows() if s(r["ID"])}
    except Exception:
        return {}


def locate(doc, quote, location):
    if not doc or not quote:
        return None, []
    hint = page_hint(location, doc)
    found = find_quote(doc, quote, hint)
    if not found:
        # try the longest sentence-like fragment of a quote joined with "..."
        parts = sorted((p.strip() for p in re.split(r"\.\.\.|…", quote) if len(p.split()) >= 4),
                       key=len, reverse=True)
        for p in parts:
            found = find_quote(doc, p, hint)
            if found:
                break
    if not found:
        return (hint if hint is not None and 0 <= hint < len(doc) else None), []
    pno, rects = found
    pr = doc[pno].rect
    boxes = [[round((r.x0 - pr.x0) / pr.width, 4), round((r.y0 - pr.y0) / pr.height, 4),
              round((r.x1 - pr.x0) / pr.width, 4), round((r.y1 - pr.y0) / pr.height, 4)]
             for r in merge_line_rects(rects)]
    return pno, boxes


def evidence_items(pid, sheets, group, doc, problems):
    items = []
    ev = ROOT / "evidence" / f"paper_{pid:02d}.csv"
    if ev.exists():
        df = pd.read_csv(ev, dtype=str).fillna("")
        for i, r in df.iterrows():
            tag = r["Tag"].strip()
            m_o = re.match(r"^O(\d+)[a-z]?$", tag)
            m_l = re.match(r"^L5-(Lim|FR)(\d+)(\+?)$", tag)
            if m_o:
                sheet, col, key = f"Overview ({group})", f"O{m_o.group(1)}", None
            elif m_l:
                sheet = f"Limitations ({group})"
                col = "L5"
                key = {"type": "Limitation" if m_l.group(1) == "Lim" else "Future research",
                       "no": m_l.group(2), "new": bool(m_l.group(3))}
            else:
                continue  # I-S rows (measure-type notes) are shown with the indicators
            page, boxes = locate(doc, r["Quote"], r["Location"])
            if r["Quote"] and doc and not boxes:
                problems.append(f"paper {pid} {tag}: quote not found in PDF")
            items.append({"id": f"{pid}-{tag}", "pid": pid, "tag": tag, "sheet": sheet, "col": col,
                          "key": key, "field": r["Field"], "category": r["Category"],
                          "suggested": r["Suggested"], "status": r["Status"] or "Matches",
                          "basis": r["Basis"], "quote": r["Quote"], "location": r["Location"],
                          "reasoning": r["Reasoning"], "page": page, "boxes": boxes})
    ind = ROOT / "evidence" / f"paper_{pid:02d}_indicators.csv"
    if ind.exists():
        df = pd.read_csv(ind, dtype=str).fillna("")
        tables, ov = (Tables(doc), table_overrides(pid)) if doc else (None, {})
        for i, r in df.iterrows():
            m = re.match(r"^I-V(\d+)(\+?)$", r["Tag"].strip())
            if not m:
                continue
            page, boxes = locate(doc, r["Quote"], r["Location"])
            if r["Quote"] and doc and not boxes:
                problems.append(f"paper {pid} {r['Tag']}: quote not found in PDF")
            sug = {"I5": r.get("Suggested indicator", "") or (r["Indicator"] if m.group(2) else ""),
                   "I3": r["Suggested role"], "I4": r["Suggested dimension"],
                   "I6": r["Suggested definition"], "I7": r["Suggested measure type"]}
            items.append({"id": f"{pid}-{r['Tag']}", "pid": pid, "tag": r["Tag"],
                          "sheet": f"Indicators ({group})", "col": "VAR",
                          "key": {"n": m.group(1), "new": bool(m.group(2))}, "field": r["Indicator"],
                          "category": "", "suggested": sug, "status": r["Status"] or "Matches",
                          "basis": r["Basis"], "quote": r["Quote"], "location": r["Location"],
                          "reasoning": r["Reasoning"], "page": page, "boxes": boxes,
                          "table": table_info(doc, tables, r, ov.get(r["Tag"].strip()), pid, problems)})
    return items


# ---------- second check: the independent audit (audit/paper_XX_audit.csv) ----------
FIELD_CODES = {"role": "I3", "dimension": "I4", "indicator": "I5", "name": "I5", "definition": "I6",
               "measure type": "I7", "measure": "I7"}


def audit_fields(field, value):
    """{code: value} from an audit row's Field and Correct value, or None when it can't be applied as is."""
    v = value.strip()
    if re.search(r"\bI[3-7]\s*=", v):                       # "I3 = …; I7 = …" or "I3 = … | I4 = …"
        parts = re.split(r"(?:^|[;|]\s*)(I[3-7])\s*=\s*", v)
        return {parts[i]: parts[i + 1].strip(" ;|") for i in range(1, len(parts) - 1, 2)}
    f = field.strip()
    codes = re.findall(r"I[3-7]", f) or ([FIELD_CODES[f.lower()]] if f.lower() in FIELD_CODES else [])
    if len(codes) == 1 and v and "?" not in v and not v.lower().startswith(("drop ", "split", "remove")):
        return {codes[0]: v}
    return None


def audit_notes(pid, sheets, group, doc):
    """Disagreements become notes on the row they concern; 'Missing' rows become new-row items."""
    f = ROOT / "audit" / f"paper_{pid:02d}_audit.csv"
    if not f.exists():
        return [], [], []
    df = pd.read_csv(f, dtype=str, keep_default_na=False)
    notes, new_items, ok = [], [], []
    for i, r in df.iterrows():
        verdict, item, field = r["Verdict"].strip().title(), r["Item"].strip(), r["Field"].strip()
        sec = r["Sheet"].split(" ")[0]
        sheet = f"{sec} ({group})"
        if sheet not in sheets:
            continue
        units = []
        if sec == "Overview":
            m = re.match(r"^(O\d+)", item)
            if m: units = ["ov|" + m.group(1)]
        elif sec == "Indicators":
            for a, b in re.findall(r"V(\d+)(?:\s*[–-]\s*V(\d+))?", item if not item.startswith(("V-new", "New")) else ""):
                units += [f"v|{n - 1}" for n in range(int(a), int(b or a) + 1)]
        elif sec == "Limitations":
            m = re.match(r"^(Lim|FR)(\d+)$", item)
            if m:
                typ = "Limitation" if m.group(1) == "Lim" else "Future research"
                sh = sheets[sheet]; iT, iN = sh["codes"].index("L3"), sh["codes"].index("L4")
                rows = [x for x in sh["rows"] if x["pid"] == pid]
                units = [f"l|{k}" for k, x in enumerate(rows) if x["vals"][iT] == typ and x["vals"][iN] == m.group(2)]
        if verdict == "Ok":
            ok += [f"{sheet}|{pid}|{u}" for u in units]
            continue
        page, boxes = locate(doc, r["Quote"], r["Location"])
        base = {"pid": pid, "sheet": sheet, "verdict": verdict, "field": field, "value": r["Correct value"],
                "current": r["Current"], "reason": r["Reason"], "quote": r["Quote"], "location": r["Location"],
                "page": page, "boxes": boxes}
        if verdict == "Missing":
            nid = f"{pid}-A{i + 1}"
            if sec == "Indicators":
                v = r["Correct value"]
                if "=" in v:
                    sug = audit_fields("all", v) or {}
                else:
                    parts = [x.strip() for x in v.split("|")]
                    order = ["I3", "I4", "I6", "I7"] if item.startswith("New:") else ["I5", "I3", "I4", "I6", "I7"]
                    sug = dict(zip(order, parts)) if len(parts) == len(order) else {"I6": v}
                if item.startswith("New:"):
                    sug["I5"] = item[4:].strip()
                sug = {c: sug.get(c, "") for c in ("I5", "I3", "I4", "I6", "I7")}
                new_items.append(dict(base, id=nid, tag=f"2nd check V+", sheet=sheet, col="VAR",
                                      key={"n": str(900 + i), "new": True}, field=sug["I5"], category="",
                                      suggested=sug, status="Add", basis="2nd check", reasoning=r["Reason"],
                                      table=None, audit=True))
            elif sec == "Limitations":
                typ = "Future research" if item.startswith("FR") or field.startswith("Future") else "Limitation"
                new_items.append(dict(base, id=nid, tag="2nd check " + ("FR+" if typ != "Limitation" else "Lim+"),
                                      sheet=sheet, col="L5", key={"type": typ, "no": "new", "new": True},
                                      field="L5", category="", suggested=r["Correct value"], status="Add",
                                      basis="2nd check", reasoning=r["Reason"], audit=True))
            continue
        if not units:
            continue
        val = r["Correct value"].strip()
        if sec == "Overview":
            code = units[0].split("|")[1]
            blank = val.lower() in ("(blank)", "blank", "(empty)")
            fields = {code: "" if blank else val} if (blank or (val and "?" not in val and not val.startswith("("))) else None
        elif sec == "Indicators":
            fields = None if verdict == "Remove" else audit_fields(field, val)
        else:
            fields = {"L5": val} if verdict == "Fix" and val else None
        for u in units:
            notes.append(dict(base, id=f"A{pid}-{i + 1}-{u}", unit=u, fields=fields))
    return notes, new_items, ok


def table_info(doc, tables, r, ov, pid, problems):
    """The table row the variable comes from: {page, boxes, label}, 'none' (not in a table) or None."""
    if not doc:
        return None
    res = find_row(doc, tables, r, ov)
    if res is None:
        if not r["Tag"].strip().endswith("+"):
            problems.append(f"paper {pid} {r['Tag']}: no table row found")
        return None
    if res.get("none"):
        return {"none": True, "note": res["note"]}
    return {"page": res["page"], "boxes": res["boxes"], "label": res["label"]}


def current(sheets, it):
    """Value(s) in the workbook for an item; None if the row doesn't exist."""
    sh = sheets[it["sheet"]]
    rows = [r for r in sh["rows"] if r["pid"] == it["pid"]]
    ci = lambda c: sh["codes"].index(c)
    if it["col"].startswith("O"):
        return rows[0]["vals"][ci(it["col"])] if rows else None
    if it["col"] == "L5":
        k = it["key"]
        if k["new"]:
            return None
        hit = [r for r in rows if r["vals"][ci("L3")] == k["type"] and r["vals"][ci("L4")] == k["no"]]
        return hit[0]["vals"][ci("L5")] if hit else None
    if it["col"] == "VAR":
        n = int(it["key"]["n"])
        if it["key"]["new"] or n > len(rows):
            return None
        return {c: rows[n - 1]["vals"][ci(c)] for c in ("I3", "I4", "I5", "I6", "I7")}


def reconcile(sheets, items, problems):
    """Suggestions already in the workbook become 'Matches'; new rows already present are dropped."""
    norm = lambda t: re.sub(r"\s+", " ", str(t)).strip().lower()
    out = []
    for it in items:
        cur = current(sheets, it)
        if it["col"] == "VAR":
            if cur is None and not it["key"]["new"]:
                problems.append(f"paper {it['pid']} {it['tag']}: no such indicator row"); continue
            if cur is not None:
                for c, v in list(it["suggested"].items()):
                    if v and norm(v) == norm(cur[c]):
                        it["suggested"][c] = ""
                if it["status"] in ("Suggest change", "Decision needed") and not any(it["suggested"].values()):
                    it["status"] = "Matches"
            else:
                sh = sheets[it["sheet"]]; i5 = sh["codes"].index("I5")
                if any(r["pid"] == it["pid"] and norm(r["vals"][i5]) == norm(it["suggested"].get("I5") or it["field"])
                       for r in sh["rows"]):
                    continue
        elif it["col"] == "L5" and it["key"]["new"]:
            sh = sheets[it["sheet"]]; i5 = sh["codes"].index("L5")
            if any(r["pid"] == it["pid"] and norm(r["vals"][i5]) == norm(it["suggested"]) for r in sh["rows"]):
                continue
        else:
            if cur is None:
                problems.append(f"paper {it['pid']} {it['tag']}: no such row in {it['sheet']}"); continue
            if it["status"] in ("Suggest change", "Decision needed") and it["suggested"] and norm(it["suggested"]) == norm(cur):
                it["status"], it["suggested"] = "Matches", ""
            if it["status"] == "Matches":
                it["suggested"] = ""
        out.append(it)
    return out


def main():
    sheets, reviewed, papers = read_workbook()
    ttl = titles()
    problems, items, pdfs = [], [], {}
    for pid, p in sorted(papers.items()):
        p["title"] = ttl.get(pid, "")
        pdf = ROOT / "papers" / f"paper_{pid:02d}.pdf"
        doc = pymupdf.open(pdf) if pdf.exists() else None
        if doc:
            data = pdf.read_bytes()
            pdfs[pid] = {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data), "pages": len(doc),
                         "labels": [pg.get_label() or str(i + 1) for i, pg in enumerate(doc)]}
        items += evidence_items(pid, sheets, p["group"], doc, problems)
    items = reconcile(sheets, items, problems)
    audit, audit_ok = [], []
    for pid, p in sorted(papers.items()):
        pdf = ROOT / "papers" / f"paper_{pid:02d}.pdf"
        notes, new_items, ok = audit_notes(pid, sheets, p["group"], pymupdf.open(pdf) if pdf.exists() else None)
        audit += notes; audit_ok += ok
        items += reconcile(sheets, new_items, problems)
    has_evidence = sorted({i["pid"] for i in items})
    data = {"sheets": sheets, "reviewed": reviewed, "papers": papers, "items": items, "pdfs": pdfs,
            "wbHash": hashlib.sha256(open(WB, "rb").read()).hexdigest()[:16], "options": OPTIONS, "multi": MULTI, "withEvidence": has_evidence, "reviewedFill": REVIEWED, "audit": audit, "auditOk": sorted(set(audit_ok)),
            "built": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")}
    wb64 = base64.b64encode(WB.read_bytes()).decode()

    def js(path):   # make library text safe inside <script>
        return path.read_text(encoding="utf-8").replace("</script", "<\\/script")

    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("/*__DATA__*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    html = html.replace("__WORKBOOK_B64__", wb64)
    html = html.replace("/*__EXCELJS__*/", js(VENDOR / "exceljs.min.js"))
    html = html.replace("/*__PDFJS__*/", js(VENDOR / "pdf.min.mjs"))
    html = html.replace("__PDFJS_WORKER_B64__",
                        base64.b64encode((VENDOR / "pdf.worker.min.mjs").read_bytes()).decode())
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1e6:.1f} MB): {len(items)} items, "
          f"papers with evidence: {has_evidence}; 2nd check: {len(audit)} notes, "
          f"{sum(1 for i in items if i.get('audit'))} new rows, {len(set(audit_ok))} rows agreed")
    for p in problems:
        print("  !", p)


if __name__ == "__main__":
    main()
