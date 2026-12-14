"""Find the table row an indicator comes from and return a highlight band across the whole row.

An anchor (a short piece of text in the row, e.g. the variable label or a quote from one cell)
is located on the page; the row is the detected table row around it (pymupdf find_tables).
When detection merges several variables into one row, that row is split again: one block per
row label (a line in the first column), each block starting at its label or centred on it,
following how the table's other rows are laid out.
"""
import re

import pymupdf

from evidence import find_quote

CAPTION = re.compile(r"^\s*(Table|TABLE|Tab\.)\s*([0-9]+|[IVX]+)\b")


class Tables:
    def __init__(self, doc):
        self.doc, self._tabs, self._caps, self._segs, self._col2 = doc, {}, {}, {}, {}

    def on(self, pno):
        """[(bbox, [row bboxes])] for the tables detected on a page."""
        if pno not in self._tabs:
            out = []
            try:
                for t in self.doc[pno].find_tables().tables:
                    rows = [pymupdf.Rect(r.bbox) for r in t.rows if r.bbox]
                    bb = pymupdf.Rect(t.bbox)
                    xs = sorted({round(c[0]) for c in t.cells if c})
                    col2 = xs[1] if len(xs) > 1 else bb.x0 + 0.3 * bb.width
                    try:                 # label column = first column that is mostly words
                        grid = t.extract()
                        if grid and len(grid[0]) == len(xs):
                            for j in range(len(xs) - 1):
                                cells = [row[j] for row in grid[1:] if row[j]]
                                if cells and sum(len(re.findall(r"[A-Za-z]", c)) >= 3 for c in cells) >= 0.5 * len(cells):
                                    col2 = xs[j + 1]
                                    break
                        if grid and sum(bool(row[0]) for row in grid[1:]) < 0.3 * max(len(grid) - 1, 1):
                            bb = pymupdf.Rect(xs[1], bb.y0, bb.x1, bb.y1)   # drop the margin
                            col2 = self._data_start(pno, bb) or col2
                    except Exception:
                        pass
                    self._col2[(pno, tuple(round(v) for v in bb))] = col2
                    out.append((bb, [r & bb for r in rows]))
            except Exception:
                pass
            self._tabs[pno] = out
        return self._tabs[pno]

    def _data_start(self, pno, clip):
        """First column was empty (page margin read as a column): the label column ends where
        the numbers start, i.e. at the leftmost x where many numeric cells line up."""
        num = re.compile(r"^[\d.,:%()\u2013\u2212+-]+$")
        xs = [round(w[0] / 4) * 4 for w in self.doc[pno].get_text("words", clip=clip) if num.match(w[4])]
        if not xs:
            return None
        counts = {x: xs.count(x) for x in set(xs)}
        top = max(counts.values())
        return min(x for x, c in counts.items() if c >= 0.5 * top) - 2

    def captions(self, pno):
        if pno not in self._caps:
            caps = []
            for b in self.doc[pno].get_text("dict")["blocks"]:
                for line in b.get("lines", []):
                    text = "".join(sp["text"] for sp in line["spans"])
                    m = CAPTION.match(text)
                    if m:
                        caps.append((line["bbox"][1], f"Table {m.group(2)}"))
            self._caps[pno] = caps
        return self._caps[pno]

    def caption_for(self, pno, top):
        """Nearest 'Table N' caption above y=top on the page, else the first one on the page,
        else the last one on the previous page (tables continued over a page break)."""
        above = [c for c in self.captions(pno) if c[0] <= top + 2]
        if above:
            return max(above)[1]
        if self.captions(pno):
            return min(self.captions(pno))[1]
        if pno > 0 and self.captions(pno - 1):
            return max(self.captions(pno - 1))[1]
        return "Table"

    def table_at(self, pno, rect):
        for bbox, rows in self.on(pno):
            if bbox.intersects(rect):
                return bbox, rows
        return None

    def lines_in(self, pno, bbox):
        """Visual text lines inside a table: (y-centre, y0, y1, is_label). A label is a line lying
        in the first column (left of where the second column starts)."""
        key = (pno, tuple(round(v) for v in bbox))
        col2 = self._col2.get(key, bbox.x0 + 0.3 * bbox.width)
        lines = {}
        for w in self.doc[pno].get_text("words"):
            if not bbox.contains(pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2)):
                continue
            k = (w[5], w[6])
            x0, x1, y0, y1 = lines.get(k, (9e9, -9e9, 9e9, -9e9))
            lines[k] = (min(x0, w[0]), max(x1, w[2]), min(y0, w[1]), max(y1, w[3]))
        segs = sorted(((y0 + y1) / 2, y0, y1, x1 <= col2 + 2) for x0, x1, y0, y1 in lines.values())
        out = []                       # cells on the same visual line form one line
        for yc, y0, y1, lab in segs:   # (yc, y0, y1, is_label, has other cells too)
            if out and abs(yc - out[-1][0]) <= 2:
                py, p0, p1, pl, pm = out[-1]
                out[-1] = (py, min(p0, y0), max(p1, y1), pl or lab, pm or not lab)
            else:
                out.append((yc, y0, y1, lab, not lab))
        return out

    @staticmethod
    def labels_of(L):
        out = []
        for i, l in enumerate(L):
            if l[3] and (not out or l[0] - L[out[-1]][0] > 2):
                out.append(i)
        return out

    def alignment(self, pno, bbox, rows):
        """'centre' if labels sit in the middle of their multi-line rows, else 'top'."""
        key = (pno, tuple(round(v) for v in bbox))
        if key in self._segs:
            return self._segs[key]
        L = self.lines_in(pno, bbox)
        votes = {"top": 0, "centre": 0}
        near = lambda a, b: abs(a[0] - b[0]) <= 1.6 * max(a[2] - a[1], b[2] - b[1], 6)
        for i, l in enumerate(L):
            if not l[3]:
                continue
            nxt = L[i + 1] if i + 1 < len(L) and not L[i + 1][3] and near(l, L[i + 1]) else None
            prv = L[i - 1] if i > 0 and not L[i - 1][3] and near(l, L[i - 1]) else None
            if l[4] and nxt:           # label shares its line with values, continuation below
                votes["top"] += 1
            elif not l[4] and nxt and prv:   # label alone, lines of its row above and below
                votes["centre"] += 1
        self._segs[key] = "centre" if votes["centre"] > votes["top"] else "top"
        return self._segs[key]

    def split(self, L, mode):
        """Split lines L (top-down) into consecutive rows, one per label, each row starting at
        its label (top) or centred on it (centre). Returns [(y0, y1)] per label."""
        labs = self.labels_of(L)
        if not labs:
            return []
        n, m = len(L), len(labs)
        span = lambda a, b: (min(L[t][1] for t in range(a, b)), max(L[t][2] for t in range(a, b)))
        if mode == "top":                 # lines above the first label belong to the row before
            bounds = labs + [n]
            return [span(bounds[k], bounds[k + 1]) for k in range(m)]

        def cost(a, b, k):
            y0, y1 = span(a, b)
            return abs((y0 + y1) / 2 - L[labs[k]][0])
        # leading lines (before the first row) and trailing lines (after the last) may belong to
        # neighbouring rows outside this region, so the first row may start late and the last end early
        dp = [dict() for _ in range(m)]; back = [dict() for _ in range(m)]; start = {}
        for b in range(labs[0] + 1, (labs[1] if m > 1 else n) + 1):
            dp[0][b], start[b] = min((cost(a0, b, 0), a0) for a0 in range(0, labs[0] + 1))
        for k in range(1, m):
            hi = labs[k + 1] if k + 1 < m else n
            for b in range(labs[k] + 1, hi + 1):
                cands = [(v + cost(a, b, k), a) for a, v in dp[k - 1].items() if a <= labs[k]]
                if cands:
                    dp[k][b], back[k][b] = min(cands)
        if not dp[m - 1]:
            return []
        end = min(dp[m - 1], key=dp[m - 1].get)
        bounds, b = [end], end
        for k in range(m - 1, 0, -1):
            b = back[k][b]; bounds.append(b)
        bounds.append(start[b] if m > 1 else start[end]); bounds.reverse()
        return [span(bounds[k], bounds[k + 1]) for k in range(m)]

    def band(self, pno, rects):
        """Row band (Rect) and caption for anchor rects on page pno; None if not in a table."""
        anchor = pymupdf.Rect(rects[0])
        for r in rects[1:]:
            anchor |= r
        hit = self.table_at(pno, anchor)
        if not hit:
            return None
        bbox, rows = hit
        cap = self.caption_for(pno, bbox.y0)
        line_h = max(rects[0].height, 6)
        y_mid = (rects[0].y0 + rects[0].y1) / 2
        L = self.lines_in(pno, bbox)
        row = [r for r in rows if r.y0 - 1 <= y_mid <= r.y1 + 1]
        if row:
            reg = row[0]
            sub = [l for l in L if reg.y0 - 1 <= l[0] <= reg.y1 + 1]
            band = None
            labs = self.labels_of(sub)
            if len(labs) <= 1:
                band = pymupdf.Rect(bbox.x0, reg.y0, bbox.x1, reg.y1)
                if labs and sub and self.alignment(pno, bbox, rows) == "centre":
                    # centred rows are symmetric around their label: drop lines from a neighbouring row
                    c = sub[labs[0]][0]
                    reach = min(c - min(l[1] for l in sub), max(l[2] for l in sub) - c) + line_h * 0.6
                    keep = [l for l in sub if abs(l[0] - c) <= reach]
                    band = pymupdf.Rect(bbox.x0, min(l[1] for l in keep) - 1.5, bbox.x1, max(l[2] for l in keep) + 1.5)
            else:                      # detection merged several rows: split them
                for y0, y1 in self.split(sub, self.alignment(pno, bbox, rows)):
                    if y0 - 1 <= y_mid <= y1 + 1:
                        band = pymupdf.Rect(bbox.x0, y0 - 1.5, bbox.x1, y1 + 1.5)
                        break
            if band is not None and band.height <= 14 * line_h:
                return band | pymupdf.Rect(bbox.x0, anchor.y0 - 1, bbox.x1, anchor.y1 + 1), cap
        return pymupdf.Rect(bbox.x0, anchor.y0 - 1.5, bbox.x1, anchor.y1 + 1.5), cap

    def band_free(self, pno, rects):
        """No table detected around an explicit anchor: the anchor's lines across the text width."""
        anchor = pymupdf.Rect(rects[0])
        for r in rects[1:]:
            anchor |= r
        words = self.doc[pno].get_text("words")
        x0 = min((w[0] for w in words), default=anchor.x0)
        x1 = max((w[2] for w in words), default=anchor.x1)
        return pymupdf.Rect(x0, anchor.y0 - 1.5, x1, anchor.y1 + 1.5), self.caption_for(pno, anchor.y0)

    def row_text(self, pno, box):
        r = pymupdf.Rect(box)
        return " ".join(w[4] for w in self.doc[pno].get_text("words")
                        if r.contains(pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2)))


_WORDS = {}


def find_all(doc, quote):
    """Every (page, rects) match of a short text, in page order."""
    from evidence import norm_token, page_words
    target = [norm_token(t) for t in quote.split() if norm_token(t)]
    out = []
    if not target:
        return out
    for pno in range(len(doc)):
        key = (doc.name, pno)
        if key not in _WORDS:
            words = page_words(doc[pno]); _WORDS[key] = (words, [w for w, _ in words])
        words, toks = _WORDS[key]; n = len(target)
        for i in range(len(toks) - n + 1):
            if toks[i:i + n] == target:
                out.append((pno, [r for _, rs in words[i:i + n] for r in rs]))
    return out


def norm_box(page, r):
    pr = page.rect
    return [round((r.x0 - pr.x0) / pr.width, 4), round((r.y0 - pr.y0) / pr.height, 4),
            round((r.x1 - pr.x0) / pr.width, 4), round((r.y1 - pr.y0) / pr.height, 4)]


def norm_text(t):
    t = t.replace("\ufb01", "fi").replace("\ufb02", "fl").lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def result(doc, tables, pno, band, label, anchor):
    return {"page": pno, "boxes": [norm_box(doc[pno], band)], "label": label, "anchor": anchor,
            "text": tables.row_text(pno, band)}


def row_from_hits(doc, tables, hits, anchor, free=False):
    """First hit that sits in a table gives the row; with free=True an explicit anchor outside
    any detected table still gives a band (its lines across the text width)."""
    for pno, rects in hits:
        res = tables.band(pno, rects)
        if res:
            return result(doc, tables, pno, *res, anchor)
    if free and hits:
        pno, rects = hits[0]
        return result(doc, tables, pno, *tables.band_free(pno, rects), anchor)
    return None


def table_row(doc, tables, anchors, hint=None, quote_hit=None, names=()):
    """Explicit anchors first; then the quote's own row, kept only if it holds the variable's
    name (when the name is in the table somewhere); then the name itself."""
    for a in anchors:
        if a:
            hits = find_all(doc, a)
            if hint is not None:
                hits.sort(key=lambda h: h[0] != hint)
            res = row_from_hits(doc, tables, hits, a, free=True)
            if res:
                return res
    qres = row_from_hits(doc, tables, [quote_hit], "quote") if quote_hit else None
    keys = [norm_text(n)[:18] for n in names if len(norm_text(n)) >= 3]
    if qres and (not keys or any(k in norm_text(qres["text"]) for k in keys)):
        return qres
    for n in names:
        if len(norm_text(n)) >= 3:
            res = row_from_hits(doc, tables, find_all(doc, n), "name")
            if res:
                return res
    return qres
