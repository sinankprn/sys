/* Finds quotes and table rows in a PDF, in the browser (no positions are stored at build time).
   A page is {n, w, h, words:[{t, k, x0,y0,x1,y1, r}], s, at}: k = letters and digits only, s = all k joined,
   at[i] = index of the word that character i belongs to. Matching on s ignores spacing, hyphenation,
   ligatures and punctuation, which differ between PDF readers. */
const Locate = (() => {
  const key = t => String(t || '').normalize('NFKD').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
  const CAP = /^(table|tab)\.?$/i;

  function page(n, tc, vp, Util) {
    const words = []; let open = null;       // open = last word, when the next item may continue it
    for (const it of tc.items) {
      if (it.str === undefined) continue;
      if (!it.str.trim()) { if (it.str || it.hasEOL) open = null; continue; }
      const m = Util.transform(vp.transform, it.transform), a = Math.atan2(m[1], m[0]), h = Math.hypot(m[2], m[3]) || 8;
      const c = Math.cos(a), s = Math.sin(a), len = it.str.length, cw = it.width / len;
      const re = /\S+/g; let g;
      while ((g = re.exec(it.str))) {
        const p = [g.index * cw, (g.index + g[0].length) * cw], xs = [], ys = [];
        for (const d of p) for (const u of [0.82, -0.2]) { xs.push(m[4] + c * d + s * h * u); ys.push(m[5] + s * d - c * h * u); }
        const w = {t: g[0], x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys), r: Math.round(a * 2 / Math.PI) & 3, h};
        if (open && g.index === 0 && open.r === w.r && (w.r & 1 ? Math.abs(w.x0 - open.x0) < 3 && Math.min(Math.abs(w.y0 - open.y1), Math.abs(open.y0 - w.y1)) < h * 0.12
                                                                 : Math.abs(w.y1 - open.y1) < h * 0.45 && Math.abs(w.x0 - open.x1) < h * 0.12)) {
          open.t += w.t; open.x0 = Math.min(open.x0, w.x0); open.x1 = Math.max(open.x1, w.x1); open.y0 = Math.min(open.y0, w.y0); open.y1 = Math.max(open.y1, w.y1);
        } else { words.push(w); open = w; }
        if (g.index + g[0].length < len) open = null;
      }
      if (it.hasEOL) open = null;
    }
    let s = ''; const at = [];
    words.forEach((w, i) => { w.k = key(w.t); for (let j = 0; j < w.k.length; j++) at.push(i); s += w.k; });
    return {n, w: vp.width, h: vp.height, words, s, at};
  }

  /* one box per text line for words i..j */
  function boxes(pg, i, j) {
    const out = [];
    for (const w of pg.words.slice(i, j + 1)) {
      if (!w.k && w.t.length < 1) continue;
      const l = out[out.length - 1];
      if (l && (w.r & 1 ? Math.abs(l[0] - w.x0) < 4 : Math.abs(l[3] - w.y1) < w.h * 0.6 && w.x0 > l[0] - 2 && w.x0 - l[2] < w.h * 4)) {
        l[0] = Math.min(l[0], w.x0); l[1] = Math.min(l[1], w.y0); l[2] = Math.max(l[2], w.x1); l[3] = Math.max(l[3], w.y1);
      } else out.push([w.x0, w.y0, w.x1, w.y1]);
    }
    return out;
  }
  function hitsOn(pg, k) {      // word ranges on a page that spell k, starting and ending at word edges
    const out = []; let p = -1;
    while ((p = pg.s.indexOf(k, p + 1)) >= 0) {
      const a = pg.at[p], b = pg.at[p + k.length - 1];
      const edge = (p === 0 || pg.at[p - 1] !== a) && (p + k.length === pg.s.length || pg.at[p + k.length] !== b);
      if (edge || k.length >= 18) out.push([a, b]);
    }
    return out;
  }
  const order = (pages, hint) => hint == null ? pages : [...pages].sort((a, b) => Math.abs(a.n - hint) - Math.abs(b.n - hint) || a.n - b.n);

  /* → {page, boxes, range, partial} or null. page is 1-based. */
  function quote(pages, text, hint) {
    const k = key(text); if (!k) return null;
    const ord = order(pages, hint);
    for (const pg of ord) { const h = hitsOn(pg, k); if (h.length) return {page: pg.n, boxes: boxes(pg, ...h[0]), range: h[0], partial: false}; }
    // a quote joined with "…": highlight every part found on the page that has most of them
    const parts = String(text).split(/\.\.\.|…|\s\|\s|\[[^\]]*\]/).map(key).filter(p => p.length >= 12);
    if (parts.length > 1) {
      let best = null;
      for (const pg of ord) { const hs = parts.map(p => hitsOn(pg, p)[0]).filter(Boolean); if (hs.length && (!best || hs.length > best.hs.length)) best = {pg, hs}; }
      if (best) return {page: best.pg.n, boxes: best.hs.flatMap(h => boxes(best.pg, ...h)), range: best.hs[0], partial: best.hs.length < parts.length};
    }
    // otherwise the longest run of its words found anywhere
    const ws = String(text).split(/\s+/).map(key).filter(Boolean), min = Math.min(5, ws.length);
    let best = null;
    if (ws.length >= 3) for (const pg of ord) for (let i = 0; i + min <= ws.length; i++) {
      let run = ws.slice(i, i + min).join(''); if (run.length < 14) continue;
      if (pg.s.indexOf(run) < 0) continue;
      let j = i + min; while (j < ws.length && pg.s.indexOf(run + ws[j]) >= 0) run += ws[j++];
      if (!best || run.length > best.run.length) best = {pg, run}; i = j - min;
    }
    if (best && best.run.length >= Math.min(20, k.length * 0.35)) { const p = best.pg.s.indexOf(best.run), r = [best.pg.at[p], best.pg.at[p + best.run.length - 1]]; return {page: best.pg.n, boxes: boxes(best.pg, ...r), range: r, partial: true}; }
    return null;
  }
  function all(pages, text, max = 200) {      // for the find box: every hit, also inside words
    const k = key(text), out = []; if (k.length < 2) return out;
    for (const pg of pages) { let p = -1; while ((p = pg.s.indexOf(k, p + 1)) >= 0) { const r = [pg.at[p], pg.at[p + k.length - 1]]; out.push({page: pg.n, boxes: boxes(pg, ...r)}); if (out.length >= max) return out; } }
    return out;
  }

  /* ---------- table rows ---------- */
  function lines(pg) {          // upright words grouped into visual lines, left to right
    if (pg.lines) return pg.lines;
    const ws = pg.words.map((w, i) => ({...w, i})).filter(w => w.r === 0).sort((a, b) => (a.y0 + a.y1) - (b.y0 + b.y1));
    const out = [];
    for (const w of ws) {
      const c = (w.y0 + w.y1) / 2; let l = null;
      for (let q = out.length - 1; q >= 0 && q > out.length - 6; q--) if (Math.abs(out[q].c - c) <= Math.max(2, w.h * 0.3)) { l = out[q]; break; }
      if (l) { l.w.push(w); l.y0 = Math.min(l.y0, w.y0); l.y1 = Math.max(l.y1, w.y1); } else out.push({c, y0: w.y0, y1: w.y1, w: [w]});
    }
    out.forEach(l => l.w.sort((a, b) => a.x0 - b.x0)); out.sort((a, b) => a.c - b.c);
    return pg.lines = out;
  }
  function captions(pg) {
    if (pg.caps) return pg.caps;
    const out = [];
    pg.words.forEach((w, i) => {
      if (!CAP.test(w.t) || w.r) return; const nx = pg.words[i + 1]; if (!nx || !/^([0-9]+|[IVX]+|[A-Z][0-9]+)[.:|]?$/.test(nx.t) || Math.abs(nx.y0 - w.y0) > w.h) return;
      const before = pg.words[i - 1];          // a caption starts its line; "see Table 2" does not
      if (before && !before.r && Math.abs(before.y1 - w.y1) < w.h * 0.5 && w.x0 - before.x1 < w.h * 1.6 && before.x1 <= w.x0 + 1) return;
      out.push({x: w.x0, y: w.y0, label: 'Table ' + nx.t.replace(/[.:|]$/, '')});
    });
    return pg.caps = out;
  }
  const segs = ws => { const out = []; for (const w of ws) { const l = out[out.length - 1]; if (l && w.x0 - l.x1 < Math.max(w.h * 0.95, 7)) { l.x1 = Math.max(l.x1, w.x1); l.n++; } else out.push({x0: w.x0, x1: w.x1, n: 1}); } return out; };

  /* left and right edge of the table around y: the whole page, or one text column of a two-column page */
  function extent(pg, x, y) {
    const near = lines(pg).filter(l => Math.abs(l.c - y) < 90), xs = near.flatMap(l => l.w), mid = pg.w / 2;
    const full = [Math.min(...xs.map(w => w.x0)), Math.max(...xs.map(w => w.x1))];
    const cross = xs.filter(w => w.x0 < mid - 1 && w.x1 > mid + 1).length;
    if (cross > 1) return full;
    const side = left => { const s = near.map(l => l.w.filter(w => left ? w.x1 <= mid + 4 : w.x0 >= mid - 4)).filter(l => l.length); return s; };
    const other = side(!(x < mid)), mine = side(x < mid);
    if (other.length < 4) return full;
    const fill = other.map(l => { const sg = segs(l); return sg.length === 1 && l.length >= 4 ? 1 : 0; });      // running text on the other side?
    if (fill.reduce((a, b) => a + b, 0) / fill.length < 0.6) return full;
    const w = mine.flat(); return w.length ? [Math.min(...w.map(q => q.x0)), Math.max(...w.map(q => q.x1))] : full;
  }
  function row(pg, range) {     // band over the table row holding these words, or null when they are running text
    const ws = pg.words.slice(range[0], range[1] + 1).filter(w => w.r === 0); if (!ws.length) return null;
    const x = ws[0].x0, y = (ws[0].y0 + ws[0].y1) / 2, [ex0, ex1] = extent(pg, x, y);
    const L = lines(pg).map(l => ({...l, w: l.w.filter(w => w.x0 >= ex0 - 1 && w.x1 <= ex1 + 1)})).filter(l => l.w.length);
    L.forEach(l => { l.y0 = Math.min(...l.w.map(w => w.y0)); l.y1 = Math.max(...l.w.map(w => w.y1)); });
    const i0 = L.findIndex(l => l.w.some(w => w.i === pg.words.indexOf(ws[0]))); if (i0 < 0) return null;
    const cap = captions(pg).filter(c => c.x >= ex0 - 12 && c.x <= ex1).filter(c => c.y < L[i0].y0 + 2).sort((a, b) => b.y - a.y)[0];
    const below = captions(pg).find(c => c.x >= ex0 - 12 && c.x <= ex1 && c.y > y && c.y - y < 420);
    const columnar = l => segs(l.w).length >= 2;
    if (cap && L[i0].y0 <= cap.y + 2) return null;                 // the caption itself
    const around = L.slice(Math.max(0, i0 - 4), i0 + 5), share = around.filter(columnar).length / around.length;
    if (share < 0.4 || (!cap && !below && share < 0.75)) return null;
    // the row: from its label line down to the next line that starts a new label in the first column
    const h = L[i0].w[0].h, first = L[i0].w[0].i === pg.words.indexOf(ws[0]);
    const x0s = around.filter(columnar).map(l => Math.round(l.w[0].x0)), mode = [...x0s].sort((p, q) => x0s.filter(v => Math.abs(v - q) < 3).length - x0s.filter(v => Math.abs(v - p) < 3).length || p - q)[0];
    const left = first ? x : mode === undefined ? L[i0].w[0].x0 : mode, s0 = segs(L[i0].w),
      isLab = l => { if (l.w[0].x0 <= left + h * 0.8) return true; const sg = segs(l.w); return first && sg.length >= Math.max(2, s0.length) && sg[0].x0 < s0[0].x1; };
    const gap = (a, b) => b.y0 - a.y1;
    let a = i0; while (a > 0 && !isLab(L[a]) && gap(L[a - 1], L[a]) < h * 0.55 && i0 - a < 6 && !(cap && L[a - 1].y0 <= cap.y + 2)) a--;
    if (!isLab(L[a])) a = i0;
    let b = Math.max(i0, L.findIndex(l => l.w.some(w => w.i === range[1]))); if (b - i0 > 8) b = i0;
    while (b + 1 < L.length && b - a < 9 && gap(L[b], L[b + 1]) < h * 0.55 && !isLab(L[b + 1])) b++;
    const y0 = Math.min(...L.slice(a, b + 1).map(l => l.y0)), y1 = Math.max(...L.slice(a, b + 1).map(l => l.y1));
    return {page: pg.n, boxes: [[ex0 - 3, y0 - 1.5, ex1 + 3, y1 + 1.5]], score: (first ? 3 : 0) + (columnar(L[i0]) ? 2 : 0) + (cap ? 2 : 0) + (L[i0].w.some(w => /\d/.test(w.t) && !ws.includes(pg.words[w.i])) ? 1 : 0), label: (cap || below || {}).label || 'Table', row: true, text: L.slice(a, b + 1).flatMap(l => l.w.map(w => w.t)).join(' ')};
  }
  function rowFor(pages, text, hint) {
    const k = key(text); if (k.length < 2) return null;
    let best = null;                          // the hit that looks most like a row label; ties go to the page named in the evidence
    order(pages, hint).forEach((pg, i) => { for (const h of hitsOn(pg, k)) { const r = row(pg, h); if (r) { r.score += pg.n === hint ? 5 : 0; if (!best || r.score > best.score) best = r; } } });
    return best;
  }
  /* v = {override, names[], quote, hint} → row, {none:true, note} or null */
  function tableRow(pages, v) {
    if (v.override) {
      if (/^none$/i.test(v.override.q)) return {none: true, note: v.override.note || ''};
      const r = rowFor(pages, v.override.q, v.override.hint); if (r) return r;
      const q = quote(pages, v.override.q, v.override.hint);         // explicit text outside a recognisable table: its own lines
      if (q && !q.partial) { const pg = pages[q.page - 1], [a, b] = extent(pg, q.boxes[0][0], q.boxes[0][1]); return {page: q.page, row: true, label: 'Table', boxes: [[a - 3, q.boxes[0][1] - 1.5, b + 3, q.boxes[q.boxes.length - 1][3] + 1.5]]}; }
    }
    const names = v.names.filter(n => key(n).length >= 3), ks = names.map(n => key(n).slice(0, 18));
    const q = v.quote ? quote(pages, v.quote, v.hint) : null, qr = q ? row(pages[q.page - 1], q.range) : null;
    if (qr && (!ks.length || ks.some(k => key(qr.text).includes(k)))) return qr;
    for (const n of names) { const r = rowFor(pages, n, v.hint); if (r) return r; }
    return qr;
  }
  return {key, page, quote, all, tableRow, rowFor, captions};
})();
if (typeof module !== 'undefined') module.exports = Locate;
