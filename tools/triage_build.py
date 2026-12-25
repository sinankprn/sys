"""Build triage/triage.html: a single offline HTML file for checking the extraction against the papers.

    python tools/triage_build.py            (add --list to print every open question)

Inputs
  organised_extraction.xlsx            the workbook (embedded; the tool writes an updated copy)
  evidence/paper_XX.csv                check 1, Overview and Limitations (Tag, Suggested, Status, Quote, ...)
  evidence/paper_XX_indicators.csv     check 1, one row per variable
  evidence/paper_XX_tables.csv         optional: which table row a variable is in (see tools/table_anchors.py)
  audit/paper_XX_audit.csv             check 2, the independent audit (Sheet, Item, Field, Verdict, ...)
  CODEBOOK.md                          the rule shown beside each field
  tools/triage/                        page.html, style.css, locate.js, app.js

The PDFs are not needed to build: the tool finds each quote and table row in your own copies,
in the browser (tools/triage/locate.js).

Both checks are merged into one list of units per paper. A unit is one thing to look at:
  ov|O13     an Overview field           v|<i>   an Indicators row        l|<i>   a Limitations row
  nv|<id>    a variable to add           nl|<id> a limitation to add      (<i> = 0-based row within the paper)
and holds, per column, the values proposed instead of the sheet's, with the checks that proposed them.

Tags in the evidence files
  O<n>[a-z]          Overview column O<n> (a second quote for the same column uses a letter suffix)
  I-V<n>             n-th Indicators row of the paper (sheet order); I-V<n>+ = new variable
  L5-Lim<n>/FR<n>    Limitations row with L3 = Limitation / Future research and L4 = n; '+' = new row
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
WB = ROOT / "organised_extraction.xlsx"
OUT = ROOT / "triage" / "triage.html"
SRC = ROOT / "tools" / "triage"
VENDOR = ROOT / "tools" / "vendor"
REVIEWED = "FF92D050"
VAR = ["I5", "I3", "I4", "I6", "I7"]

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
RENAMED = {  # wording from before the current codebook lists
    ("I4", "Not capacity"): "Other", ("I4", "Outputs and outcomes"): "Other", ("O11", "Case study (single)"): "Case study"}
FIELD_CODES = {"role": "I3", "dimension": "I4", "indicator": "I5", "name": "I5", "definition": "I6",
               "measure type": "I7", "measure": "I7"}
norm = lambda t: re.sub(r"\s+", " ", str(t)).strip().lower()
squash = lambda t: re.sub(r"[^a-z0-9]", "", str(t).lower())


def s(v) -> str:
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False) if path.exists() else pd.DataFrame()


def read_workbook():
    """Rows with their values and, per cell, whether it is coloured (= checked by you)."""
    sheets, papers = {}, {}
    for ws in openpyxl.load_workbook(WB):
        head = [s(c.value) for c in ws[1]]
        rows = []
        for r in range(2, ws.max_row + 1):
            vals = [s(ws.cell(r, c).value) for c in range(1, ws.max_column + 1)]
            if not vals[0]:
                continue
            fill = [int(bool(ws.cell(r, c).fill is not None and ws.cell(r, c).fill.fill_type))
                    for c in range(1, ws.max_column + 1)]
            if not ws.title.startswith("Overview") and fill[1]:     # a coloured reference cell = the whole row
                fill = [1] * len(fill)
            rows.append({"pid": int(float(vals[0])), "vals": vals, "fill": fill})
        sheets[ws.title] = {"head": head, "codes": [h.split(" ")[0] for h in head], "rows": rows}
        if ws.title.startswith("Overview"):
            for row in rows:
                papers[row["pid"]] = {"ref": row["vals"][1], "doi": row["vals"][2], "group": ws.title[10:-1]}
    return sheets, papers


def titles():
    try:
        df = pd.read_excel(ROOT / "archive" / "data" / "raw" / "extraction.xlsx", "Sheet1")
        return {int(r["ID"]): s(r["Paper Title"]) for _, r in df.iterrows() if s(r["ID"])}
    except Exception:
        return {}


def rules():
    """Column code -> its rule in CODEBOOK.md (tables '| code | name | allowed | rule |')."""
    out, section = {}, ""
    plain = lambda x: re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x.replace("**", "").replace("*", "").replace("`", ""))
    for line in (ROOT / "CODEBOOK.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            section = line
        elif section.startswith("### 3.1") and line.startswith("| **"):          # role definitions
            c = [plain(x.strip()) for x in line.strip().strip("|").split("|")]
            out["I3"] = (out.get("I3", "") + "\n" + f"{c[0]}: {c[1]}").strip()
        elif section.startswith("### 1.2") and line.startswith("| **"):          # types of external factors
            c = [plain(x.strip()) for x in line.strip().strip("|").split("|")]
            out["O20"] = (out.get("O20", "TRUE when external factors are assessed:") + "\n" + f"{c[0]}: {c[1]}").strip()
        cells = [plain(c.strip()) for c in line.strip().strip("|").split("|")]
        m = re.match(r"^([OIL])(\d+)(?:[–-][OIL]?(\d+))?$", cells[0])
        if not m or len(cells) < 4 or cells[-1].startswith("See §"):
            continue
        for n in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1):
            if section.startswith("### 1.1"):
                out[f"{m.group(1)}{n}"] = cells[2] + (". " + cells[-1] if len(cells) > 4 and cells[-1] else "")
            else:
                out.setdefault(f"{m.group(1)}{n}", cells[-1])
    return out


# ---------- one unit = one thing to look at ----------
class Unit(dict):
    def __init__(self, key, sec, sheet, row, codes, **kw):
        super().__init__(key=key, sec=sec, sheet=sheet, row=row, codes=codes, props={}, sheetBy={}, ask=[],
                         remove=[], why=[], ev=[], seen=[], **kw)

    def propose(self, code, value, by, cur, tentative=False):
        """Another value for a column; the sheet's own value is not a proposal."""
        value = RENAMED.get((code, value), value)
        if code in OPTIONS and value.upper() in OPTIONS[code]:           # True -> TRUE
            value = value.upper()
        m = re.match(r"^(.*?)\s+\(([^)]*)\)$", value)                    # "Probit regression (if …)": the remark is not part of the value
        if m and code in {**OPTIONS, **MULTI} and value not in {**OPTIONS, **MULTI}[code] and ";" not in m.group(2) \
                and value.split("; ")[-1] not in {**OPTIONS, **MULTI}[code]:
            value, tentative = m.group(1), tentative or m.group(2).startswith("if ")
            self.why(by, m.group(2)[:1].upper() + m.group(2)[1:])
        if norm(value) == norm(cur):
            return False
        for p in self["props"].setdefault(code, []):
            if norm(p["v"]) == norm(value):
                p["by"] = sorted(set(p["by"]) | {by})
                p["maybe"] = p["maybe"] and tentative
                return True
        self["props"][code].append({"v": value, "by": [by], "maybe": tentative})
        return True

    def ask(self, code):
        if code not in self["ask"]:
            self["ask"].append(code)

    def why(self, by, text, code=""):
        if text.strip() and not any(norm(w["t"]) == norm(text) for w in self["why"]):
            self["why"].append({"by": by, "t": text.strip(), "c": code})

    def quote(self, by, q, loc, code=""):
        q, loc = q.strip(), loc.strip()
        if not q and not loc:
            return
        for e in self["ev"]:
            if squash(e["q"]) == squash(q) and (q or e["loc"] == loc):
                e["by"] = sorted(set(e["by"]) | {by})
                return
        self["ev"].append({"by": [by], "q": q, "loc": loc, "c": code})


def sheet_units(pid, sheets, group):
    units = {}
    for sec in ("Overview", "Indicators", "Limitations"):
        name = f"{sec} ({group})"
        if name not in sheets:
            continue
        sh = sheets[name]
        rows = [r for r in sh["rows"] if r["pid"] == pid]
        for i, r in enumerate(rows):
            if sec == "Overview":
                for code in sh["codes"][1:]:
                    units[f"ov|{code}"] = Unit(f"ov|{code}", sec, name, 0, [code])
            elif sec == "Indicators":
                units[f"v|{i}"] = Unit(f"v|{i}", sec, name, i, VAR)
            else:
                units[f"l|{i}"] = Unit(f"l|{i}", sec, name, i, ["L5"], type=r["vals"][sh["codes"].index("L3")],
                                       no=r["vals"][sh["codes"].index("L4")])
    return units


def value(sheets, u, pid, code):
    sh = sheets[u["sheet"]]
    return [r for r in sh["rows"] if r["pid"] == pid][u["row"]]["vals"][sh["codes"].index(code)]


def lim_unit(units, typ, no):
    return next((u for u in units.values() if u["sec"] == "Limitations" and u.get("type") == typ and u.get("no") == str(no)), None)


# ---------- check 1: the evidence files ----------
def check1(pid, sheets, group, units, adds, problems):
    for _, r in read(ROOT / "evidence" / f"paper_{pid:02d}.csv").iterrows():
        tag, status, sug = r["Tag"].strip(), r["Status"].strip() or "Matches", r["Suggested"].strip()
        m_o, m_l = re.match(r"^(O\d+)[a-z]?$", tag), re.match(r"^L5-(Lim|FR)(\d+)(\+?)$", tag)
        if m_o:
            u, code = units.get(f"ov|{m_o.group(1)}"), m_o.group(1)
        elif m_l:
            typ, code = "Limitation" if m_l.group(1) == "Lim" else "Future research", "L5"
            if m_l.group(3):
                adds.append({"by": [1], "sec": "Limitations", "id": f"{pid}-{tag}", "vals": {"L3": typ, "L5": sug},
                             "why": r["Reasoning"], "q": r["Quote"], "loc": r["Location"]})
                continue
            u = lim_unit(units, typ, m_l.group(2))
        else:
            continue
        if not u:
            problems.append(f"paper {pid} {tag}: no such row in the workbook")
            continue
        cur = value(sheets, u, pid, code)
        u.quote(1, r["Quote"], r["Location"], code)
        if status == "Remove":
            u["remove"].append(1)
        elif status != "Matches":
            if sug and sug != "?":
                u.propose(code, sug, 1, cur)
            elif not u["props"].get(code):
                u.ask(code)
        u["seen"].append(1)
        u.why(1, r["Reasoning"], code)
    ov = {r["Tag"].strip(): r for _, r in read(ROOT / "evidence" / f"paper_{pid:02d}_tables.csv").iterrows()}
    for _, r in read(ROOT / "evidence" / f"paper_{pid:02d}_indicators.csv").iterrows():
        m = re.match(r"^I-V(\d+)(\+?)$", r["Tag"].strip())
        if not m:
            continue
        sug = {"I5": r.get("Suggested indicator", ""), "I3": r["Suggested role"], "I4": r["Suggested dimension"],
               "I6": r["Suggested definition"], "I7": r["Suggested measure type"]}
        sug["I3"] = sug["I3"].replace("Measured only", "Descriptive only")       # the role's earlier name
        o = ov.get(r["Tag"].strip())
        table = {"q": o["Table quote"].strip(), "loc": o.get("Location", ""), "note": o.get("Note", "")} if o is not None else None
        if m.group(2):
            sug["I5"] = sug["I5"] or r["Indicator"]
            adds.append({"by": [1], "sec": "Indicators", "id": f"{pid}-{r['Tag'].strip()}", "vals": sug, "table": table,
                         "why": r["Reasoning"], "q": r["Quote"], "loc": r["Location"]})
            continue
        u = units.get(f"v|{int(m.group(1)) - 1}")
        if not u:
            problems.append(f"paper {pid} {r['Tag']}: no such row in the workbook")
            continue
        u["seen"].append(1)
        u["table"] = table
        u.quote(1, r["Quote"], r["Location"])
        u.why(1, r["Reasoning"])
        if r["Status"] == "Remove":
            u["remove"].append(1)
        any_sug = False
        for code, v in sug.items():
            if v == "?":
                u.ask(code); any_sug = True
            elif v:
                any_sug = u.propose(code, v, 1, value(sheets, u, pid, code)) or any_sug or r["Status"] != "Decision needed"
        if r["Status"] == "Decision needed" and not any(sug.values()):
            u.ask("I3")


# ---------- check 2: the independent audit ----------
def audit_fields(field, val):
    """(codes concerned, {code: value} or None when the correct value is only described, tentative)"""
    v = val.strip()
    if re.search(r"\bI[3-7]\s*[=:]", v):                    # "I3 = …; I7 = …", "I6: … | I7: …"
        parts = re.split(r"(?:^|[;|]\s*)(I[3-7])\s*[=:]\s*", v)
        got = {parts[i]: parts[i + 1].strip(" ;|") for i in range(1, len(parts) - 1, 2)}
        return list(got), got, False
    codes = re.findall(r"I[3-7]", field) if field != "I3-I7" else []
    codes = codes or ([FIELD_CODES[field.lower()]] if field.lower() in FIELD_CODES else [])
    if len(codes) == 1 and v and not v.lower().startswith(("drop ", "split", "remove")):
        return codes, {codes[0]: v.rstrip("?").strip()}, v.endswith("?")
    return codes, None, False


def check2(pid, sheets, group, units, adds, problems):
    for i, r in read(ROOT / "audit" / f"paper_{pid:02d}_audit.csv").iterrows():
        verdict, item, field, val = r["Verdict"].strip().title(), r["Item"].strip(), r["Field"].strip(), r["Correct value"].strip()
        sec, new = r["Sheet"].split(" ")[0], bool(re.match(r"^(V-new|FR-new|Lim-new|New\b)", r["Item"].strip()))
        if new:
            if not val:
                continue
            a = {"by": [2], "sec": sec, "id": f"{pid}-A{i + 1}", "why": r["Reason"], "q": r["Quote"], "loc": r["Location"],
                 "maybe": verdict == "Unsure"}
            if sec == "Indicators":
                if re.search(r"\bI[3-7]\s*=", val):
                    vals = audit_fields("all", val)[1]
                else:
                    parts = [x.strip() for x in val.split("|")]
                    order = ["I3", "I4", "I6", "I7"] if item.startswith("New:") else VAR
                    vals = dict(zip(order, parts)) if len(parts) == len(order) else {"I6": val}
                if item.startswith("New:"):
                    vals["I5"] = item[4:].strip()
                a["vals"] = {c: vals.get(c, "") for c in VAR}
            else:
                m = re.match(r"^(Limitation|Future research):\s*", val)
                typ = m.group(1) if m else "Future research" if item.startswith("FR") or field.startswith("Future") else "Limitation"
                text = val[m.end():] if m else val
                a["vals"] = {"L3": typ, "L5": text[:1].upper() + text[1:]}
            adds.append(a)
            continue
        us = []
        if sec == "Overview" and re.match(r"^O\d+", item):
            us = [units.get("ov|" + re.match(r"^O\d+", item).group(0))]
        elif sec == "Indicators":
            for a, b in re.findall(r"V(\d+)(?:\s*[–-]\s*V(\d+))?", item):
                us += [units.get(f"v|{n - 1}") for n in range(int(a), int(b or a) + 1)]
        elif sec == "Limitations":
            m = re.match(r"^(Lim|FR)(\d+)$", item)
            us = [lim_unit(units, "Limitation" if m.group(1) == "Lim" else "Future research", m.group(2))] if m else []
        if not us or None in us:
            problems.append(f"paper {pid} check 2, {item}: no such row in the workbook")
        for u in filter(None, us):
            code = u["codes"][0] if len(u["codes"]) == 1 else ""
            u["seen"].append(2)
            u.quote(2, r["Quote"], r["Location"], code)
            if verdict == "Ok":
                continue
            u.why(2, r["Reason"], code)
            if verdict == "Remove" or val.lower().startswith("remove ("):
                u["remove"].append(2)
                if val:
                    u.why(2, val)
                continue
            if code:
                cur = value(sheets, u, pid, code)
                blank = val.lower() in ("(blank)", "blank", "(empty)")
                m = re.match(r"^(TRUE|FALSE)\b", val)
                if m and code in OPTIONS:
                    if m.group(0) != val:
                        u.why(2, "Check 2's answer: " + val)
                    if not u.propose(code, m.group(1), 2, cur, tentative=val != m.group(1)):
                        u.ask(code)
                elif "(+" in val:                                  # "A; B (+ C?)" = perhaps add C
                    u.propose(code, re.sub(r"\s*\(\+\s*(.*?)\??\)", r"; \1", val), 2, cur, tentative=True)
                elif blank or val:
                    u.propose(code, "" if blank else val, 2, cur, tentative=verdict == "Unsure")
                else:
                    u.ask(code)
                continue
            codes, got, maybe = audit_fields(field, val)
            if got:
                for c, v in got.items():
                    if v.lower() in ("(blank)", "blank"):
                        v = ""
                    u.propose(c, v, 2, value(sheets, u, pid, c), tentative=maybe or verdict == "Unsure")
            elif val.startswith("Drop the scale codes"):            # "Number of members (1 = few, 5 = many)" -> "Number of members"
                cur = value(sheets, u, pid, "I6")
                if not u.propose("I6", re.sub(r"\s*\([^()]*=[^()]*\)$", "", cur), 2, cur):
                    u.ask("I6")
            elif "split pending" in r["Reason"]:                   # check 1 already proposes the split
                u["why"] = [w for w in u["why"] if "split pending" not in w["t"]]
            else:                                                  # described, not given: you decide
                for c in codes or ["row"]:
                    u.ask(c)
                u.why(2, val)


def merge_adds(pid, sheets, group, adds):
    """New rows both checks found become one; rows already in the workbook are dropped."""
    out = []
    for a in adds:
        name = f"{a['sec']} ({group})"
        code = "I5" if a["sec"] == "Indicators" else "L5"
        have = [r["vals"][sheets[name]["codes"].index(code)] for r in sheets[name]["rows"] if r["pid"] == pid]
        k = squash(a["vals"][code])
        if any(squash(h) == k for h in have):
            continue
        twin = next((b for b in out if b["sec"] == a["sec"] and (squash(b["vals"][code]) == k or SAME.get(a["id"]) == b["id"])), None)
        if twin:
            twin["by"] = sorted(set(twin["by"]) | set(a["by"]))
            twin["maybe"] = twin.get("maybe", False) and a.get("maybe", False)
            alt = {c: v for c, v in a["vals"].items() if v and c != "I5" and norm(v) != norm(twin["vals"].get(c, ""))}
            for c in list(alt):
                if not twin["vals"].get(c):
                    twin["vals"][c] = alt.pop(c)
            twin["alt"].update(alt)
            twin["whys"].append({"by": 2, "t": a["why"], "c": ""})
            twin["ev"].append({"by": [2], "q": a["q"], "loc": a["loc"], "c": ""})
            twin["ids"].append(a["id"])
            continue
        out.append(dict(a, alt={}, ids=[a["id"]], whys=[{"by": a["by"][0], "t": a["why"], "c": ""}],
                        ev=[{"by": a["by"], "q": a["q"], "loc": a["loc"], "c": ""}]))
    units = []
    for a in out:
        ind = a["sec"] == "Indicators"
        u = Unit(("nv|" if ind else "nl|") + a["id"], a["sec"], f"{a['sec']} ({group})", -1, VAR if ind else ["L5"],
                 new=a["vals"], alt=a["alt"], by=a["by"], maybe=bool(a.get("maybe")), ids=a["ids"], type=a["vals"].get("L3", ""))
        u["why"], u["ev"], u["table"] = [w for w in a["whys"] if w["t"]], [e for e in a["ev"] if e["q"] or e["loc"]], a.get("table")
        units.append(u)
    return units


SAME = {  # check 2's new row -> check 1's new row for the same variable or point, where the names differ
    "9-A52": "9-I-V22+", "19-A47": "19-L5-FR7+", "24-A52": "24-I-V14+", "26-A60": "26-L5-FR6+", "26-A61": "26-L5-FR5+",
    "27-A88": "27-L5-FR4+",
}


def tidy(u, sheets, pid):
    """Who stands behind the sheet's value, per column; and drop empty parts."""
    u["seen"] = sorted(set(u["seen"]))
    if u["row"] >= 0:
        for c in u["codes"]:
            against = {b for p in u["props"].get(c, []) for b in p["by"]}
            unsure = c in u["ask"] or "row" in u["ask"]
            u["sheetBy"][c] = [b for b in u["seen"] if b not in against and not unsure]
    u["props"] = {c: p for c, p in u["props"].items() if p}
    u["remove"] = sorted(set(u["remove"]))
    return {k: v for k, v in u.items() if v not in ([], {}, None, "")}


def main():
    sheets, papers = read_workbook()
    ttl, problems, units = titles(), [], {}
    for pid, p in sorted(papers.items()):
        p["title"] = ttl.get(pid, "")
        us, adds = sheet_units(pid, sheets, p["group"]), []
        check1(pid, sheets, p["group"], us, adds, problems)
        check2(pid, sheets, p["group"], us, adds, problems)
        new = merge_adds(pid, sheets, p["group"], adds)
        order = {"Overview": 0, "Indicators": 1, "Limitations": 2}
        every = sorted([*us.values(), *new], key=lambda u: (order[u["sec"]], u.get("type", "") == "Future research", u["row"] < 0))
        units[pid] = [tidy(u, sheets, pid) for u in every]
        for u in units[pid]:                                       # a proposal must be a value the codebook allows
            for c, ps in list(u.get("props", {}).items()) + [(c, [{"v": v}]) for c, v in u.get("new", {}).items()]:
                for q in ps:
                    vals = [x.strip() for x in q["v"].split(";")] if c in MULTI else [q["v"]]
                    if c in {**OPTIONS, **MULTI} and any(x and x not in {**OPTIONS, **MULTI}[c] for x in vals):
                        problems.append(f"paper {pid} {u['key']} {c}: “{q['v']}” is not a codebook value")
    data = {"sheets": sheets, "papers": papers, "units": units, "rules": rules(), "options": OPTIONS, "multi": MULTI,
            "reviewedFill": REVIEWED, "wbHash": hashlib.sha256(WB.read_bytes()).hexdigest()[:16],
            "built": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")}
    text = lambda p: p.read_text(encoding="utf-8").replace("</script", "<\\/script")
    b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
    html = (SRC / "page.html").read_text(encoding="utf-8")
    for mark, part in {"/*__CSS__*/": text(SRC / "style.css"), "/*__LOCATE__*/": text(SRC / "locate.js"), "/*__APP__*/": text(SRC / "app.js"),
                       "/*__DATA__*/": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"), "__WORKBOOK_B64__": b64(WB),
                       "/*__EXCELJS__*/": text(VENDOR / "exceljs.min.js"), "/*__PDFJS__*/": text(VENDOR / "pdf.min.mjs"),
                       "__PDFJS_WORKER_B64__": b64(VENDOR / "pdf.worker.min.mjs")}.items():
        assert html.count(mark) == 1, mark
        html = html.replace(mark, part)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    n = Counter()
    for us in units.values():
        for u in us:
            n["units"] += 1
            n["new rows"] += "new" in u
            n["rows with a question"] += bool(u.get("props") or u.get("ask") or u.get("remove") or "new" in u)
            n["both checks propose the same"] += any(p["by"] == [1, 2] for ps in u.get("props", {}).values() for p in ps)
    print(f"Wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1e6:.1f} MB): " + ", ".join(f"{v} {k}" for k, v in n.items()))
    for p in problems:
        print("  !", p)
    if "--list" in sys.argv:
        for pid, us in units.items():
            for u in us:
                if u.get("props") or u.get("ask") or u.get("remove") or "new" in u:
                    print(pid, u["key"], {k: u[k] for k in ("props", "ask", "remove", "new", "alt", "by") if k in u})


if __name__ == "__main__":
    main()
