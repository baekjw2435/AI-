/* ── 2강 장면: 보호막 ── */
const SHP = 'M50 3 L94 17 V57 C94 88 74 106 50 115 C26 106 6 88 6 57 V17 Z';
const LOCK = '<svg class="lk" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10V7a5 5 0 0 1 10 0v3" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><rect x="4" y="10" width="16" height="11" rx="2.5" fill="currentColor"/></svg>';
const OKI = '<svg class="lk" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const ro = syl => { const c = syl.charCodeAt(syl.length - 1) - 0xAC00; const j = c >= 0 && c < 11172 ? c % 28 : 0; return syl + (j && j !== 8 ? '으로' : '로'); };
const whoName = w => w === 'pres' ? '제시한 쪽' : '받은 쪽';
const whoCol = w => w === 'pres' ? C.pres : C.recv;

function msh(n, cls) {
  return `<span class="msh ${cls || ''}"><svg viewBox="0 0 100 118" aria-hidden="true"><path d="${SHP}" fill="url(#gsh${cls === 'x' ? 'x' : cls === 'r' ? 'r' : ''})" stroke="${cls === 'x' ? '#8d95a3' : '#8a6417'}" stroke-width="5"/></svg><b>${esc(n)}</b></span>`;
}
function shield(n, cx, cy, size, delay, cls, parent) {
  const w = size, h = Math.round(size * 1.18);
  const e = E('div', 'bshield ' + (cls || ''), `<svg viewBox="0 0 100 118" aria-hidden="true"><path d="${SHP}" fill="url(#gsh${cls === 'x' ? 'x' : cls === 'r' ? 'r' : ''})" stroke="${cls === 'x' ? '#8d95a3' : '#8a6417'}" stroke-width="3"/><path d="M50 12 L85 23 V57 C85 82 69 97 50 105 C31 97 15 82 15 57 V23 Z" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="2"/></svg><b style="font-size:${Math.round(size * (String(n).length > 2 ? .3 : .5))}px">${esc(n)}</b>`, parent);
  if (!parent) place(e, cx - w / 2, cy - h / 2, w, h); else { e.style.width = w + 'px'; e.style.height = h + 'px'; e.style.position = 'relative'; }
  A(e, POP, { delay: delay || 0, duration: 650 });
  return e;
}
function tiles(word, x, cy, size, delay, hiFirst, hiLast, parent) {
  const n = [...word].length, gap = 8;
  const box = E('div', 'abs', '', parent); place(box, x, cy - size / 2, n * size + (n - 1) * gap, size);
  [...word].forEach((ch, i) => {
    const t = E('div', 'tile' + (i === 0 && hiFirst ? ' first' : '') + (i === n - 1 && hiLast ? ' first' : ''), esc(ch), box);
    place(t, i * (size + gap), 0, size, size); t.style.fontSize = Math.round(size * .6) + 'px';
    A(t, FLIP, { delay: (delay || 0) + i * 60, duration: 520 });
  });
  return { box, w: n * size + (n - 1) * gap };
}

/* 수순 흐름: 음절 원 → 둔 단어(누가, 보호막 몇에서) → 음절 원 … */
function sdisc(d, parent, size) {
  const e = E('div', 'sd ' + vcls(d.v || 'n') + (d.tag ? ' tagged' : ''), `<span style="font-size:${Math.round(size * .5)}px">${esc(d.d)}</span>`, parent);
  e.style.width = e.style.height = size + 'px';
  if (d.cap) { const c = E('div', 'sdcap', esc(d.cap), e); if (d.capc) c.style.color = d.capc; }
  if (d.tag) { const t = E('div', 'sdtag', esc(d.tag), e); }
  return e;
}
function mcard(m, parent, fs) {
  const box = E('div', 'mv', '', parent);
  const who = E('div', 'mwho', esc(whoName(m.who)), box); who.style.background = whoCol(m.who);
  const st = m.st || '';
  const ch = E('div', 'mchip ' + st, msh(m.sh, st === 'blocked' ? 'x' : '') + `<span class="mw">${esc(m.m)}</span>` + (st === 'blocked' ? LOCK : ''), box);
  ch.style.borderColor = st === 'blocked' ? '#b9c0cc' : st === 'win' ? C.win : st === 'lose' ? C.lose : whoCol(m.who);
  ch.style.fontSize = fs + 'px';
  if (m.tag) { const t = E('div', 'mtag', esc(m.tag), box); }
  if (m.note) { const n = E('div', 'mnote ' + st, esc(m.note), box); }
  return box;
}
function seqWidth(items, fs, ds) {
  let w = 0;
  items.forEach(it => { w += it.d != null ? ds : Math.max(60 + [...it.m].length * fs * 1.02 + 46, it.note ? [...it.note].length * 22 : 0); });
  return w + (items.length - 1) * 74;
}
function stageXY(el) {
  const sr = stage.getBoundingClientRect(), k = sr.width / 1920, r = el.getBoundingClientRect();
  return [(r.left + r.width / 2 - sr.left) / k, (r.top + r.height / 2 - sr.top) / k];
}
function comet(els, delay) {
  if (RM || els.length < 2) return;
  at(delay, () => {
    const pts = els.map(stageXY);
    const dot = E('div', 'comet'); place(dot, -14, -14, 28, 28);
    const fr = pts.map(([x, y], i) => ({ transform: `translate(${x}px,${y}px)`, opacity: i === 0 ? 0 : 1, offset: i / (pts.length - 1) }));
    fr[fr.length - 1].opacity = 0;
    dot.animate(fr, { duration: 380 * pts.length, easing: 'ease-in-out', fill: 'both' });
  });
}
const SEQ_SIZES = [[60, 220], [54, 200], [48, 180], [44, 164], [40, 150], [36, 136], [32, 124], [28, 112]];
function buildSeq(items, y, d0, sizes, h) {
  let fs = 40, ds = 150;
  for (const [f, d] of sizes || SEQ_SIZES) { fs = f; ds = d; if (seqWidth(items, f, d) <= 1720) break; }
  const row = E('div', 'row seqrow'); place(row, 80, y, 1760, h || null); if (h) row.style.alignContent = 'center';
  row.style.fontSize = fs + 'px';
  let k = 0; const els = [];
  items.forEach((it, i) => {
    if (i > 0) { const a = E('div', 'arr', '→', row); A(a, FADE, { delay: d0 + k * 360 - 120 }); }
    const e = it.d != null ? sdisc(it, row, ds) : mcard(it, row, fs);
    A(e, POP, { delay: d0 + k * 360, duration: 620 }); k++;
    els.push(it.d != null ? e : e.querySelector('.mchip'));
  });
  comet(els, d0 + k * 360 + 100);
  return d0 + k * 360;
}
R.seq = s => {
  if (s.title) { const t = label(s.title, 0, 128, 36, C.muted, 0); centerText(t, 960); }
  const tEnd = buildSeq(s.items, s.y || 170, 180, null, s.end || s.note ? 430 : 560);
  if (s.note) { const n = label(s.note, 0, s.noteY || 600, 34, s.notec || C.ink, tEnd); centerText(n, 960); }
  if (s.end) { const st = stamp(s.end.text, s.end.v, 0, s.endY || 660, tEnd + 250); centerText(st, 960); at(tEnd + 250, () => burst(960, (s.endY || 660) + 40, s.end.v === 'W' ? [C.win, C.gold, '#7fe0cd'] : s.end.v === 'L' ? [C.lose, '#ffb3b9', C.gold] : [C.gold, C.goldHi], 80, 10)); }
  else at(tEnd, () => burst(1500, 330, [C.gold, C.goldHi], 40, 7));
};
R.seqs = s => {
  const n = s.rows.length, gap = n === 2 ? 270 : 205, y0 = n === 2 ? 170 : 150;
  const sizes = n === 2 ? [[44, 160], [40, 148], [36, 132], [32, 120], [28, 104]] : [[34, 118], [30, 104], [28, 96], [26, 90]];
  let t = 150;
  s.rows.forEach((items, i) => {
    if (s.labels && s.labels[i]) { const l = E('div', 'pill tagg', esc(s.labels[i])); place(l, 70, y0 + i * gap - 4); A(l, LEFT, { delay: t }); }
    t = buildSeq(items, y0 + i * gap + (s.labels ? 40 : 0), t + 100, sizes);
  });
  if (s.end) { const st = stamp(s.end.text, s.end.v, 0, 690, t + 200); centerText(st, 960); }
};

/* 낼 수 있는 수 전부 */
R.all = s => {
  const cx = 300, cy = 420;
  const d = disc(s.syl, cx, cy, 240, s.v || 'n', '', 100);
  shield(s.sh, cx + 118, cy - 128, 92, 350);
  const p = E('div', 'pill', `${esc(whoName(s.who))} 차례`); p.style.background = whoCol(s.who); place(p, 0, cy + 160); centerText(p, cx); A(p, POP, { delay: 450 });
  const X = 600, W = 1240;
  const head = label(s.head, X, 150, 40, C.ink, 300);
  const grid = E('div', 'row allgrid'); place(grid, X, 222); grid.style.width = W + 'px';
  const ans = !!s.ans;
  const cnt = s.moves.length + (s.blocked || []).length;
  const fsz = ans ? (cnt <= 10 ? 34 : 30) : (cnt <= 16 ? 40 : cnt <= 32 ? 32 : cnt <= 60 ? 25 : 22);
  const order = [];
  (s.pick || []).forEach(w => { const m = s.moves.find(x => x[0] === w); if (m) order.push([m[0], m[1], 'pick']); });
  (s.blocked || []).forEach(b => order.push([b[0], b[1], 'blocked']));
  s.moves.forEach(m => { if (!(s.pick || []).includes(m[0])) order.push([m[0], m[1], '']); });
  const total = s.moves.length + (s.blocked || []).length;
  const limit = s.max || (ans ? 14 : 60);
  let shown = 0, rowW = 0, rows = 1;
  const rowH = fsz * 1.22 * (ans ? 2 : 1) + 26, maxRows = Math.max(1, Math.floor(420 / rowH));
  for (const [w, a, kind] of order) {
    if (shown >= limit) break;
    const ww = Math.max([...w].length * fsz * 1.02, ans && a ? ([...a].length + 2) * 18 : 0) + (kind === 'blocked' ? 44 : 0) + 44;
    if (rowW + ww > W) { rows++; rowW = 0; if (rows > maxRows) break; }
    rowW += ww + 12;
    const cls = kind === 'pick' ? 'g pick' : kind === 'blocked' ? 'lockchip' : (s.tone || 'l');
    const c = E('span', 'chip mc ' + cls, `<b>${esc(w)}${kind === 'blocked' ? LOCK : ''}</b>` + ((ans && a) || kind === 'blocked' ? `<i>${kind === 'blocked' ? esc(a) : '→ ' + esc(a)}</i>` : ''), grid);
    c.style.fontSize = fsz + 'px';
    A(c, POP, { delay: 500 + shown * (shown < 20 ? 55 : 15), duration: 420 });
    shown++;
  }
  if (shown < total) { const m = E('span', 'chip mc', `외 ${total - shown}가지`, grid); m.style.fontSize = fsz + 'px'; A(m, FADE, { delay: 500 + shown * 30 }); }
  const tEnd = 600 + Math.min(shown, 20) * 55 + Math.max(0, shown - 20) * 15;
  if (s.stamp) { const st = stamp(s.stamp, s.stampv || 'l', 1380, 640, tEnd + 200); at(tEnd + 200, () => burst(1560, 680, s.stampv === 'W' ? [C.win, C.gold] : [C.lose, '#ffb3b9', C.gold], 70, 9)); }
};

/* 끝 음절로 이을 단어 수 ↔ 보호막 */
R.limit = s => {
  const n = [...s.word].length, size = Math.min(92, Math.floor(760 / n) - 8);
  const tw = n * size + (n - 1) * 8, x0 = 600 - tw / 2 < 120 ? 120 : 600 - tw / 2;
  tiles(s.word, x0, 230, size, 100, false, true);
  const ex = x0 + tw;
  line(ex + 24, 230, 1040, 230, C.gold, 7, 100 + n * 60 + 200, 400, 'ahg');
  disc(s.end, 1130, 230, 150, 'n', '', 100 + n * 60 + 450);
  const big = h1(`${s.k}개`, 1240, 168, 110, 'grad', 100 + n * 60 + 700);
  const lab = label(`${ro(s.end)} 시작하는 단어`, 1246, 300, 30, C.muted, 100 + n * 60 + 800);
  // 보호막 0~12 눈금
  const y = 520, x1 = 300, step = 118, t0 = 1100 + n * 60;
  const tl = label('보호막', 120, y - 30, 34, C.ink, t0);
  for (let i = 0; i <= 12; i++) {
    const ok = i <= s.k, x = x1 + i * step;
    const cell = E('div', 'scell ' + (ok ? 'ok' : 'no')); place(cell, x - 52, y - 70, 104, 178);
    cell.innerHTML = msh(i, ok ? '' : 'x') + `<span class="sr">${ok ? OKI : LOCK}</span>`;
    A(cell, POP, { delay: t0 + 100 + i * 70, duration: 450 });
  }
  const t1 = t0 + 100 + 13 * 70 + 200;
  const okl = label(`${s.k} 이하 · 낼 수 있음`, x1 - 52, y + 126, 30, C.win, t1);
  if (s.k < 12) { const nol = label(`${s.k + 1} 이상 · 못 냄`, 0, y + 126, 30, C.lose, t1 + 150); nol.style.left = (x1 + 12 * step + 52) + 'px'; nol.style.translate = '-100% 0'; }
  if (s.sh != null) {
    const x = x1 + s.sh * step;
    const mk = E('div', 'marker'); place(mk, x - 90, y - 170, 180, 80); mk.innerHTML = `<span>지금 보호막 ${s.sh}</span>`;
    A(mk, [{ opacity: 0, transform: 'translateY(-60px)' }, { opacity: 1, transform: 'translateY(0)' }], { delay: t1 + 400, duration: 600, easing: 'cubic-bezier(.3,1.4,.5,1)' });
    const ok = s.sh <= s.k;
    const st = stamp(ok ? '낼 수 있음' : '못 냄', ok ? 'w' : 'l', 0, 712, t1 + 900); centerText(st, Math.min(1500, Math.max(420, x)));
    at(t1 + 900, () => burst(x, y, ok ? [C.win, C.gold] : [C.lose, '#ffb3b9'], 60, 9));
  }
};

/* 전체 사전에서 그 음절로 시작하는 단어 세기 */
R.count = s => {
  const cx = 420, cy = 400;
  disc(s.syl, cx, cy, 250, 'n', '', 100);
  const pos = s.words.map((w, i) => [760 + (i % 3) * 360, 190 + Math.floor(i / 3) * 96]);
  s.words.forEach((w, i) => {
    const c = E('div', 'chip g', esc(w)); c.style.fontSize = '30px'; place(c, pos[i][0], pos[i][1]);
    A(c, [{ opacity: 0, transform: 'translateX(-220px) scale(.6)' }, { opacity: 1, transform: 'none' }], { delay: 400 + i * 220, duration: 500, easing: 'cubic-bezier(.3,1.3,.5,1)' });
  });
  const cnt = h1('0', 0, 590, 120, 'grad', 300); centerText(cnt, cx);
  s.words.forEach((w, i) => at(400 + i * 220 + 200, () => { cnt.textContent = (i + 1) + '개'; }));
  if (s.dueum) {
    const t = 400 + s.words.length * 220 + 400;
    const cd = E('div', 'card'); place(cd, 760, 520, 1060, 190); A(cd, UP, { delay: t });
    const a = label('두음법칙도 함께 셉니다', 800, 545, 30, C.gold, t + 100);
    const b = label(s.dueum, 800, 605, 38, C.ink, t + 250);
  }
};

/* 보호막 1~12 승패표 */
function tableCells(s, y, size, delay, parent) {
  const step = 140, x0 = 960 - 5.5 * step;
  const out = [];
  for (let n = 1; n <= 12; n++) {
    const c = (s.cells || {})[n] || {};
    const x = x0 + (n - 1) * step;
    const hl = (s.hl || []).includes(n), dim = s.hl && s.hl.length && !hl && s.dimOthers;
    const sh = shield(n, x, y, size, delay + n * 70, c.r === 'W' ? '' : c.r === 'L' ? 'r' : 'x');
    if (dim) sh.style.opacity = .35;
    if (hl) { sh.classList.add('hl'); }
    const r = c.r === 'W' ? '승' : c.r === 'L' ? '패' : '?';
    const p = E('div', 'pill ' + (c.r === 'W' ? 'tagw' : c.r === 'L' ? 'tagl' : 'tag'), r); place(p, 0, y + size * .7); centerText(p, x);
    p.style.fontSize = '30px'; if (!c.r) p.style.background = '#9aa3b2'; if (dim) p.style.opacity = .35;
    A(p, POP, { delay: delay + 500 + n * 90, duration: 450 });
    if (s.keys && c.key) { const k = E('div', 'chip ' + (c.key === '죄칩' ? 'kc1' : 'kc2'), esc(c.key)); k.style.fontSize = '24px'; k.style.padding = '4px 12px'; place(k, 0, y + size * .7 + 62); centerText(k, x); A(k, POP, { delay: delay + 900 + n * 90 }); if (dim) k.style.opacity = .35; }
    out.push({ x, sh });
  }
  return out;
}
R.table = s => {
  if (s.title) { const t = h1(s.title, 0, 140, 60, '', 0); centerText(t, 960); }
  const cells = tableCells(s, 360, 104, 200);
  if (s.notes) {
    const nr = E('div', 'row'); place(nr, 0, 568); centerText(nr, 960); nr.style.gap = '16px'; nr.style.flexWrap = 'nowrap';
    s.notes.forEach((t, i) => { const c = E('span', 'chip ' + (s.noteCls || 'g'), esc(t), nr); c.style.fontSize = '28px'; A(c, POP, { delay: 1500 + i * 250 }); });
  }
  const lg = E('div', 'row'); place(lg, 0, s.notes ? 650 : 620); centerText(lg, 960); lg.style.gap = '20px';
  chip('초록 = 제시한 쪽 승', 'w', lg); chip('빨강 = 제시한 쪽 패', 'l', lg); A(lg, FADE, { delay: 1800 });
  if (s.hl && s.hl.length) at(1700, () => s.hl.forEach(n => burst(cells[n - 1].x, 360, [C.gold, C.goldHi], 30, 7)));
};
R.cell = s => {
  shield(s.label || s.n, 520, 380, 250, 100, s.r === 'W' ? '' : 'r');
  const st = stamp(s.r === 'W' ? '제시한 쪽 승' : '제시한 쪽 패', s.r === 'W' ? 'w' : 'l', 780, 300, 700);
  if (s.why) { const w = label(s.why, 800, 430, 38, C.ink, 1000); }
  at(700, () => burst(520, 380, s.r === 'W' ? [C.win, C.gold, C.goldHi] : [C.lose, '#ffb3b9', C.gold], 120, 12));
  tableCells({ cells: s.filled, hl: s.ns || [s.n] }, 660, 58, 900);
};

/* 두 보호막 비교 */
R.compare2 = s => {
  [[s.left, 140], [s.right, 1000]].forEach(([c, x], k) => {
    const cd = E('div', 'card'); place(cd, x, 160, 780, 560); cd.style.borderColor = c.v === 'W' ? C.win : C.lose; A(cd, k ? RIGHT : LEFT, { delay: k * 500 });
    shield(c.sh, x + 90, 250, 96, 200 + k * 500);
    const t = h1(c.title, x + 170, 210, 52, '', 300 + k * 500);
    c.lines.forEach((ln, i) => {
      const r = E('div', 'cline ' + (ln.ok === true ? 'ok' : ln.ok === false ? 'no' : ''), (ln.sh != null ? msh(ln.sh, ln.ok === false ? 'x' : '') : '') + `<span>${esc(ln.t)}</span>` + (ln.ok === true ? OKI : ln.ok === false ? LOCK : ''));
      place(r, x + 50, 330 + i * 78); A(r, LEFT, { delay: 600 + k * 500 + i * 220 });
    });
    const p = E('div', 'pill ' + (c.v === 'W' ? 'tagw' : 'tagl'), esc(c.res)); p.style.fontSize = '34px'; place(p, x + 50, 640); A(p, POP, { delay: 900 + k * 500 + c.lines.length * 220 });
  });
  const ar = label(s.mid || '보호막 +1', 0, 420, 30, C.gold, 400); centerText(ar, 960); ar.style.background = '#fff7e2'; ar.style.padding = '6px 14px'; ar.style.borderRadius = '999px'; ar.style.border = '3px solid ' + C.gold;
};

/* 받은 쪽이 낼 수 있는 96가지 */
R.fan = s => {
  const cx = 300, cy = 420;
  disc(s.syl, cx, cy, 230, 'n', '', 100);
  shield(s.sh, cx + 112, cy - 124, 88, 300);
  const p = E('div', 'pill', `${esc(whoName(s.who || 'recv'))} 차례`); p.style.background = whoCol(s.who || 'recv'); place(p, 0, cy + 150); centerText(p, cx); A(p, POP, { delay: 400 });
  const X = 620, W = s.zone ? 700 : 1200;
  const head = label(s.head, X, 150, 40, C.ink, 300);
  const grid = E('div', 'row allgrid'); place(grid, X, 222); grid.style.width = W + 'px';
  const words = s.words.slice(0, s.max || 40);
  words.forEach((w, i) => {
    const cls = s.pick && s.pick === w ? 'g pick' : (s.tone || '');
    const c = E('span', 'chip mc ' + cls, `<b>${esc(w)}</b>`, grid); c.style.fontSize = '26px';
    A(c, POP, { delay: 450 + i * 22, duration: 380 });
  });
  const more = (s.total || s.words.length) - words.length;
  if (more > 0) { const m = E('span', 'chip mc', `외 ${more}가지`, grid); m.style.fontSize = '26px'; A(m, FADE, { delay: 500 + words.length * 22 }); }
  const tEnd = 500 + words.length * 22;
  const gh = grid.offsetHeight, nl = Math.max(3, Math.min(9, Math.round(gh / 50)));
  for (let i = 0; i < nl; i++) { const yy = 236 + (gh - 28) * i / (nl - 1); curve(`M${cx + 120},${cy} C${cx + 220},${cy} ${X - 120},${yy} ${X - 18},${yy}`, '#c9ced8', 3, 300 + i * 40, 500); }
  if (s.zone) {
    const zx = 1380;
    const z = E('div', 'card zone'); place(z, zx, 190, 440, 440); A(z, RIGHT, { delay: tEnd + 100 });
    shield(0, zx + 220, 330, 150, tEnd + 300);
    const a = label('보호막 0', 0, 440, 46, C.ink, tEnd + 500); centerText(a, zx + 220); a.style.fontFamily = 'var(--display)';
    const b = label('한방 단어도 낼 수 있음', 0, 510, 30, C.gold, tEnd + 700); centerText(b, zx + 220);
    for (let i = 0; i < 5; i++) { const yy = 236 + (gh - 28) * i / 4; curve(`M${X + W + 10},${yy} C${zx - 60},${yy} ${zx - 90},410 ${zx - 10},410`, C.gold, 4, tEnd + 200 + i * 80, 500, 'ahg'); }
  }
  if (s.stamp) { stamp(s.stamp, 'l', 1380, 650, tEnd + 300); at(tEnd + 300, () => burst(1560, 690, [C.lose, '#ffb3b9', C.gold], 70, 9)); }
};

/* 보호막은 한 수마다 1씩 */
R.countdown = s => {
  const big = shield(12, 960, 300, 230, 100);
  const num = big.querySelector('b');
  const y = 600, x0 = 960 - 6 * 124;
  const cells = [];
  for (let i = 0; i <= 12; i++) {
    const n = 12 - i, x = x0 + i * 124;
    const c = E('div', 'scell dim'); place(c, x - 46, y - 56, 92, 150); c.innerHTML = msh(n, n === 0 ? 'x' : '');
    A(c, POP, { delay: 200 + i * 40, duration: 400 });
    cells.push(c);
  }
  for (let i = 0; i <= 12; i++) {
    at(900 + i * 300, () => {
      const n = 12 - i; num.textContent = n; cells[i].classList.remove('dim'); cells[i].classList.add('on');
      if (n === 0) { const pth = big.querySelector('path'); pth.setAttribute('fill', 'url(#gshx)'); pth.setAttribute('stroke', '#8d95a3'); big.classList.add('x'); }
      if (i < 12) { const d = E('div', 'pdot', '', cells[i]); d.style.background = i % 2 ? C.recv : C.pres; }
      A(big, [{ transform: 'scale(1.08)' }, { transform: 'scale(1)' }], { duration: 260 });
    });
  }
  const lg = E('div', 'row'); place(lg, 0, 760 - 40); centerText(lg, 960); lg.style.gap = '20px';
  const a = chip('제시한 쪽이 낸 단어', '', lg); a.style.borderColor = C.pres; a.style.color = C.pres;
  const b = chip('받은 쪽이 낸 단어', '', lg); b.style.borderColor = C.recv; b.style.color = C.recv; A(lg, FADE, { delay: 900 });
};

/* 보호막 12에서 기차 → 보호막 11에서 차… */
R.gichado = s => {
  const p1 = E('div', 'pill pres', '제시한 쪽'); place(p1, 300, 190); A(p1, POP, { delay: 100 });
  shield(12, 380, 380, 130, 200);
  tiles('기차', 480, 380, 120, 400, false, true);
  line(760, 380, 1060, 380, C.gold, 7, 900, 500, 'ahg');
  const p2 = E('div', 'pill recv', '받은 쪽'); place(p2, 1140, 190); A(p2, POP, { delay: 1100 });
  shield(11, 1220, 380, 130, 1200);
  const t = tiles('차', 1320, 380, 120, 1400, true, false);
  const q = E('div', 'tile ghost', '…'); place(q, 1448, 320, 120, 120); q.style.fontSize = '60px'; A(q, FADE, { delay: 1600 });
  const l = label('차로 시작하는 단어', 1320, 470, 32, C.muted, 1700);
  const m = label('한 수마다 보호막 1씩', 0, 600, 46, C.gold, 1900); centerText(m, 960); m.style.fontFamily = 'var(--display)';
};

/* 규칙: 이을 단어 수 ≥ 지금 보호막 */
R.gate = s => {
  const rows = [[260, 9, 7, true], [520, 9, 10, false]];
  const t = label('끝 음절로 이을 수 있는 단어 수', 230, 140, 32, C.muted, 0);
  const t2 = label('지금 보호막', 1060, 140, 32, C.muted, 0);
  rows.forEach(([y, k, n, ok], i) => {
    const d0 = 300 + i * 1500;
    const box = E('div', 'card gatebox'); place(box, 230, y - 70, 560, 140); A(box, LEFT, { delay: d0 });
    const kk = h1(`${k}개`, 270, y - 52, 84, 'grad', d0 + 150);
    const sy = label('이을 단어', 520, y - 22, 34, C.muted, d0 + 250);
    const op = h1(ok ? '≥' : '<', 0, y - 66, 110, '', d0 + 500); centerText(op, 920); op.style.color = ok ? C.win : C.lose; op.style.fontFamily = 'var(--body)'; op.style.fontWeight = '900';
    shield(n, 1130, y, 120, d0 + 700);
    line(1230, y, 1360, y, ok ? C.win : C.lose, 7, d0 + 900, 300, ok ? 'ahw' : 'ahl');
    const r = E('div', 'chip ' + (ok ? 'w' : 'l'), (ok ? OKI : LOCK) + `<b>${ok ? '낼 수 있음' : '못 냄'}</b>`); r.style.fontSize = '44px'; r.style.padding = '12px 30px'; place(r, 1380, y - 44); A(r, POP, { delay: d0 + 1100 });
    at(d0 + 1100, () => burst(1520, y, ok ? [C.win, C.gold] : [C.lose, '#ffb3b9'], 50, 8));
  });
};

/* 한방은 보호막 0에서만, 낼 단어가 없으면 패 */
R.nomove = s => {
  const cx = 480, cy = 400;
  disc(s.syl, cx, cy, 240, 'L', '', 100);
  shield(s.sh, cx + 116, cy - 126, 90, 300);
  const t = label(`${ro(s.syl)} 시작하는 단어`, 860, 200, 32, C.muted, 400);
  s.words.forEach(([w, why], i) => {
    const c = E('div', 'chip mc lockchip', `<b>${esc(w)}${LOCK}</b><i>${esc(why)}</i>`); c.style.fontSize = '60px'; c.style.padding = '14px 30px'; place(c, 860, 270 + i * 170); A(c, RIGHT, { delay: 600 + i * 200 });
  });
  const z = label('낼 수 있는 단어 0', 860, 330 + s.words.length * 170, 48, C.lose, 900 + s.words.length * 200);
  bolt(cx, 110, cx, 300, 1200 + s.words.length * 200);
  const st = stamp('패배', 'l', 0, 640, 1500 + s.words.length * 200); centerText(st, cx);
};

/* 보호막 0 = 평소의 게임 */
R.zero = s => {
  const sh = shield(0, 960, 330, 220, 100, 'x');
  A(sh, [{ opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(.4)' }], { delay: 1300, duration: 600, fill: 'forwards' });
  const syl = ['즈', '몬', '법', '을', '득', '죄', '쇄', '권', '첩'];
  syl.forEach((y, i) => {
    const a = -Math.PI / 2 + i * 2 * Math.PI / syl.length, x = 960 + Math.cos(a) * 330, yy = 360 + Math.sin(a) * 190;
    const e = disc(y, x, yy, 104, 'n', '', 1500 + i * 90); e.querySelector('.glyph').style.fontSize = '52px';
  });
  const t = h1('평소의 게임', 0, 300, 84, 'grad', 2000); centerText(t, 960);
  const b = label('1강에서 본 그대로', 0, 410, 36, C.muted, 2300); centerText(b, 960);
};

/* 보호막 3에서 ~죄 제시 = 받은 쪽은 보호막 2에서 죄 */
R.meaning = s => {
  const p1 = E('div', 'pill pres', '제시한 쪽'); place(p1, 230, 170); A(p1, POP, { delay: 100 });
  shield(s.sh, 300, 380, 140, 200);
  tiles('○○죄', 410, 380, 110, 400, false, true);
  line(790, 380, 1150, 380, C.gold, 7, 900, 500, 'ahg');
  const p2 = E('div', 'pill recv', '받은 쪽'); place(p2, 1180, 170); A(p2, POP, { delay: 1100 });
  shield(s.sh - 1, 1250, 380, 140, 1200);
  disc('죄', 1470, 380, 200, 'n', '', 1300);
  const a = label(`보호막 ${s.sh}에서 냄`, 0, 560, 38, C.pres, 1500); centerText(a, 560);
  const b = label(`보호막 ${s.sh - 1}에서 받음`, 0, 560, 38, C.recv, 1700); centerText(b, 1360);
};

/* 받은 쪽의 두 열쇠 */
R.keys = s => {
  const t = h1('받은 쪽의 두 단어', 0, 140, 60, '', 0); centerText(t, 960);
  [['죄칩', '칩', 560], ['죄의밑바닥', '닥', 1360]].forEach(([w, y, x], i) => {
    const c = E('div', 'chip keychip', `<b>${esc(w)}</b>`); c.style.fontSize = '72px'; place(c, 0, 300); centerText(c, x); A(c, POP, { delay: 400 + i * 500, duration: 700 });
    line(x, 420, x, 520, C.recv, 6, 800 + i * 500, 300, 'ah');
    disc(y, x, 610, 140, 'n', '', 1000 + i * 500);
    at(500 + i * 500, () => burst(x, 350, [C.recv, C.gold, '#9db5ff'], 60, 9));
  });
};

/* 1강 복습: 죄는 받으면 지는 음절 */
R.recap = s => {
  const tg = E('div', 'pill tagg', '1강 · 보호막 0'); place(tg, 0, 150); centerText(tg, 460); A(tg, POP, { delay: 100 });
  disc('죄', 460, 430, 300, 'L', '받으면 패', 200);
  const X = 860;
  const t = label(`죄를 받은 쪽이 낼 수 있는 루트 단어 ${s.words.length}가지`, X, 170, 34, C.ink, 500);
  const row = E('div', 'row'); place(row, X, 240); row.style.width = '960px';
  s.words.forEach((w, i) => { const c = chip(w, 'l', row); c.style.fontSize = '32px'; A(c, POP, { delay: 700 + i * 90 }); });
  stamp('모두 지는 수', 'l', 1180, 600, 900 + s.words.length * 90);
};

/* 보호막 1~12 */
R.shieldrow = s => {
  const t = h1('보호막 1부터 12까지', 0, 150, 64, 'grad', 0); centerText(t, 960);
  const step = 140, x0 = 960 - 5.5 * step;
  for (let n = 1; n <= 12; n++) {
    const x = x0 + (n - 1) * step;
    shield(n, x, 420, 110, 300 + n * 110, 'x');
    const q = label('?', 0, 520, 50, '#9aa3b2', 600 + n * 110); centerText(q, x); q.style.fontFamily = 'var(--display)';
  }
};

/* 이을 단어 수와 보호막: 막대 */
R.limits = s => {
  const x0 = 420, unit = 100, y0 = 180, gap = 96;
  const ax = label('보호막', x0 - 250, y0 - 44, 28, C.muted, 0);
  for (let i = 0; i <= 12; i++) { const t = label(String(i), 0, y0 - 40, 24, C.muted, 100); centerText(t, x0 + i * unit); t.style.fontFamily = 'var(--mono)'; }
  const bars = [];
  s.rows.forEach(([syl, k], i) => {
    const y = y0 + 10 + i * gap;
    const d = disc(syl, 300, y + 30, 76, 'n', '', 200 + i * 120); d.querySelector('.glyph').style.fontSize = '40px';
    const bar = E('div', 'kbar'); place(bar, x0, y + 6, Math.max(14, k * unit), 48); A(bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { delay: 400 + i * 120, duration: 700 });
    const kl = label(`${k}개`, x0 + Math.max(14, k * unit) + 16, y + 10, 32, C.ink, 700 + i * 120);
    bars.push([bar, k]);
  });
  const mk = E('div', 'vmark'); place(mk, x0 - 3, y0 - 6, 6, s.rows.length * gap + 20);
  const tag = E('div', 'pill tag', '보호막 12'); place(tag, x0 - 70, y0 + s.rows.length * gap + 26);
  const total = 3600;
  A(mk, [{ transform: `translateX(${12 * unit}px)` }, { transform: 'translateX(0)' }], { delay: 1400, duration: total, easing: 'linear', fill: 'both' });
  A(tag, [{ transform: `translateX(${12 * unit}px)` }, { transform: 'translateX(0)' }], { delay: 1400, duration: total, easing: 'linear', fill: 'both' });
  for (let n = 12; n >= 0; n--) at(1400 + (12 - n) * total / 12, () => { tag.textContent = '보호막 ' + n; bars.forEach(([b, k]) => b.classList.toggle('on', n <= k)); });
  const lg = label('막대 안에 들어오면 그 음절로 끝나는 단어를 낼 수 있습니다', 0, y0 + s.rows.length * gap + 110, 30, C.gold, 1200); centerText(lg, 960);
};

/* 다음 강·감사합니다(2강 문구) */
R.next2 = s => {
  const t = h1('다음 강', 0, 160, 110, 'grad', 0); centerText(t, 960);
  disc('?', 960, 470, 260, 'n', '', 300);
  [[-1], [1]].forEach(([k], i) => { const p = curve(`M${960 + k * 140},470 C${960 + k * 350},300 ${960 + k * 520},640 ${960 + k * 760},470`, C.gold, 6, 600 + i * 300, 900, null, null); at(600 + i * 300 + 900, () => p.setAttribute('marker-end', 'url(#ahg)')); });
  const sb = label('1강에서 지나가지 않은 음절', 0, 680, 54, C.ink, 1200); centerText(sb, 960);
};
