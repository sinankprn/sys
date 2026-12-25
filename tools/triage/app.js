"use strict";
const D = JSON.parse(document.getElementById('data').textContent), P = D.papers;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const norm = v => String(v ?? '').replace(/\s+/g, ' ').trim().toLowerCase();
const plural = (n, one, many) => `${n} ${n === 1 ? one : many || one + 's'}`;
const SECS = ['Overview', 'Indicators', 'Limitations'], VAR = ['I5', 'I3', 'I4', 'I6', 'I7'];
const NAMES = {I5: 'Name', I3: 'Role', I4: 'Dimension', I6: 'Definition', I7: 'Measure', L5: 'Point', O15: 'Human resources', O16: 'Financial',
  O17: 'Infrastructure', O18: 'Planning', O19: 'Relationships', O20: 'External', O21: 'Critical elements', O13: 'Clubs in sample', O14: 'People in sample'};
const GROUPS = [['Publication', ['O2', 'O3', 'O4', 'O5']], ['Study', ['O6', 'O7', 'O8', 'O9', 'O10', 'O11', 'O12', 'O13', 'O14']], ['Capacity covered', ['O15', 'O16', 'O17', 'O18', 'O19', 'O20', 'O21']], ['Analysis', ['O22', 'O23']]];
const PIDS = Object.keys(P).map(Number).sort((a, b) => a - b);

/* ---------- what you decided (kept in this browser) ----------
   val  cell -> the value to export, when it differs from the sheet      ok    cell -> you looked at it (green on export)
   rm   row -> delete on export        keep  row -> a suggested removal you turned down
   park unit -> unsure      note unit -> text      add  unit -> {c:'add'|'skip', vals}      manual 'pid|section' -> [values]
   A cell is 'sheet|pid|row|code', a row 'sheet|pid|row', a unit 'pid/key'. */
const STORE = 'triage-v3', OLD = 'triage-v2';
const blank = () => ({v: 3, wbHash: D.wbHash, val: {}, ok: {}, rm: {}, keep: {}, park: {}, note: {}, add: {}, manual: {}, last: null});
let S = blank();
let cur = {pid: null, sec: 'Overview', key: null, only: false, ev: 0, edit: null, rule: null, note: false, why: false, more: false};
const undo = [];
function save() { try { localStorage.setItem(STORE, JSON.stringify(S)); } catch (e) { toast('This browser could not save your progress. Use Menu, Save a backup.'); } }
function change(fn) { undo.push({s: JSON.stringify(S), at: {...cur}}); if (undo.length > 60) undo.shift(); fn(); save(); }

/* ---------- units and their state ---------- */
const uid = u => u.pid + '/' + u.key;
const cellOf = (u, c) => `${u.sheet}|${u.pid}|${u.row}|${c}`, rowOf = u => `${u.sheet}|${u.pid}|${u.row}`;
const rowsOf = {}; for (const [n, sh] of Object.entries(D.sheets)) for (const r of sh.rows) (rowsOf[n + '|' + r.pid] = rowsOf[n + '|' + r.pid] || []).push(r);
const col = (sheet, c) => D.sheets[sheet].codes.indexOf(c);
const sheetVal = (u, c) => { const r = (rowsOf[u.sheet + '|' + u.pid] || [])[u.row]; return r ? r.vals[col(u.sheet, c)] : ''; };
const green = (u, c) => { const r = (rowsOf[u.sheet + '|' + u.pid] || [])[u.row]; return !!(r && r.fill[col(u.sheet, c)]); };
const BYKEY = {};
for (const pid of PIDS) for (const u of D.units[pid]) { u.pid = pid; u.props = u.props || {}; u.sheetBy = u.sheetBy || {}; u.askc = u.ask || []; u.why = u.why || []; u.ev = u.ev || []; BYKEY[uid(u)] = u; }
const finalVal = (u, c) => { const k = cellOf(u, c); return k in S.val ? S.val[k] : sheetVal(u, c); };
const cellDone = (u, c) => !!S.ok[cellOf(u, c)] || green(u, c);
/* a suggestion stands out only when no check backs the sheet's value; otherwise it is an optional alternative */
const cellAsks = (u, c) => !u.new && !!(u.props[c] && !(u.sheetBy[c] || []).length || u.askc.includes(c) || u.askc.includes('row') && c === 'I5');
const openAsks = u => u.codes.filter(c => cellAsks(u, c) && !cellDone(u, c));
const removeOpen = u => !!u.remove && !S.rm[rowOf(u)] && !S.keep[rowOf(u)] && !u.codes.every(c => green(u, c));
const newVals = u => ({...u.new, ...((S.add[uid(u)] || {}).vals || {})});
function state(u) {   // gone | unsure | done | ask | check
  if (u.new) { if (S.add[uid(u)] && S.add[uid(u)].c) return S.add[uid(u)].c === 'add' ? 'done' : 'skip'; return S.park[uid(u)] ? 'unsure' : 'ask'; }
  if (S.rm[rowOf(u)]) return 'gone';
  if (S.park[uid(u)]) return 'unsure';
  if (removeOpen(u) || openAsks(u).length) return 'ask';
  return u.codes.every(c => cellDone(u, c)) ? 'done' : 'check';
}
const FIN = new Set(['done', 'gone', 'skip']);
const left = u => { const s = state(u); return s === 'ask' || s === 'check'; };
const unitsOf = (pid, sec) => D.units[pid].filter(u => u.sec === sec);
const secsOf = pid => SECS.filter(s => D.sheets[`${s} (${P[pid].group})`]);
function stats(us) { const n = {total: us.length, done: 0, ask: 0, check: 0, unsure: 0}; for (const u of us) { const s = state(u); if (FIN.has(s)) n.done++; else n[s]++; } return n; }
const label = u => u.sec === 'Overview' ? NAMES[u.codes[0]] || D.sheets[u.sheet].head[col(u.sheet, u.codes[0])].replace(/^\S+ /, '')
  : u.sec === 'Indicators' ? (u.new ? newVals(u).I5 : finalVal(u, 'I5')) || '(no name)' : u.new ? 'New point' : (u.type === 'Limitation' ? 'Limitation ' : 'Future research ') + u.no;

/* ---------- moving on from the earlier version of this tool ---------- */
function migrate(old) {
  const n = blank(); n.wbHash = old.wbHash || D.wbHash;
  const DONE = new Set(['accept', 'keep', 'confirm', 'custom', 'keepall']);
  const okRow = (sheet, pid, row) => { const u = D.units[pid] && D.units[pid].find(x => x.sheet === sheet && x.row === row); if (u) (u.sec === 'Overview' ? [] : u.codes).forEach(c => n.ok[cellOf(u, c)] = 1); };
  for (const [k, v] of Object.entries(old.edits || {})) { const [sheet, pid, row, code] = k.split('|'); if (code === '__remove') { if (v) n.rm[`${sheet}|${pid}|${row}`] = 1; } else { n.val[k] = v; n.ok[k] = 1; } }
  for (const k of Object.keys(old.ok || {})) { const [sheet, pid, row, code] = k.split('|'); if (code === '*') okRow(sheet, +pid, +row); else n.ok[k] = 1; }
  const byId = {}; for (const u of Object.values(BYKEY)) (u.ids || []).forEach(i => byId[i] = u);
  const settled = new Set();
  for (const [id, d] of Object.entries(old.dec || {})) {
    let m, u = null;
    if ((m = id.match(/^A(\d+)-\d+-(.+)$/))) {
      u = BYKEY[m[1] + '/' + m[2]]; if (!u || !d.choice) continue;
      if (d.choice === 'unsure') n.park[uid(u)] = 1;
      else { settled.add(uid(u)); u.codes.filter(c => (u.props[c] || []).some(p => p.by.includes(2)) || u.askc.includes(c)).forEach(c => n.ok[cellOf(u, c)] = 1); if (u.remove && !n.rm[rowOf(u)]) n.keep[rowOf(u)] = 1; }
      continue;
    }
    if (byId[id]) { u = byId[id]; if (d.choice === 'add' || d.choice === 'keep') n.add[uid(u)] = {c: d.choice === 'add' ? 'add' : 'skip', vals: d.values || {}}; else if (d.choice === 'unsure') n.park[uid(u)] = 1; if (d.note) n.note[uid(u)] = d.note; continue; }
    if ((m = id.match(/^(\d+)-(O\d+)[a-z]?$/))) u = BYKEY[`${m[1]}/ov|${m[2]}`];
    else if ((m = id.match(/^(\d+)-I-V(\d+)$/))) u = BYKEY[`${m[1]}/v|${m[2] - 1}`];
    else if ((m = id.match(/^(\d+)-L5-(Lim|FR)(\d+)$/))) u = (D.units[m[1]] || []).find(x => x.sec === 'Limitations' && x.no === m[3] && x.type === (m[2] === 'Lim' ? 'Limitation' : 'Future research'));
    if (!u) continue;
    if (d.note) n.note[uid(u)] = d.note;
    if (d.choice === 'unsure') n.park[uid(u)] = 1;
    if (DONE.has(d.choice)) { u.codes.forEach(c => n.ok[cellOf(u, c)] = 1); if (u.remove) n.keep[rowOf(u)] = 1; }
    for (const [c, f] of Object.entries(d.fields || {})) if (f && DONE.has(f.choice)) n.ok[cellOf(u, c)] = 1;
  }
  for (const [k, l] of Object.entries(old.added || {})) { const [sheet, pid] = k.split('|'); if (l.length) n.manual[pid + '|' + sheet.split(' ')[0]] = l; }
  for (const k of Object.keys(old.reviewed || {})) { const [sheet, pid] = k.split('|'); (D.units[pid] || []).filter(u => u.sheet === sheet && !u.new).forEach(u => u.codes.forEach(c => { if (!cellAsks(u, c)) n.ok[cellOf(u, c)] = 1; })); }
  // where check 2 disagrees and you never answered it, the question stays open
  for (const u of Object.values(BYKEY)) if (!u.new && !settled.has(uid(u))) for (const c of u.codes) { const k = cellOf(u, c), p = (u.props[c] || []).filter(q => q.by.includes(2)); if (p.length && n.ok[k] && !(k in n.val)) delete n.ok[k]; }
  return n;
}
const countS = s => ['ok', 'rm', 'keep', 'add', 'park', 'note', 'manual'].reduce((a, k) => a + Object.keys(s[k] || {}).length, 0);
function adopt(obj) { return obj && obj.v === 3 ? Object.assign(blank(), obj) : migrate(obj || {}); }
let carried = 0;
try {
  const now = localStorage.getItem(STORE), old = localStorage.getItem(OLD);
  if (now) S = adopt(JSON.parse(now)); else if (old) { S = migrate(JSON.parse(old)); carried = Object.keys(S.ok).length + Object.keys(S.rm).length + Object.keys(S.add).length; save(); }
} catch (e) { console.warn(e); }

/* ---------- decisions ---------- */
function setCell(u, c, v) { const k = cellOf(u, c); if (v === sheetVal(u, c)) delete S.val[k]; else S.val[k] = v; S.ok[k] = 1; delete S.park[uid(u)]; }
const cards = () => { const us = unitsOf(cur.pid, cur.sec); return cur.only ? us.filter(u => state(u) === 'ask' || u.key === cur.key) : us; };
const curUnit = () => cur.key && BYKEY[cur.pid + '/' + cur.key];
const settle = u => left(u) ? render() : next();          // stay while the card still has something to look at
const tickAll = u => u.codes.forEach(c => { if (!cellDone(u, c)) S.ok[cellOf(u, c)] = 1; });
/* Enter: what is shown is right. It never takes a suggestion. */
function keep() {
  const u = curUnit(); if (!u || FIN.has(state(u))) return next();
  change(() => {
    delete S.park[uid(u)];
    if (u.new) S.add[uid(u)] = {...(S.add[uid(u)] || {}), c: 'skip'};
    else { if (removeOpen(u)) S.keep[rowOf(u)] = 1; tickAll(u); }
  }); next();
}
const suggested = u => u && !FIN.has(state(u)) && (u.new ? 'new' : removeOpen(u) ? 'remove' : openAsks(u).some(c => u.props[c]) ? 'use' : null);
/* S: take the suggestion */
function take() {
  const u = curUnit(), k = suggested(u); if (!k) return toast('Nothing is suggested here');
  change(() => {
    delete S.park[uid(u)];
    if (k === 'new') S.add[uid(u)] = {...(S.add[uid(u)] || {}), c: 'add'}; else if (k === 'remove') S.rm[rowOf(u)] = 1;
    else openAsks(u).filter(c => u.props[c]).forEach(c => setCell(u, c, u.props[c][0].v));
  }); if (k === 'use') settle(u); else next();
}
function tick(u, c) { const k = cellOf(u, c), on = !S.ok[k]; change(() => { if (on) S.ok[k] = 1; else delete S.ok[k]; delete S.park[uid(u)]; if (on && removeOpen(u) && u.codes.length === 1) S.keep[rowOf(u)] = 1; }); cur.key = u.key; if (on) settle(u); else { render(); showEvidence(); } }
function parkUnit() { const u = curUnit(); if (!u) return; const on = S.park[uid(u)]; change(() => { if (on) delete S.park[uid(u)]; else S.park[uid(u)] = 1; }); if (on) render(); else next(); }
function reopen(u) { change(() => { if (u.new) delete S.add[uid(u)]; else { delete S.rm[rowOf(u)]; delete S.keep[rowOf(u)]; } delete S.park[uid(u)]; }); render(); }
function removeUnit(u) { change(() => { S.rm[rowOf(u)] = 1; delete S.keep[rowOf(u)]; delete S.park[uid(u)]; }); toast('It will be removed on export', 5000, true); next(); }
function undoLast() { const h = undo.pop(); if (!h) return toast('Nothing to undo'); S = JSON.parse(h.s); save(); const same = h.at.pid === cur.pid; cur = {...h.at, edit: null}; if (same) { render(); showEvidence(); } else openPaper(cur.pid, cur.sec, cur.key); toast('Undone'); }

/* ---------- moving about ---------- */
function openUnit(key, scroll = true) { cur.key = key; cur.ev = 0; cur.edit = null; cur.note = false; cur.more = false; cur.done = false; const u = curUnit(); if (u) S.last = {pid: cur.pid, sec: cur.sec, key}; save(); render(scroll); showEvidence(); }
const wants = u => cur.only ? state(u) === 'ask' : left(u);
function next() {
  const us = unitsOf(cur.pid, cur.sec), i = us.findIndex(u => u.key === cur.key);
  const u = us.slice(i + 1).find(wants) || us.find(wants);
  if (u) return openUnit(u.key);
  const secs = secsOf(cur.pid), s = secs.find(x => x !== cur.sec && unitsOf(cur.pid, x).some(wants));
  if (s) { toast(`${cur.sec} finished. Next: ${s}`, 1500); cur.sec = s; return openUnit(unitsOf(cur.pid, s).find(wants).key); }
  cur.key = null; cur.done = true; cur.edit = null; render(); $('#list').scrollTop = 0;
}
function step(d) { const us = cards(), i = us.findIndex(u => u.key === cur.key), u = us[i < 0 ? 0 : Math.min(us.length - 1, Math.max(0, i + d))]; if (u) openUnit(u.key); }
function openPaper(pid, sec, key) {
  cur.pid = pid; cur.done = false; cur.edit = null; cur.note = false;
  const secs = secsOf(pid), first = secs.find(s => unitsOf(pid, s).some(wants));
  cur.sec = sec && secs.includes(sec) ? sec : first || secs[0];
  $('#home').hidden = true; $('#review').hidden = false;
  if (key === undefined) { const u = unitsOf(pid, cur.sec).find(wants); if (!u && !sec) { cur.key = null; cur.done = true; } else key = (u || unitsOf(pid, cur.sec)[0] || {}).key; }
  cur.key = key || null;
  if (cur.key) { S.last = {pid, sec: cur.sec, key: cur.key}; save(); }
  render(); PDF.show(pid).then(showEvidence);
}
function goHome() { cur.pid = null; $('#home').hidden = false; $('#review').hidden = true; render(); }
const nextPaper = () => { const i = PIDS.indexOf(cur.pid); return [...PIDS.slice(i + 1), ...PIDS.slice(0, i)].find(p => D.units[p].some(left)); };

/* ---------- drawing ---------- */
function render(scroll = true) { if (cur.pid == null) { drawTop(); return drawHome(); } drawTop(); drawHead(); drawList(scroll); drawBar(); }
function drawTop() {
  const i = PIDS.indexOf(cur.pid), n = cur.pid != null && stats(D.units[cur.pid]);
  $('#top').innerHTML = (cur.pid == null ? `<h1>Extraction check</h1><span class="grow"></span><span class="soft small">${PIDS.filter(p => !D.units[p].some(left)).length} of ${PIDS.length} papers done</span>`
    : `<button data-do="home">All papers</button><div class="paper-nav"><button data-do="prevp" title="Previous paper" aria-label="Previous paper" ${i ? '' : 'disabled'}>‹</button><b>${cur.pid}. ${esc(P[cur.pid].ref)}</b><button data-do="nextp" title="Next paper" aria-label="Next paper" ${i < PIDS.length - 1 ? '' : 'disabled'}>›</button></div>
      <div class="meter" title="${n.done} of ${n.total} done in this paper"><i style="width:${100 * n.done / n.total}%"></i></div><span class="grow"></span>`) +
    `<button data-do="export">Export Excel</button>
     <div class="menu"><button data-do="menu" aria-expanded="false">Menu</button><div hidden>
       <button data-do="only">${cur.only ? '✓ ' : ''}Show only items with a suggestion</button>
       <button data-do="pdfs">Add PDFs…</button><button data-do="backup">Save a backup of my progress</button><button data-do="restore">Restore a backup…</button>
       <button data-do="wb">Export into a different workbook…</button><button data-do="help">Help and shortcuts</button></div></div>`;
}
function drawHome() {
  const have = PDF.have.size, n = stats(Object.values(BYKEY)), last = S.last && P[S.last.pid] && D.units[S.last.pid].some(left) ? S.last : null;
  const first = last ? last.pid : PIDS.find(p => D.units[p].some(left));
  let h = '<div class="wrap">';
  if (have < PIDS.length) h += `<div class="start need"><div class="grow"><h2>${have ? `${PIDS.length - have} papers have no PDF yet` : 'First, add your PDFs'}</h2>
      <div>${have ? 'Missing: ' + PIDS.filter(p => !PDF.have.has(p)).join(', ') + '. ' : ''}Choose the folder with the papers, or drop the files on this page. They stay on this computer.</div></div>
      <button class="${have ? '' : 'primary'}" data-do="folder">Choose folder…</button><button data-do="files">Choose files…</button></div>`;
  h += first ? `<div class="start"><div class="grow"><h2>${first}. ${esc(P[first].ref)}</h2><div class="soft">${esc(P[first].title)}</div></div>
      <button class="${have ? 'primary' : ''}" data-do="continue" data-pid="${first}">${last ? 'Continue' : 'Start'}</button></div>`
    : `<div class="start"><div class="grow"><h2>Every paper is checked</h2><div>${n.unsure ? plural(n.unsure, 'item') + ' still marked not sure.' : 'Export the workbook to finish.'}</div></div><button class="primary" data-do="export">Export Excel</button></div>`;
  h += '<table class="papers"><tbody>';
  for (const pid of PIDS) {
    const s = stats(D.units[pid]), fin = !s.ask && !s.check;
    h += `<tr data-open="${pid}" tabindex="0"><td><b>${pid}. ${esc(P[pid].ref)}</b>${PDF.have.has(pid) ? '' : ' <span class="small soft">(no PDF)</span>'}</td>
      <td class="r"><div class="meter"><i style="width:${100 * s.done / s.total}%"></i></div></td>
      <td class="r w">${fin ? '<span class="tagd">✓ Done</span>' : `<span class="soft small num">${s.ask + s.check} left</span>`}${s.unsure ? ` <span class="small soft num">· ${s.unsure} not sure</span>` : ''}</td></tr>`;
  }
  $('#home').innerHTML = h + '</tbody></table></div>';
}
function drawHead() {
  $('#phead').innerHTML = '<div class="tabs">' + secsOf(cur.pid).map(s => {
    const n = stats(unitsOf(cur.pid, s)), l = n.ask + n.check; return `<button data-sec="${s}" class="${s === cur.sec && !cur.done ? 'on' : ''}">${s} ${l ? `<span class="n num">${l} left</span>` : '<span class="ok">✓</span>'}</button>`; }).join('') + '</div>';
}
/* words that differ from the sheet's value, marked */
function diff(a, b) {
  const x = a.split(/\s+/).filter(Boolean), y = b.split(/\s+/).filter(Boolean);
  if (!x.length || !y.length || x.length + y.length > 160 || x.length + y.length < 5) return esc(b);
  const t = Array.from({length: x.length + 1}, () => new Array(y.length + 1).fill(0));
  for (let i = x.length - 1; i >= 0; i--) for (let j = y.length - 1; j >= 0; j--) t[i][j] = x[i] === y[j] ? t[i + 1][j + 1] + 1 : Math.max(t[i + 1][j], t[i][j + 1]);
  if (t[0][0] < Math.min(x.length, y.length) * 0.4) return esc(b);
  const out = []; let i = 0, j = 0;
  const put = (w, k) => { const l = out[out.length - 1]; if (l && l.k === k) l.w.push(w); else out.push({k, w: [w]}); };
  while (i < x.length || j < y.length) if (i < x.length && j < y.length && x[i] === y[j]) { put(y[j], ''); i++; j++; } else if (j < y.length && (i >= x.length || t[i][j + 1] >= t[i + 1][j])) put(y[j++], 'ins'); else put(x[i++], 'del');
  return out.map(o => o.k ? `<${o.k}>${esc(o.w.join(' '))}</${o.k}>` : esc(o.w.join(' '))).join(' ');
}
const who = by => by.length === 2 ? 'both checks' : 'one check';
const NEWOPT = '\u0001', YN = {TRUE: 'Yes', FALSE: 'No', Yes: 'Yes', No: 'No', Partly: 'Partly'}, say = v => YN[v] || v;
/* every value is a form control you can change where it stands */
function control(c, v, name) {
  const opt = D.options[c], multi = D.multi[c], list = opt || multi, al = `aria-label="${esc(name)}"`;
  if (cur.edit === c && multi) { const on = v.split(';').map(x => x.trim()).filter(Boolean); return `<div class="edit" data-ed="${c}"><div class="chips">${multi.map(o => `<button data-tog="${esc(o)}" class="${on.includes(o) ? 'on' : ''}" aria-pressed="${on.includes(o)}">${esc(o)}</button>`).join('')}</div>
    <input type="text" value="${esc(on.filter(x => !multi.includes(x)).join('; '))}" placeholder="Anything else"><div class="go"><button class="primary" data-do="edsave">Done</button><button data-do="edcancel">Cancel</button></div></div>`; }
  if (opt && opt.every(o => YN[o]) && (opt.includes(v) || !v)) return `<div class="seg" role="group" ${al}>${opt.map(o => `<button data-set="${o}" class="${o === v ? 'on' : ''}" aria-pressed="${o === v}">${YN[o]}</button>`).join('')}</div>`;
  if (multi && v.includes(';')) return `<button class="txt" data-more="1" title="Click to change">${esc(v)}</button>`;
  if (list && cur.edit !== c) return `<select ${al}>${(list.includes(v) ? list : [v, ...list]).map(o => `<option value="${esc(o)}" ${o === v ? 'selected' : ''}>${esc(o || '(empty)')}</option>`).join('')}<option value="${NEWOPT}">${multi ? 'More than one, or other…' : 'Other…'}</option></select>`;
  return `<textarea rows="1" ${al} placeholder="(empty)" spellcheck="false">${esc(v)}</textarea>`;
}
const whyOf = (u, c) => { const w = u.why.filter(x => x.c === c); return w.length ? w : u.why.filter(x => !x.c || u.codes.length === 1); };
const whyHtml = w => `<div class="why">${w.map(x => `<p>${esc(x.t)}</p>`).join('')}</div>`;
function hints(u, c) {      // what the checks propose for this field, under its value
  if (u.new || cellDone(u, c) || S.rm[rowOf(u)]) return '';
  const ps = u.props[c] || [], ask = cellAsks(u, c), v = finalVal(u, c), w = whyOf(u, c);
  if (!ask && !ps.length) return '';
  if (!ask && !cur.more) return '<button class="link alt" data-do="more">Another option</button>';
  if (!ps.length) return `<div class="sug"><b>Look at this one closely.</b>${whyHtml(w)}</div>`;
  const first = openAsks(u).find(x => u.props[x]) === c && !removeOpen(u);
  return `<div class="sug ${ask ? '' : 'mild'}">${ps.map((p, i) => `<div class="s1"><span><span class="soft">${ask ? 'Suggested' : 'Another option'}${p.by.length === 2 ? ' by both checks' : ''}${p.maybe ? ', not certain' : ''}:</span> ${p.v ? diff(say(v), say(p.v)) : '<i>leave empty</i>'}</span><button data-use="${i}">Use</button></div>`).join('')}
    ${w.length ? cur.why ? whyHtml(w) + '<button class="link alt" data-do="why">Hide reason</button>' : '<button class="link alt" data-do="why">Why?</button>' : ''}</div>`;
}
function fieldHtml(u, c, m) {      // one line of the form: name, value, tick
  const v = m ? m.v : u.new ? newVals(u)[c] || '' : finalVal(u, c), name = c === 'L3' ? 'Type' : c === 'L5' && u ? (u.new ? 'New' : String(u.no)) : NAMES[c] || label(u), gone = u && (S.rm[rowOf(u)] || u.new && state(u) === 'skip');
  const done = u && !u.new && cellDone(u, c), single = u && u.codes.length === 1, here = single && u.key === cur.key, unsure = single && S.park[uid(u)], was = u && !u.new && cellOf(u, c) in S.val;
  return `<div class="f ${here ? 'cur' : ''} ${done ? 'done' : ''} ${gone ? 'gone' : ''} ${u && !u.new && !done && cellAsks(u, c) ? 'amber' : ''}" data-f="${c}" ${m ? `data-m="${m.j}"` : `data-u="${esc(u.key)}"`}>
    ${D.rules[c] && u ? `<button class="k" data-rule="${c}" title="Show the codebook rule">${esc(name)}</button>` : `<span class="k">${esc(name)}</span>`}
    <div class="c">${control(c, v, name)}${was ? `<button class="link alt" data-back="1" title="It was: ${esc(sheetVal(u, c) || 'empty')}">Changed. Put back</button>` : ''}
      ${single && u.new ? `<div class="sug"><b>${state(u) === 'done' ? 'Will be added' : state(u) === 'skip' ? 'Left out' : 'Found in the paper, not in your sheet'}</b></div>` : ''}${single && u.remove && removeOpen(u) ? `<div class="sug"><b>Suggested: remove this point</b>${whyHtml(whyOf(u, c))}</div>` : ''}${single && S.rm[rowOf(u)] && !u.new ? '<div class="sug mild">Will be removed</div>' : ''}
      ${u && !(single && removeOpen(u)) ? hints(u, c) : ''}${cur.rule === c && (!single || here) && u ? `<div class="rule">${esc(D.rules[c])}</div>` : ''}${single && S.note[uid(u)] ? `<div class="small soft">Note: ${esc(S.note[uid(u)])}</div>` : ''}</div>
    ${m || u.new || gone ? '<span></span>' : `<button class="tick ${done ? 'on' : unsure ? 'uns' : ''}" data-tick="1" title="${done ? 'Checked. Click to undo' : 'This is right'}" aria-label="${esc(name)}: ${done ? 'checked' : 'mark as right'}">${unsure && !done ? '?' : '✓'}</button>`}</div>`;
}
function variableHtml(u, us) {
  const i = us.indexOf(u), s = state(u), msg = u.new ? {done: 'Will be added to your sheet', skip: 'Left out'}[s] || 'Found in the paper, not in your sheet' : s === 'gone' ? 'Will be removed' : removeOpen(u) ? 'Suggested: remove this row' : s === 'unsure' ? 'Marked not sure' : '';
  return `<div class="vnav"><button data-step="-1" aria-label="Previous variable" ${i ? '' : 'disabled'}>‹</button><span>Variable ${i + 1} of ${us.length}</span><button data-step="1" aria-label="Next variable" ${i < us.length - 1 ? '' : 'disabled'}>›</button></div>
    <div class="form ${s === 'gone' || s === 'skip' ? 'gone' : ''}">${msg ? `<div class="banner">${msg}${(u.new || u.remove) && u.why.length && !FIN.has(s) ? cur.why ? whyHtml(u.why) : ' <button class="link alt" data-do="why">Why?</button>' : ''}</div>` : ''}${u.codes.map(c => fieldHtml(u, c)).join('')}${S.note[uid(u)] ? `<div class="small soft" style="padding:8px 14px">Note: ${esc(S.note[uid(u)])}</div>` : ''}</div>
    <div class="pills">${us.map(x => { const t = state(x); return `<button data-key="${esc(x.key)}" class="${FIN.has(t) ? 'done' : t} ${x === u ? 'on' : ''}" title="${{ask: 'Has a suggestion', unsure: 'Not sure', check: 'To check'}[t] || 'Checked'}">${FIN.has(t) ? '✓ ' : t === 'unsure' ? '? ' : ''}${esc(label(x).length > 34 ? label(x).slice(0, 32) + '…' : label(x))}</button>`; }).join('')}</div>`;
}
function manualHtml() {
  const k = cur.pid + '|' + cur.sec, l = S.manual[k] || [], codes = cur.sec === 'Indicators' ? VAR : ['L3', 'L5'];
  if (cur.sec === 'Overview' || cur.only) return '';
  return l.map((m, j) => `<div class="ghead"><h3>Added by you</h3><button class="link small" data-mdel="${j}">Delete</button></div><div class="form">${codes.map(c => fieldHtml(null, c, {j, v: m[c] || ''})).join('')}</div>`).join('') +
    `<div class="add"><button data-do="addrow">+ Add ${cur.sec === 'Indicators' ? 'a variable' : 'a point'} that was missed</button></div>`;
}
function group(title, us) {
  if (!us.length) return ''; const open = us.filter(u => state(u) === 'check');
  return `<div class="ghead"><h3>${title}</h3>${open.length > 1 ? `<button class="small" data-group="${esc(open.map(u => u.key).join('§'))}">${open.length === us.length ? 'All correct' : 'Rest correct'} ✓</button>` : ''}</div><div class="form ${us[0].sec === 'Limitations' ? 'wide' : ''}">${us.map(u => fieldHtml(u, u.codes[0])).join('')}</div>`;
}
function drawList(scroll) {
  const box = $('#list'), at = box.scrollTop, us = cards(); let h = '';
  if (cur.done) { box.innerHTML = finishHtml(); return; }
  if (!us.length) h = `<div class="finish"><p>Nothing is suggested in ${cur.sec}.</p><button data-do="showall">Show everything</button></div>`;
  else if (cur.sec === 'Indicators') h = curUnit() ? variableHtml(curUnit(), us) : '';
  else if (cur.sec === 'Overview') h = GROUPS.map(([t, cs]) => group(t, us.filter(u => cs.includes(u.codes[0])))).join('');
  else h = group('Limitations', us.filter(u => u.type === 'Limitation')) + group('Future research', us.filter(u => u.type !== 'Limitation'));
  box.innerHTML = h + manualHtml(); grow(); box.scrollTop = cur.sec === 'Indicators' && scroll ? 0 : at;
  const c = box.querySelector('.f.cur'); if (c && scroll) { const t = c.offsetTop - box.offsetTop, b = t + c.offsetHeight; if (t < box.scrollTop + 40 || b > box.scrollTop + box.clientHeight - 90) box.scrollTop = Math.max(0, t - box.clientHeight / 3); }
}
function grow(el) { (el ? [el] : $$('#list textarea')).forEach(t => { t.style.height = 'auto'; t.style.height = t.scrollHeight + 2 + 'px'; }); }
function drawBar() {
  const u = curUnit(), b = $('#bar');
  if (cur.done || !u) { const nx = nextPaper(); b.innerHTML = `<div class="two">${nx ? `<button class="main primary" data-do="nextleft">Next paper <kbd>Enter</kbd></button>` : '<button class="main primary" data-do="export">Export Excel</button>'}</div><div class="links"><button class="link" data-do="undo">Undo</button></div>`; return; }
  const s = state(u), k = suggested(u), many = u.codes.length > 1, n = k === 'use' ? openAsks(u).filter(c => u.props[c]).length : 0;
  const main = FIN.has(s) ? 'Next' : k === 'new' ? 'Leave out' : k === 'remove' ? 'Keep it' : k ? 'Keep mine' : many ? u.codes.some(c => cellDone(u, c)) ? 'Rest is correct' : 'All correct' : 'Correct';
  b.innerHTML = `<div class="two">${k ? `<button class="main sugb" data-do="take">${k === 'new' ? 'Add it' : k === 'remove' ? 'Remove it' : n > 1 ? 'Use suggestions' : 'Use suggestion'} <kbd>S</kbd></button>` : ''}<button class="main primary" data-do="keep">${main} <kbd>Enter</kbd></button></div>
    ${cur.note ? `<textarea id="note" rows="2" placeholder="Note to yourself">${esc(S.note[uid(u)] || '')}</textarea>` : ''}
    <div class="links">${s === 'gone' || u.new && FIN.has(s) ? '<button class="link" data-do="reopen">Change my answer</button>' : `<button class="link" data-do="park">${s === 'unsure' ? 'No longer unsure' : 'Not sure'}</button>`}<button class="link" data-do="note">${S.note[uid(u)] ? 'Edit note' : 'Add note'}</button>${!u.new && u.sec !== 'Overview' && s !== 'gone' && k !== 'remove' ? `<button class="link" data-do="remove">Remove</button>` : ''}<span class="grow"></span><button class="link" data-do="undo">Undo</button></div>`;
}
function changesOf(pid) {
  const out = [];
  for (const u of D.units[pid]) {
    if (u.new) { if (state(u) === 'done') out.push([u, 'Added', Object.values(newVals(u)).filter(Boolean).slice(0, 2).join(': ')]); continue; }
    if (S.rm[rowOf(u)]) { out.push([u, 'Removed', u.sec === 'Indicators' ? '' : finalVal(u, 'L5')]); continue; }
    for (const c of u.codes) if (cellOf(u, c) in S.val) out.push([u, u.codes.length > 1 ? NAMES[c] : 'Changed', `${say(sheetVal(u, c)) || 'empty'} → ${say(finalVal(u, c)) || 'empty'}`]);
  }
  return out;
}
function finishHtml() {
  const us = D.units[cur.pid], n = stats(us), ch = changesOf(cur.pid), un = us.filter(u => state(u) === 'unsure'), go = u => `data-goto="${esc(u.sec + '§' + u.key)}"`;
  let h = `<div class="finish"><h2>${n.ask + n.check ? cur.only ? 'No more suggestions in this paper' : 'Not finished yet' : `Paper ${cur.pid} is done`}</h2>`;
  if (n.ask + n.check) h += `<p>${plural(n.ask + n.check, 'item')} still to look at.</p><p><button data-do="showall">Go through them</button></p>`;
  if (un.length) h += `<b>Not sure (${un.length})</b><ul>${un.map(u => `<li><button class="link" ${go(u)}>${esc(label(u))}</button>${S.note[uid(u)] ? ': ' + esc(S.note[uid(u)]) : ''}</li>`).join('')}</ul>`;
  h += `<b>${ch.length ? 'What will change in your sheet (' + ch.length + ')' : 'Nothing changes in your sheet for this paper.'}</b>${ch.length ? `<ul>${ch.map(([u, a, t]) => `<li><button class="link" ${go(u)}>${esc(label(u))}</button> ${esc(a)}${t ? ': ' + esc(t.slice(0, 220)) : ''}</li>`).join('')}</ul>` : '<br><br>'}`;
  return h + '</div>';
}

/* ---------- the paper ---------- */
const PDF = {
  have: new Set(), lib: null, doc: null, pid: null, pages: [], labels: null, offset: null, ready: false, zoom: 1, done: {}, cache: {}, seq: 0, find: null,
  async init() {
    const url = (t, b) => URL.createObjectURL(new Blob([b ? Uint8Array.from(atob(t), c => c.charCodeAt(0)) : t], {type: 'text/javascript'}));
    try { this.have = new Set((await this.tx('readonly', s => s.getAllKeys())).map(Number).filter(p => P[p])); } catch (e) { console.warn(e); }
    render();
    this.lib = await import(url($('#pdfjs').textContent));
    this.lib.GlobalWorkerOptions.workerSrc = url($('#pdfworker').textContent.trim(), true);
    if (cur.pid != null) this.show(cur.pid).then(showEvidence);
  },
  mem: {},      // used when the browser refuses to store files
  db() { return this._db || (this._db = new Promise((ok, no) => { const r = indexedDB.open('triage-pdfs', 1); r.onupgradeneeded = () => r.result.createObjectStore('pdf'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); })); },
  async tx(mode, fn) { const db = await this.db(); return new Promise((ok, no) => { const q = fn(db.transaction('pdf', mode).objectStore('pdf')); q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); }); },
  async get(pid) { if (this.mem[pid]) return this.mem[pid]; for (const k of [pid, String(pid)]) { const b = await this.tx('readonly', s => s.get(k)).catch(() => null); if (b) return b; } return null; },
  async put(pid, buf) { try { await this.tx('readwrite', s => s.put(buf, pid)); } catch (e) { this.mem[pid] = buf; } this.have.add(pid); delete this.cache[pid]; if (this.pid === pid) this.pid = null; },
  /* which paper is this file? its number in the file name, else the DOI or title it prints */
  async identify(name, buf) {
    const m = name.match(/^paper[_ -]?0*(\d{1,2})\.pdf$/i); if (m && P[+m[1]]) return [+m[1], 'file name'];
    let head = ''; const K = Locate.key, base = K(name.replace(/\.pdf$/i, ''));
    try { const doc = await this.lib.getDocument({data: buf.slice(0)}).promise; for (let i = 1; i <= Math.min(2, doc.numPages); i++) head += (await (await doc.getPage(i)).getTextContent()).items.map(x => x.str || '').join(' ') + ' '; doc.destroy(); } catch (e) { return [null, 'could not be read']; }
    const H = K(head), one = f => { const h = PIDS.filter(f); return h.length === 1 ? h[0] : null; };
    const start = p => K(P[p].title).slice(0, 45);
    let p = one(q => start(q).length > 20 && base.includes(start(q).slice(0, 40))); if (p) return [p, 'title in the file name'];
    p = one(q => { const d = K((P[q].doi || '').replace(/^https?:\/\/doi\.org\//, '')); return d.length > 8 && K(head.slice(0, 9000)).includes(d); }); if (p) return [p, 'DOI'];
    p = one(q => start(q).length > 20 && H.includes(start(q))); if (p) return [p, 'title'];
    return [null, ''];
  },
  async add(list, only) {
    const files = [...list].filter(f => /\.pdf$/i.test(f.name)); if (!files.length) return toast('No PDF files in there');
    if (!this.lib) return toast('The PDF reader is still starting. Try again in a second.');
    const rep = [];
    for (const [i, f] of files.entries()) { toast(`Reading ${i + 1} of ${files.length}…`, 60000); const buf = await f.arrayBuffer(), [pid, how] = only ? [only, 'chosen by you'] : await this.identify(f.name, buf); if (pid) await this.put(pid, buf); rep.push([f.name, pid, how]); }
    toast(plural(rep.filter(r => r[1]).length, 'PDF') + ' added');
    const bad = rep.filter(r => !r[1]), miss = PIDS.filter(p => !this.have.has(p));
    if (!only) modal(`<h2>${rep.length - bad.length} of ${plural(files.length, 'file')} matched to a paper</h2>${miss.length ? `<p>Still without a PDF: ${miss.join(', ')}.</p>` : '<p>Every paper has its PDF. You only do this once in this browser.</p>'}
      ${bad.length ? `<p><b>Not matched.</b> Open the paper, then use “Choose this paper’s PDF”.</p><table>${bad.map(r => `<tr><td>${esc(r[0])}</td><td>${esc(r[2])}</td></tr>`).join('')}</table>` : ''}
      <details><summary>See the matches</summary><table>${rep.filter(r => r[1]).map(r => `<tr><td>${esc(r[0])}</td><td>${r[1]}. ${esc(P[r[1]].ref)}</td><td class="soft">${esc(r[2])}</td></tr>`).join('')}</table></details><p><button class="primary" data-do="close">OK</button></p>`);
    render(); if (cur.pid != null) this.show(cur.pid).then(showEvidence);
  },
  async show(pid) {
    if (this.pid === pid && (this.ready || !this.have.has(pid))) { this.bar(); return; }
    const seq = ++this.seq; this.pid = pid; this.ready = false; this.pages = []; this.labels = null; this.offset = null; this.done = {}; this.find = null; $('#warn').hidden = true; this.bar();
    const box = $('#pages'), say = h => { box.innerHTML = `<div class="holder">${h}</div>`; };
    if (!this.have.has(pid)) { this.pid = pid; return say(`<p><b>No PDF for this paper yet</b></p><button class="primary" data-do="one">Choose this paper’s PDF…</button><button data-do="folder">Choose a folder…</button><p class="small soft">You can still check values without it.</p>`); }
    if (!this.lib) { this.pid = null; return say('Starting the PDF reader…'); }
    say('Opening the paper…');
    try {
      const buf = await this.get(pid), doc = await this.lib.getDocument({data: buf.slice(0)}).promise; if (seq !== this.seq) return;
      if (this.doc) this.doc.destroy(); this.doc = doc; box.innerHTML = '';
      this.labels = await doc.getPageLabels().catch(() => null);
      const ps = await Promise.all(Array.from({length: doc.numPages}, (_, i) => doc.getPage(i + 1))); if (seq !== this.seq) return;
      this.src = ps; this.layout();
      const tc = await Promise.all(ps.map(p => p.getTextContent())); if (seq !== this.seq) return;
      this.pages = ps.map((p, i) => Locate.page(i + 1, tc[i], p.getViewport({scale: 1}), this.lib.Util)); this.tc = tc;
      this.learn(pid); this.ready = true; for (const n of Object.keys(this.done)) this.text(+n);
      if (cur.pid === pid) this.bar();
    } catch (e) { console.error(e); if (seq === this.seq) say(`<p><b>This PDF could not be opened</b></p><p class="small">${esc(e.message)}</p><button data-do="one">Choose another file…</button>`); }
  },
  /* printed page numbers: from the PDF's own labels, else from where the quotes with a page number were found */
  learn(pid) {
    const v = {}; let hit = 0, tot = 0, seen = new Set();
    for (const u of D.units[pid]) for (const e of u.ev) {
      if (!e.q || seen.has(e.q)) continue; seen.add(e.q); tot++;
      const r = Locate.quote(this.pages, e.q, null); if (!r) continue; hit++;
      const m = String(e.loc).match(/\bp{1,2}\.?\s*(\d+)/); if (m && !r.partial) { const o = +m[1] - r.page; v[o] = (v[o] || 0) + 1; }
    }
    const best = Object.entries(v).sort((a, b) => b[1] - a[1])[0]; if (best && best[1] >= 2) this.offset = +best[0];
    this.cache[pid] = {};
    if (tot > 5 && hit / tot < 0.3) { const w = $('#warn'); w.hidden = false; w.innerHTML = `Few of this paper’s quotes were found here (${hit} of ${tot}). Is this the right PDF, and does it contain selectable text? <button class="link" data-do="one">Choose another file…</button>`; }
  },
  label(n) { const l = this.labels && this.labels[n - 1]; return this.offset != null ? n + this.offset : l && /^\d+$/.test(l) ? l : String(n); },
  hint(loc) {
    const m = String(loc || '').match(/\bp{1,2}\.?\s*(\d+)/); if (!m) return null; const n = +m[1], N = this.pages.length;
    if (/PDF p/.test(loc) && n <= N) return n;
    if (this.offset != null && n - this.offset >= 1 && n - this.offset <= N) return n - this.offset;
    const i = this.labels ? this.labels.indexOf(String(n)) : -1; return i >= 0 ? i + 1 : n <= N ? n : null;
  },
  /* → {page, boxes, ...}, {page} when only the page is known, {none}, or null */
  locate(u, e) {
    if (!this.ready || this.pid !== u.pid) return null;
    const c = this.cache[u.pid], k = u.key + '§' + (e.row ? 'row' : e.q + e.loc); if (k in c) return c[k];
    let r;
    if (e.row) {
      const q = u.ev.find(x => x.q), t = u.table;
      r = Locate.tableRow(this.pages, {override: t ? {q: t.q || 'none', hint: this.hint(t.loc), note: t.note} : null, names: u.new ? [u.new.I5] : [...new Set([sheetVal(u, 'I5'), ...(u.props.I5 || []).map(p => p.v)])], quote: q && q.q, hint: q && this.hint(q.loc)});
    } else { const h = this.hint(e.loc); r = e.q ? Locate.quote(this.pages, e.q, h) : null; if (!r && h) r = {page: h}; }
    return c[k] = r;
  },
  layout() {
    const box = $('#pages'), w = Math.max(320, box.clientWidth - 40) * this.zoom; box.innerHTML = ''; this.done = {};
    if (this.io) this.io.disconnect();
    this.io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) this.paint(+e.target.dataset.n); }), {root: box, rootMargin: '700px'});
    this.src.forEach((p, i) => { const vp = p.getViewport({scale: 1}), d = document.createElement('div'); d.className = 'pg'; d.dataset.n = i + 1; d.style.width = w + 'px'; d.style.height = w * vp.height / vp.width + 'px'; box.append(d); this.io.observe(d); });
  },
  async paint(n) {
    if (this.done[n]) return; this.done[n] = 1; const d = $(`.pg[data-n="${n}"]`), p = this.src[n - 1]; if (!d) return;
    const s = d.clientWidth / p.getViewport({scale: 1}).width, r = Math.min(3, (window.devicePixelRatio || 1)), vp = p.getViewport({scale: s * r}), c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height;
    d.prepend(c); try { await p.render({canvasContext: c.getContext('2d'), viewport: vp}).promise; } catch (e) { console.warn(e); }
    this.text(n);
  },
  text(n) {     // selectable text over the page, so you can copy from it
    const d = $(`.pg[data-n="${n}"]`); if (!d || !this.ready || d.querySelector('.textLayer')) return;
    const p = this.src[n - 1], s = d.clientWidth / p.getViewport({scale: 1}).width, t = document.createElement('div'); t.className = 'textLayer'; t.style.setProperty('--scale-factor', s); t.style.setProperty('--total-scale-factor', s);
    const l = document.createElement('span'); l.className = 'pn'; l.textContent = 'p. ' + this.label(n); d.append(t, l);
    new this.lib.TextLayer({textContentSource: this.tc[n - 1], container: t, viewport: p.getViewport({scale: s})}).render().catch(() => {});
  },
  /* everything recorded for an item, found in the text: [{l, name, e}]; items without a page keep l null */
  items(u) {
    const out = []; let n = 0; if (!this.ready || this.pid !== u.pid) return out;
    if (u.sec === 'Indicators') { const l = this.locate(u, {row: true}); if (l && l.boxes) out.push({l, name: l.label}); }
    for (const e of u.ev) out.push({l: this.locate(u, e), e, name: 'Passage' + (u.ev.length > 1 ? ' ' + ++n : '')});
    if (!out.some(x => x.l && x.l.boxes)) {        // nothing marked yet: look for the value itself
      const v = u.sec === 'Overview' ? finalVal(u, u.codes[0]) : u.sec === 'Indicators' ? label(u) : '', c = this.cache[u.pid], k = 'value§' + v;
      if (v.length > 3 && !YN[v]) { if (!(k in c)) c[k] = Locate.quote(this.pages, v.split(';')[0], 1); if (c[k] && !c[k].partial) out.unshift({l: c[k], name: 'Found in text'}); }
    }
    return out;
  },
  mark(ls, i = 0) {       // mark all of them, and bring number i into view
    $$('.hl').forEach(h => h.remove()); const box = $('#pages');
    ls.forEach((l, j) => {
      const d = l && l.page && $(`.pg[data-n="${l.page}"]`); if (!d) return; const s = d.clientWidth / this.pages[l.page - 1].w;
      (l.boxes || []).forEach(b => { const h = document.createElement('div'); h.className = 'hl' + (l.row ? ' row-hl' : ''); Object.assign(h.style, {left: b[0] * s + 'px', top: b[1] * s + 'px', width: (b[2] - b[0]) * s + 'px', height: (b[3] - b[1]) * s + 'px'}); d.append(h); });
      if (j !== i) return;
      const b = l.boxes && l.boxes[0], y = d.offsetTop - box.offsetTop + (b ? b[1] * s : 0); box.scrollTop = Math.max(0, y - (b ? box.clientHeight * 0.3 : 10));
      if (b && d.clientWidth > box.clientWidth) box.scrollLeft = Math.max(0, b[0] * s - 60);
    });
  },
  setZoom(z) { this.zoom = Math.min(3, Math.max(0.6, z)); if (this.src && this.ready) { this.layout(); showEvidence(); } this.bar(); },
  bar() {
    const u = curUnit(), typing = document.activeElement && document.activeElement.id === 'find', f = this.find, q = $('#evq');
    const all = u && !cur.done ? this.items(u) : [], es = all.filter(x => x.l && x.l.page), at = es[cur.ev];
    const chips = f ? `<span class="small num">${f.hits.length ? `${f.i + 1} of ${f.hits.length}` : 'Not found'}</span>` : es.map((x, i) => `<button data-ev="${i}" class="${i === cur.ev ? 'on' : ''}">${esc(x.name)}, p. ${esc(this.label(x.l.page))}</button>`).join('');
    // when a passage cannot be marked, say what to look for
    const miss = !u || cur.done || f ? null : this.have.has(u.pid) && !this.ready ? null : at && at.l.boxes ? null : at ? at.e : u.ev[0] || {};
    q.hidden = !miss; if (miss) q.innerHTML = miss.q ? `Look for: “${esc(miss.q)}” ${esc(miss.loc || '')}` : miss.loc ? `Look at ${esc(miss.loc)}` : 'No passage was recorded for this one.';
    if (typing) { $('.chipsv').innerHTML = chips; return; }
    $('#pbar').innerHTML = `<div class="chipsv">${chips}</div><input id="find" type="search" placeholder="Find in paper" value="${esc(f ? f.t : '')}" aria-label="Find in paper"><button class="z" data-do="zout" aria-label="Smaller">−</button><button class="z" data-do="zin" aria-label="Larger">+</button>`;
  },
  search(t, d = 0) {
    if (!t.trim()) { this.find = null; showEvidence(); return; }
    if (!this.find || this.find.t !== t) this.find = {t, hits: Locate.all(this.pages, t), i: 0}; else this.find.i = (this.find.i + d + this.find.hits.length) % (this.find.hits.length || 1);
    this.mark([this.find.hits[this.find.i]]); this.bar();
  },
};
const evItems = () => { const u = curUnit(); return u && !cur.done ? PDF.items(u).filter(x => x.l && x.l.page) : []; };
function showEvidence() {
  if (!PDF.ready || PDF.pid !== cur.pid) return PDF.bar();
  PDF.find = null; const es = evItems(); if (cur.ev >= es.length) cur.ev = 0;
  if (!cur.ev) cur.ev = Math.max(0, es.findIndex(x => x.l.boxes)); PDF.mark(es.map(x => x.l), cur.ev); PDF.bar();
}
function cycleEvidence() { const n = evItems().length; if (n) { cur.ev = (cur.ev + 1) % n; PDF.find = null; PDF.mark(evItems().map(x => x.l), cur.ev); PDF.bar(); } }

/* ---------- editing ---------- */
const boxOf = el => el.closest('.f'), unitOf = b => b.dataset.u && BYKEY[cur.pid + '/' + b.dataset.u];
/* write a value; returns false when nothing changed */
function commit(b, v) {
  const c = b.dataset.f, u = unitOf(b);
  if (!u) { const m = S.manual[cur.pid + '|' + cur.sec][+b.dataset.m]; if (m[c] === v) return false; change(() => S.manual[cur.pid + '|' + cur.sec][+b.dataset.m][c] = v); return true; }
  if (u.new) { if ((newVals(u)[c] || '') === v) return false; change(() => { const a = S.add[uid(u)] = S.add[uid(u)] || {}; a.vals = {...(a.vals || {}), [c]: v}; }); return true; }
  if (finalVal(u, c) === v) return false; change(() => { setCell(u, c, v); if (removeOpen(u)) S.keep[rowOf(u)] = 1; }); return true;
}
function choose(b, v) {      // a value picked from a list or button: that field is done
  const u = unitOf(b), c = b.dataset.f; cur.edit = null;
  if (!commit(b, v) && u && !u.new && !cellDone(u, c)) change(() => setCell(u, c, v));
  if (u) cur.key = u.key; if (!u || u.new) return render(false); if (u.codes.length === 1) next(); else settle(u);
}
const textOf = t => t.value.trim().replace(/\s*\n\s*/g, ' ');
function edDone() { const e = $('#list .edit'); if (!e) return; const on = [...e.querySelectorAll('[data-tog].on')].map(x => x.dataset.tog); choose(boxOf(e), [...on, ...e.querySelector('input').value.split(';').map(x => x.trim()).filter(Boolean)].join('; ')); }
function openEdit(b, c) { cur.edit = c; const u = unitOf(b); if (u) cur.key = u.key; const sel = u ? `.f[data-u="${CSS.escape(u.key)}"][data-f=${c}]` : `.f[data-m="${b.dataset.m}"][data-f=${c}]`; render(false); const t = $(`#list ${sel} input, #list ${sel} textarea`); if (t) { t.focus(); if (t.select) t.select(); } }
/* moving into another line of the form by mouse or Tab, without redrawing what you are typing in */
function moveTo(b) { const u = unitOf(b); if (!u || u.key === cur.key || u.codes.length > 1) return; cur.key = u.key; cur.ev = 0; cur.note = false; S.last = {pid: cur.pid, sec: cur.sec, key: u.key}; save(); $$('#list .f').forEach(x => x.classList.toggle('cur', x === b)); drawBar(); showEvidence(); }

/* ---------- actions ---------- */
const DO = {
  home: goHome, export: () => exportXlsx().catch(e => { console.error(e); modal(`<h2>The export failed</h2><p>${esc(e.message)}</p><p><button data-do="close">Close</button></p>`); }),
  prevp: () => openPaper(PIDS[PIDS.indexOf(cur.pid) - 1]), nextp: () => openPaper(PIDS[PIDS.indexOf(cur.pid) + 1]), nextleft: () => { const p = nextPaper(); if (p) openPaper(p); },
  continue: b => { const l = S.last; if (l && l.pid === +b.dataset.pid) { const u = BYKEY[l.pid + '/' + l.key]; openPaper(l.pid, u && left(u) ? l.sec : undefined, u && left(u) ? l.key : undefined); } else openPaper(+b.dataset.pid); },
  menu: b => { const m = b.nextElementSibling; m.hidden = !m.hidden; b.setAttribute('aria-expanded', !m.hidden); }, pdfs: () => modal(`<h2>Add PDFs</h2><p>Files are recognised by their name, DOI or title, and stay on this computer.</p><p><button class="primary" data-do="folder">Choose folder…</button> <button data-do="files">Choose files…</button></p>`),
  folder: () => { closeModal(); $('#fDir').click(); }, files: () => { closeModal(); $('#fPdf').click(); }, one: () => $('#fOne').click(), wb: () => $('#fWb').click(),
  backup: () => download(new Blob([JSON.stringify(S)], {type: 'application/json'}), `check_progress_${stamp().slice(0, 8)}.json`), restore: () => $('#fProg').click(), help, close: closeModal,
  keep, take, next, undo: undoLast, park: parkUnit, remove: () => removeUnit(curUnit()), edsave: edDone, edcancel: () => { cur.edit = null; render(false); },
  why: t => { const b = boxOf(t); if (b) moveTo(b); cur.why = !cur.why; render(false); }, more: t => { moveTo(boxOf(t)); cur.more = true; render(false); }, note: () => { cur.note = !cur.note; render(false); if (cur.note) $('#note').focus(); }, reopen: () => reopen(curUnit()),
  only: () => { cur.only = !cur.only; toast(cur.only ? 'Showing only items with a suggestion' : 'Showing everything'); if (cur.pid == null) return render(); cur.done = false; const u = curUnit(); if (cur.only && !(u && state(u) === 'ask')) { cur.key = null; next(); } else if (!cur.key) DO.showall(); else render(); },
  showall: () => { cur.only = false; cur.done = false; const s = secsOf(cur.pid).find(x => unitsOf(cur.pid, x).some(left)) || cur.sec; cur.sec = s; openUnit((unitsOf(cur.pid, s).find(left) || unitsOf(cur.pid, s)[0]).key); },
  addrow: () => { const k = cur.pid + '|' + cur.sec; change(() => (S.manual[k] = S.manual[k] || []).push(cur.sec === 'Indicators' ? {I5: '', I3: '', I4: '', I6: '', I7: ''} : {L3: 'Limitation', L5: ''})); render(false); const e = $(`#list .f[data-m="${S.manual[k].length - 1}"] textarea`); if (e) { e.scrollIntoView({block: 'center'}); e.focus(); } },
  zin: () => PDF.setZoom(PDF.zoom * 1.2), zout: () => PDF.setZoom(PDF.zoom / 1.2),
};
document.addEventListener('click', e => {
  const t = e.target.closest('[data-do],[data-open],[data-sec],[data-use],[data-tick],[data-back],[data-more],[data-rule],[data-group],[data-step],[data-mdel],[data-ev],[data-set],[data-tog],[data-goto],button[data-key]');
  if (!e.target.closest('.menu')) $$('.menu>div').forEach(m => m.hidden = true);
  if (e.target.id === 'modal') return closeModal();
  if (!t) { const f = e.target.closest('#list .f'); if (f && !e.target.closest('select,textarea,input')) moveTo(f); return; }
  const d = t.dataset, b = t.closest('.f'), bu = b && unitOf(b);
  if (d.do) { if (t.closest('.menu>div')) t.closest('.menu>div').hidden = true; DO[d.do](t); }
  else if (d.open) openPaper(+d.open);
  else if (d.sec) { cur.sec = d.sec; cur.done = false; const us = unitsOf(cur.pid, d.sec); const u = us.find(wants) || us[0]; $('#list').scrollTop = 0; openUnit(u ? u.key : null); }
  else if (d.tick) tick(bu, b.dataset.f);
  else if (d.use !== undefined) choose(b, bu.props[b.dataset.f][+d.use].v);
  else if (d.back) { change(() => { delete S.val[cellOf(bu, b.dataset.f)]; delete S.ok[cellOf(bu, b.dataset.f)]; }); cur.key = bu.key; render(); showEvidence(); }
  else if (d.more) openEdit(b, b.dataset.f);
  else if (d.rule) { moveTo(b); cur.rule = cur.rule === d.rule ? null : d.rule; render(false); }
  else if (d.group) { const us = d.group.split('§').map(k => BYKEY[cur.pid + '/' + k]); change(() => us.forEach(tickAll)); toast(plural(us.length, 'field') + ' marked correct', 5000, true); const u = curUnit(); if (u && left(u)) render(false); else next(); }
  else if (d.step) step(+d.step);
  else if (d.mdel !== undefined) { change(() => S.manual[cur.pid + '|' + cur.sec].splice(+d.mdel, 1)); render(false); toast('Deleted', 5000, true); }
  else if (d.ev !== undefined) { cur.ev = +d.ev; PDF.find = null; PDF.mark(evItems().map(x => x.l), cur.ev); PDF.bar(); }
  else if (d.set !== undefined) choose(b, d.set);
  else if (d.tog !== undefined) { t.classList.toggle('on'); t.setAttribute('aria-pressed', t.classList.contains('on')); }
  else if (d.goto) { const [sec, key] = d.goto.split('§'); cur.only = false; cur.sec = sec; openUnit(key); }
  else if (d.key) openUnit(d.key);
});
document.addEventListener('change', e => {
  const b = e.target.closest && e.target.closest('#list .f'); if (!b || e.target.closest('.edit')) return;
  if (e.target.matches('select')) return e.target.value === NEWOPT ? openEdit(b, b.dataset.f) : choose(b, e.target.value);
  // typed text: save it without redrawing, so the click that ended the typing still lands
  if (commit(b, textOf(e.target))) { cur.edit = null; const u = unitOf(b); if (u && !u.new) { b.classList.add('done'); b.classList.remove('amber'); const k = b.querySelector('.tick'); if (k) { k.className = 'tick on'; k.textContent = '✓'; } } drawHead(); drawBar(); }
});
document.addEventListener('focusin', e => { const b = e.target.closest('#list .f'); if (b && e.target.matches('textarea,select,input')) moveTo(b); });
document.addEventListener('input', e => { if (e.target.matches('#list textarea')) grow(e.target); if (e.target.id === 'note') { const u = curUnit(); if (e.target.value.trim()) S.note[uid(u)] = e.target.value; else delete S.note[uid(u)]; save(); } if (e.target.id === 'find') PDF.search(e.target.value); });
document.addEventListener('keydown', e => {
  const t = e.target, typing = t.matches && t.matches('input:not([type=checkbox]),textarea,select');
  if (!$('#modal').hidden) { if (e.key === 'Escape') closeModal(); return; }
  if (e.key === 'Escape') { if (t.id === 'find') { t.value = ''; t.blur(); PDF.search(''); PDF.bar(); } else if (cur.edit) { cur.edit = null; render(false); } else if (t.id === 'note') DO.note(); else if (typing) { if (t.matches('#list textarea')) t.value = t.defaultValue; t.blur(); } return; }
  if (typing) { if (e.key === 'Enter' && !e.shiftKey) { if (t.id === 'find') { e.preventDefault(); PDF.search(t.value, 1); } else if (t.id === 'note') { e.preventDefault(); DO.note(); } else if (t.closest('.edit')) { e.preventDefault(); edDone(); }
      else if (t.matches('#list textarea')) { e.preventDefault(); const b = boxOf(t), u = unitOf(b), ch = commit(b, textOf(t)); t.defaultValue = t.value; cur.edit = null; t.blur(); if (!u) render(false); else if (u.codes.length === 1 && !u.new) { if (ch) settle(u); else keep(); } else render(false); }
      else if (t.matches('select')) { e.preventDefault(); t.blur(); keep(); } } return; }
  if (e.ctrlKey || e.metaKey) { if (e.key.toLowerCase() === 'z' && cur.pid != null) { e.preventDefault(); undoLast(); } if (e.key.toLowerCase() === 'f' && cur.pid != null) { e.preventDefault(); $('#find').focus(); $('#find').select(); } return; }
  if (e.altKey) return;
  if (cur.pid == null) { if (e.key === 'Enter' && t.dataset && t.dataset.open) openPaper(+t.dataset.open); return; }
  const k = e.key.toLowerCase(), go = f => { e.preventDefault(); f(); };
  if (k === 'enter') { if (t.matches('button,summary') && t.matches(':focus-visible')) return; return go(cur.done ? DO.nextleft : keep); }
  if (cur.done && k !== 'z') return;
  if (k === 's') go(take); else if (k === 'e') go(() => { const b = $('#list .f.cur') || $('#list .f'), t = b && b.querySelector('textarea,select,button.txt'); if (t) { if (t.matches('button')) t.click(); else t.focus(); } });
  else if (k === 'u') go(parkUnit); else if (k === 'n') go(DO.note); else if (k === 'z') go(undoLast); else if (k === '/') go(() => $('#find').focus());
  else if (k === 'arrowdown' || k === 'j') go(() => step(1)); else if (k === 'arrowup' || k === 'k') go(() => step(-1)); else if (k === ' ') go(cycleEvidence); else if (k === '?') go(help);
});
$('#fDir').onchange = $('#fPdf').onchange = e => { PDF.add(e.target.files); };
$('#fOne').onchange = e => { PDF.add(e.target.files, cur.pid); e.target.value = ''; };
let dragN = 0;
addEventListener('dragenter', e => { if ([...(e.dataTransfer || {}).types || []].includes('Files')) { dragN++; document.body.classList.add('drop'); } });
addEventListener('dragleave', () => { if (dragN && !--dragN) document.body.classList.remove('drop'); }); addEventListener('dragover', e => e.preventDefault());
addEventListener('drop', async e => {
  e.preventDefault(); dragN = 0; document.body.classList.remove('drop');
  const out = [], walk = async en => { if (en.isFile) out.push(await new Promise((r, j) => en.file(r, j))); else { const rd = en.createReader(); for (;;) { const l = await new Promise((r, j) => rd.readEntries(r, j)); if (!l.length) break; for (const x of l) await walk(x); } } };
  const ens = [...e.dataTransfer.items].map(i => i.webkitGetAsEntry && i.webkitGetAsEntry()).filter(Boolean); for (const en of ens) await walk(en);
  PDF.add(ens.length ? out : e.dataTransfer.files, out.length === 1 && cur.pid != null && !PDF.have.has(cur.pid) ? cur.pid : null);
});
$('#split').onpointerdown = e => { const m = v => { const w = Math.min(innerWidth - 380, Math.max(380, v.clientX)); $('#panel').style.width = w + 'px'; }; const up = () => { removeEventListener('pointermove', m); removeEventListener('pointerup', up); localStorage.setItem('triage-w', $('#panel').style.width); if (PDF.ready) { PDF.layout(); showEvidence(); } }; addEventListener('pointermove', m); addEventListener('pointerup', up); e.preventDefault(); };
if (localStorage.getItem('triage-w')) $('#panel').style.width = localStorage.getItem('triage-w');

/* ---------- export ---------- */
let WB_B64 = $('#wb64').textContent.trim(), WB_NAME = 'organised_extraction.xlsx';
const unb64 = b => Uint8Array.from(atob(b), c => c.charCodeAt(0)).buffer;
const stamp = () => new Date().toISOString().slice(0, 16).replace(/[-:T]/g, '');
$('#fWb').onchange = async e => { const f = e.target.files[0]; if (!f) return; const b = new Uint8Array(await f.arrayBuffer()); let s = ''; for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode(...b.subarray(i, i + 32768)); WB_B64 = btoa(s); WB_NAME = f.name; toast('Export will now go into ' + f.name); e.target.value = ''; };
$('#fProg').onchange = async e => { const f = e.target.files[0]; if (!f) return; try { const o = JSON.parse(await f.text()); if (!o || !(o.ok || o.dec)) throw 0; change(() => S = adopt(o)); goHome(); toast('Backup restored'); } catch (err) { modal('<h2>That is not a progress file</h2><p>Choose a file named check_progress_… or triage_progress_….</p><p><button data-do="close">Close</button></p>'); } e.target.value = ''; };
function collect() {          // {sheet: {edits, removes, adds, greens}}
  const out = {}, get = s => out[s] = out[s] || {edits: [], removes: [], adds: [], greens: []}, split = k => { const p = k.split('|'); return {sheet: p[0], pid: +p[1], row: +p[2], code: p[3]}; };
  const orig = (x, c) => { const r = (rowsOf[x.sheet + '|' + x.pid] || [])[x.row]; return r ? r.vals[col(x.sheet, c)] : ''; };
  for (const [k, v] of Object.entries(S.val)) { const x = split(k); if (!S.rm[`${x.sheet}|${x.pid}|${x.row}`]) get(x.sheet).edits.push({...x, from: orig(x, x.code), to: v}); }
  for (const k of Object.keys(S.rm)) { const x = split(k), kc = x.sheet.startsWith('Lim') ? 'L5' : 'I5'; get(x.sheet).removes.push({...x, kc, expect: orig(x, kc)}); }
  for (const u of Object.values(BYKEY)) {
    if (u.new) { if ((S.add[uid(u)] || {}).c === 'add') get(u.sheet).adds.push({pid: u.pid, values: newVals(u), src: who(u.by)}); continue; }
    if (S.rm[rowOf(u)] || S.park[uid(u)]) continue;
    if (u.sec !== 'Overview' && u.codes.every(c => cellDone(u, c))) get(u.sheet).greens.push({pid: u.pid, row: u.row, code: '*'}); else u.codes.filter(c => S.ok[cellOf(u, c)]).forEach(c => get(u.sheet).greens.push({pid: u.pid, row: u.row, code: c}));
  }
  for (const [k, l] of Object.entries(S.manual)) { const [pid, sec] = k.split('|'); l.forEach(m => { if (m.I5 || m.L5) get(`${sec} (${P[pid].group})`).adds.push({pid: +pid, values: m, src: 'added by you'}); }); }
  return out;
}
async function exportXlsx() {
  toast('Writing the workbook…', 20000);
  const ch = collect(), wb = new ExcelJS.Workbook(); await wb.xlsx.load(unb64(WB_B64));
  const log = [], bad = []; let nGreen = 0;
  const paint = cell => { cell.style = Object.assign(JSON.parse(JSON.stringify(cell.style || {})), {fill: {type: 'pattern', pattern: 'solid', fgColor: {argb: D.reviewedFill}}}); };   // ExcelJS shares style objects between cells
  const txt = v => v == null ? '' : (typeof v === 'object' && v.richText ? v.richText.map(t => t.text).join('') : typeof v === 'object' && v.text !== undefined ? String(v.text) : typeof v === 'boolean' ? (v ? 'TRUE' : 'FALSE') : String(v)).trim();
  for (const [sheet, c] of Object.entries(ch)) {
    const ws = wb.getWorksheet(sheet); if (!ws) { bad.push(`There is no sheet called ${sheet}`); continue; }
    const codes = []; ws.getRow(1).eachCell({includeEmpty: true}, (cell, i) => codes[i] = String(cell.value || '').split(' ')[0]);
    const colOf = x => codes.indexOf(x), paperRows = pid => { const r = []; for (let i = 2; i <= ws.rowCount; i++) { const v = ws.getRow(i).getCell(1).value; if (v != null && Number(v) === pid) r.push(i); } return r; };
    for (const e of c.edits) {                                       // 1. values (rows still in their original order)
      const rn = paperRows(e.pid)[e.row], ci = colOf(e.code); if (!rn || ci < 1) { bad.push(`Paper ${e.pid}, ${e.code}: row not found in ${sheet}`); continue; }
      const cell = ws.getRow(rn).getCell(ci), now = txt(cell.value);
      if (now !== e.from) { bad.push(`Paper ${e.pid}, ${e.code}: the workbook now says “${now}” where “${e.from}” was expected, so it was left alone`); continue; }
      cell.style = JSON.parse(JSON.stringify(cell.style || {}));
      cell.value = (e.to === 'TRUE' || e.to === 'FALSE') && typeof cell.value === 'boolean' ? e.to === 'TRUE' : /^\d+$/.test(e.to) && typeof cell.value === 'number' ? Number(e.to) : e.to === '' ? null : e.to;
      log.push([sheet, e.pid, e.code, e.from, e.to]);
    }
    for (const g of c.greens) { const rn = paperRows(g.pid)[g.row]; if (!rn) continue; (g.code === '*' ? codes.map((_, i) => i).filter(i => i >= 2) : [colOf(g.code)].filter(i => i >= 2)).forEach(i => paint(ws.getRow(rn).getCell(i))); nGreen++; }   // 2. green
    const rem = c.removes.map(r => ({...r, rn: paperRows(r.pid)[r.row]})).filter(r => {   // 3. removed rows, bottom up
      const ok = r.rn && txt(ws.getRow(r.rn).getCell(colOf(r.kc)).value) === r.expect; if (!ok) bad.push(`Paper ${r.pid}: the row “${r.expect.slice(0, 60)}” was not where it was expected in ${sheet}, so it was not removed`); return ok; }).sort((a, b) => b.rn - a.rn);
    for (const r of rem) { ws.spliceRows(r.rn, 1); log.push([sheet, r.pid, 'row', r.expect, '(removed)']); }
    for (const a of c.adds) {                                        // 4. new rows, after the paper's last row of the same kind
      const rows = paperRows(a.pid), lim = sheet.startsWith('Lim'), same = lim ? rows.filter(r => txt(ws.getRow(r).getCell(colOf('L3')).value) === a.values.L3) : rows;
      const firstFR = lim && a.values.L3 === 'Limitation' && !same.length && rows.length;
      let after = firstFR ? rows[0] - 1 : (same.length ? same : rows).slice(-1)[0];
      if (!after) { after = 1; for (let i = 2; i <= ws.rowCount; i++) { const v = Number(ws.getRow(i).getCell(1).value); if (v && v < a.pid) after = i; } }
      const vals = []; vals[1] = a.pid; vals[2] = P[a.pid].ref; for (const [k, v] of Object.entries(a.values)) { const ci = colOf(k); if (ci > 0) vals[ci] = v; }
      if (lim) vals[colOf('L4')] = Math.max(0, ...same.map(r => Number(txt(ws.getRow(r).getCell(colOf('L4')).value)) || 0)) + 1;
      ws.insertRow(after + 1, vals, after > 1 ? 'i' : 'n'); for (let i = 2; i < codes.length; i++) paint(ws.getRow(after + 1).getCell(i));
      log.push([sheet, a.pid, 'new row', '', Object.values(a.values).filter(Boolean).join(' | ')]);
    }
  }
  const st = stamp(), buf = await wb.xlsx.writeBuffer(), name = `organised_extraction_${st}.xlsx`;
  download(new Blob([buf], {type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'}), name); $('#toast').hidden = true;
  const open = [...new Set([...Object.keys(S.park), ...Object.keys(S.note)])].map(k => BYKEY[k]).filter(Boolean).map(u => [u.sheet, u.pid, S.park[uid(u)] ? 'unsure' : 'note', label(u), S.note[uid(u)] || '']);
  const csv = [['Sheet', 'Paper', 'Column', 'From', 'To or note'], ...log, ...open].map(r => r.map(x => `"${String(x ?? '').replace(/"/g, '""')}"`).join(',')).join('\n');
  const n = stats(Object.values(BYKEY));
  modal(`<h2>Exported to ${esc(name)}</h2><p>${plural(log.length, 'change')} written, and everything you checked is green (${nGreen}). ${n.ask + n.check ? `${plural(n.ask + n.check, 'item')} not checked yet stay uncoloured.` : ''}</p>
    ${bad.length ? `<p style="color:var(--red)"><b>${plural(bad.length, 'change')} not applied</b></p><ul>${bad.map(b => `<li>${esc(b)}</li>`).join('')}</ul>` : ''}
    ${open.length ? `<p><b>Not sure, and notes</b></p><table>${open.map(r => `<tr><td>${r[1]}. ${esc(P[r[1]].ref)}</td><td>${esc(r[3])}</td><td>${r[2] === 'unsure' ? 'Unsure. ' : ''}${esc(r[4])}</td></tr>`).join('')}</table>` : ''}
    ${log.length ? `<details><summary>See the changes</summary><table><tr><th>Paper</th><th>Column</th><th>From</th><th>To</th></tr>${log.map(r => `<tr><td>${r[1]}</td><td>${esc(r[2])}</td><td>${esc(String(r[3]).slice(0, 160))}</td><td>${esc(String(r[4]).slice(0, 200))}</td></tr>`).join('')}</table></details>` : ''}
    <p><button class="primary" data-do="close">OK</button> <button id="csv">Download this list (CSV)</button></p>`);
  $('#csv').onclick = () => download(new Blob(['\ufeff' + csv], {type: 'text/csv'}), `changes_${st}.csv`);
}
function download(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1500); }

/* ---------- messages ---------- */
function modal(h) { $('#box').innerHTML = h; $('#modal').hidden = false; const b = $('#box .primary'); if (b) b.focus(); }
function closeModal() { $('#modal').hidden = true; }
function toast(t, ms = 2400, canUndo) { const el = $('#toast'); el.innerHTML = esc(t) + (canUndo ? '<button data-do="undo">Undo</button>' : ''); el.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => el.hidden = true, ms); }
function help() {
  modal(`<h2>How it works</h2>
  <ul><li>Each value in your sheet is a box you can change. The evidence for it is marked in the PDF.</li>
  <li>If it is right, press <kbd>Enter</kbd>. If not, click it, change it, and it is saved.</li>
  <li>Yellow means a check suggests something else. <kbd>S</kbd> uses the suggestion, <kbd>Enter</kbd> keeps yours.</li>
  <li>Click a field’s name to see its codebook rule.</li></ul>
  <p>The blue box in the PDF is the variable’s table row. It is found automatically, so now and then it marks the wrong row.</p>
  <table class="keys"><tr><td><kbd>Enter</kbd></td><td>Right as shown, go to the next</td></tr><tr><td><kbd>S</kbd></td><td>Use the suggestion</td></tr><tr><td><kbd>U</kbd></td><td>Not sure, leave it for later</td></tr><tr><td><kbd>Z</kbd></td><td>Undo</td></tr>
  <tr><td><kbd>Space</kbd></td><td>Next passage in the PDF</td></tr><tr><td><kbd>↑</kbd> <kbd>↓</kbd></td><td>Move without answering</td></tr><tr><td><kbd>E</kbd> <kbd>N</kbd> <kbd>/</kbd></td><td>Change the value, add a note, find in the paper</td></tr></table>
  <p><b>Export Excel</b> writes your answers into a copy of the workbook and colours everything you checked green. Progress is saved in this browser as you go. Save a backup from the menu before changing browser or computer.</p>
  <p class="small soft">Built ${esc(D.built)}.</p><p><button class="primary" data-do="close">OK</button></p>`);
}
function start() {
  if (countS(S) && S.wbHash !== D.wbHash) {
    modal(`<h2>This tool was built from a newer sheet</h2><p>This browser holds answers you gave against an earlier copy. If you exported them, they are already in the new sheet, in green. Keeping them could apply changes twice.</p>
      <p><button class="primary" id="fresh">Start from the new sheet</button> <button id="keepold">Keep my answers</button></p><p class="small soft">Starting from the new sheet first downloads a backup of your answers.</p>`);
    $('#fresh').onclick = () => { DO.backup(); S = blank(); save(); closeModal(); render(); }; $('#keepold').onclick = () => { S.wbHash = D.wbHash; save(); closeModal(); };
  } else if (carried) toast(`${carried} answers carried over from the previous version`, 6000);
  render();
}
start();
PDF.init().catch(e => { console.error(e); toast('The PDF reader could not start: ' + e.message, 8000); });
