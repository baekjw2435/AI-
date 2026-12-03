/* ── 3강 장면: 템과 턴 ── */
/* 수 카드: 보호막 표시 없이(sh 없음), 누가 둔 수인지 글자 바꾸기(whoText) */
{
  const base = mcard;
  mcard = function (m, parent, fs) {
    const b = base(m, parent, fs);
    if (m.sh == null) { const s = b.querySelector('.mchip .msh'); if (s) s.remove(); }
    if (m.whoText) b.querySelector('.mwho').textContent = m.whoText;
    return b;
  };
}

/* 여러 줄 수순: 도장 위치를 따로 줄 수 있게(endPos = [가운데 x, y]) */
{
  const base = R.seqs;
  R.seqs = s => {
    base(s);
    if (s.end && s.endPos) { const st = [...main.querySelectorAll('.stamp')].pop(); st.style.left = s.endPos[0] + 'px'; st.style.top = s.endPos[1] + 'px'; }
  };
}

/* 낼 수 있는 수 전부: 아래에 설명 줄(foot, 문자열 또는 배열) */
{
  const base = R.all;
  R.all = s => {
    base(s);
    [].concat(s.foot || []).forEach((t, i) => { const f = label(t, 600, 690 + i * 42, 28, i ? C.muted : C.gold, 1400 + i * 200); });
  };
}

R.title3 = s => {
  const ep = pill(s.ep, 'tagg', 0, 200, 100); centerText(ep, 960); ep.style.fontSize = '40px'; ep.style.padding = '10px 36px';
  const t = h1(s.big, 0, 310, 170, 'grad', 350); centerText(t, 960);
  const sb = label(s.sub, 0, 540, 40, '#5d6676', 800); centerText(sb, 960);
  disc('템', 820, 740, 150, 'n', '', 1000);
  disc('턴', 1100, 740, 150, 'n', '', 1200);
  at(400, () => burst(960, 400, [C.gold, C.goldHi], 90, 10));
};

/* 오늘: 템과 턴, 보호막 1~12 */
R.twin = s => {
  [['템', 560], ['턴', 1360]].forEach(([y, x], k) => {
    disc(y, x, 280, 200, 'n', '', 100 + k * 300);
    const step = 62, x0 = x - 5.5 * step;
    for (let n = 1; n <= 12; n++) {
      const cx = x0 + (n - 1) * step;
      shield(n, cx, 520, 54, 700 + k * 300 + n * 50, 'x');
      const q = label('?', 0, 566, 34, '#9aa3b2', 1000 + k * 300 + n * 50); centerText(q, cx); q.style.fontFamily = 'var(--display)';
    }
  });
  const t = label('보호막 1부터 12까지', 0, 660, 44, C.gold, 1600); centerText(t, 960); t.style.fontFamily = 'var(--display)'; t.style.fontWeight = '400';
};

/* 템을 알면 턴의 절반 */
R.thesis = s => {
  disc('템', 560, 380, 260, 'n', '', 100);
  const d = disc('턴', 1360, 380, 260, 'n', '', 500);
  const half = E('div', 'halfmask', '', d); A(half, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { delay: 1500, duration: 900 });
  curve('M720,380 C860,250 1060,250 1200,380', C.gold, 6, 800, 700, 'ahg', '14 12');
  const k = label('턴키시스템이 템을 넘기므로', 0, 196, 32, C.gold, 1000); centerText(k, 960);
  const a = h1('템을 알면', 0, 600, 64, '', 1300); centerText(a, 560);
  const b = h1('턴의 절반', 0, 600, 64, 'grad', 1700); centerText(b, 1360);
  at(1900, () => burst(1360, 380, [C.gold, C.goldHi], 70, 9));
};

/* 받은 쪽의 무기 */
R.weapons = s => {
  const t = h1(s.title || '받은 쪽의 무기', 0, 140, 60, '', 0); centerText(t, 960);
  const n = s.items.length;
  s.items.forEach(([w, y, note], i) => {
    const x = n === 1 ? 960 : 560 + i * 800;
    const dim = s.on && s.on !== i + 1;
    const c = E('div', 'chip keychip', `<b>${esc(w)}</b>`); c.style.fontSize = [...w].length > 6 ? '56px' : '72px'; place(c, 0, 290); centerText(c, x); A(c, POP, { delay: 400 + i * 500, duration: 700 });
    line(x, 420, x, 510, C.recv, 6, 800 + i * 500, 300, 'ah');
    const d = disc(y, x, 610, 150, 'n', '', 1000 + i * 500);
    if (note) { const l = label(note, 0, 712, 32, C.muted, 1200 + i * 500); centerText(l, x); if (dim) l.style.opacity = .35; }
    if (dim) { c.style.opacity = .35; d.style.opacity = .35; }
    else at(500 + i * 500, () => burst(x, 350, [C.recv, C.gold, '#9db5ff'], 60, 9));
  });
};

/* 펠: 보호막 0(평소의 게임)에서 받으면 지는 음절 */
R.lose0 = s => {
  disc(s.syl, 620, 410, 300, 'L', '받으면 패', 100);
  shield(0, 790, 230, 110, 500, 'x');
  const a = h1('보호막 0', 1040, 270, 80, '', 800);
  const b = label('보호막이 없는 평소의 게임', 1046, 390, 38, C.muted, 1000);
  const c = stamp('받으면 지는 음절', 'l', 1040, 480, 1400);
  at(1400, () => burst(1240, 520, [C.lose, '#ffb3b9', C.gold], 70, 9));
};

/* 딘의 세 종류 단어 */
R.groups = s => {
  const t = h1('딘의 세 종류 단어', 0, 112, 54, '', 0); centerText(t, 960);
  const cols = [
    { k: '첫째', words: ['딘헨더슨'], end: '슨', a: '슨으로 이을 단어 1개', b: '보호막 1 이하에서만' },
    { k: '둘째', words: ['딘딘', '딘딘은딘딘'], end: '딘', a: '회문 · 딘을 그대로 넘김', b: '보호막만 1 줄어듦', loop: true, tag: '회문 두 개' },
    { k: '셋째', words: ['딘쿤츠'], end: '츠', a: '츠를 넘김', b: '츠에도 회문 하나', extra: '츠기쿠니미치카츠' },
  ];
  const on = s.all ? 3 : s.on;
  cols.forEach((c, i) => {
    if (i + 1 > on) return;
    const x = 140 + i * 560, cur = !s.all && i + 1 === on, d0 = cur ? 300 : 0;
    const cd = E('div', 'card gcol' + (cur || s.all ? ' on' : '')); place(cd, x, 196, 520, 506);
    if (cur) A(cd, UP, { delay: 100 });
    const p = E('div', 'pill tagg', esc(c.k), cd); p.style.position = 'relative';
    const wr = E('div', 'gwords', '', cd);
    c.words.forEach((w, j) => { const e = E('span', 'chip g', `<b>${esc(w)}</b>`, wr); e.style.fontSize = '40px'; e.style.padding = '6px 24px'; if (cur) A(e, POP, { delay: d0 + 200 + j * 250 }); });
    if (c.tag) { const t = E('div', 'mtag', esc(c.tag), cd); if (cur) A(t, POP, { delay: d0 + 500 }); }
    const ar = E('div', 'arr', c.loop ? '↻' : '↓', cd); if (cur) A(ar, FADE, { delay: d0 + 600 });
    const dd = sdisc({ d: c.end }, cd, 110); if (cur) A(dd, POP, { delay: d0 + 750 });
    const a = E('div', 'gtext', esc(c.a), cd); if (cur) A(a, UP, { delay: d0 + 950 });
    const b = E('div', 'gtext sub', esc(c.b), cd); if (cur) A(b, UP, { delay: d0 + 1100 });
    if (c.extra) { const e = E('span', 'chip g', `${esc(c.extra)} <span class="mtag">회문</span>`, cd); e.style.fontSize = '30px'; if (cur) A(e, POP, { delay: d0 + 1300 }); }
    if (!cur && !s.all) cd.style.opacity = .5;
    if (cur) at(d0 + 300, () => burst(x + 260, 330, [C.recv, C.gold, '#9db5ff'], 50, 8));
  });
  if (s.foot) { const f = E('div', 'chip g', esc(s.foot)); f.style.fontSize = '30px'; place(f, 0, 772); centerText(f, 960); A(f, POP, { delay: 900 }); }
};

/* 누가 몇 번 보호막에서 딘을 받느냐 */
R.question = s => {
  person(380, 380, C.pres, 100); person(1540, 380, C.recv, 200);
  disc('딘', 960, 380, 280, 'n', '', 400);
  shield('?', 960, 214, 96, 800);
  curve('M500,330 C640,240 760,260 820,320', C.pres, 6, 900, 600, 'ahg', '10 12');
  curve('M1420,330 C1280,240 1160,260 1100,320', C.recv, 6, 1100, 600, 'ahg', '10 12');
  const a = h1('누가, 몇 번 보호막에서', 0, 600, 64, '', 1300); centerText(a, 960);
  const b = h1('딘을 받느냐', 0, 690, 64, 'grad', 1600); centerText(b, 960);
};

/* 턴으로 시작하는 13개 중 두 개 */
R.pick13 = s => {
  disc(s.syl, 300, 420, 240, 'n', '', 100);
  const head = label(s.head, 600, 150, 40, C.ink, 300);
  const grid = E('div', 'row allgrid'); place(grid, 600, 222); grid.style.width = '1240px';
  const els = [];
  s.words.forEach((w, i) => {
    const c = E('span', 'chip mc', `<b>${esc(w)}</b>`, grid); c.style.fontSize = '34px';
    A(c, POP, { delay: 450 + i * 60, duration: 420 }); els.push([w, c]);
  });
  const t1 = 450 + s.words.length * 60 + 900;
  els.forEach(([w, c]) => {
    if (s.pick.includes(w)) at(t1, () => { c.classList.add('keychip'); c.style.padding = '8px 26px'; A(c, [{ transform: 'scale(1)' }, { transform: 'scale(1.15)' }, { transform: 'scale(1)' }], { duration: 500 }); });
    else c.animate([{ opacity: 1 }, { opacity: .28 }], { delay: t1, duration: 500, fill: 'forwards' });
  });
  const st = stamp(s.stamp, 'g', 1220, 640, t1 + 400); st.style.color = C.recv;
  at(t1 + 200, () => burst(1300, 420, [C.recv, C.gold, '#9db5ff'], 80, 10));
};

/* 같은 처지: 두 수순의 마지막 원을 세로로 맞춤 */
function seqRowR(items, xr, y, d0, fs, ds) {
  const row = E('div', 'row seqrow'); place(row, 60, y, xr - 60); row.style.justifyContent = 'flex-end'; row.style.fontSize = fs + 'px';
  let k = 0; const els = [];
  items.forEach((it, i) => {
    if (i > 0) { const a = E('div', 'arr', '→', row); A(a, FADE, { delay: d0 + k * 360 - 120 }); }
    const e = it.d != null ? sdisc(it, row, ds) : mcard(it, row, fs);
    A(e, POP, { delay: d0 + k * 360, duration: 620 }); k++;
    els.push(it.d != null ? e : e.querySelector('.mchip'));
  });
  comet(els, d0 + k * 360 + 100);
  return { t: d0 + k * 360, last: els[els.length - 1] };
}
R.same = s => {
  const xr = 1480, ys = [180, 450];
  let t = 150;
  s.rows.forEach((items, i) => {
    const l = E('div', 'pill tagg', esc(s.labels[i])); place(l, 70, ys[i] - 10); A(l, LEFT, { delay: t });
    t = seqRowR(items, xr, ys[i] + 40, t + 100, 40, 140).t;
  });
  const bx = 1520;
  curve(`M${bx},${ys[0] + 110} C${bx + 60},${ys[0] + 110} ${bx + 60},${ys[1] + 110} ${bx},${ys[1] + 110}`, C.gold, 7, t + 200, 600);
  const eq = E('div', 'chip g', `<b>${esc(s.eq)}</b>`); eq.style.fontSize = '36px'; place(eq, 1600, (ys[0] + ys[1]) / 2 + 80); A(eq, POP, { delay: t + 600 });
  at(t + 600, () => burst(1680, (ys[0] + ys[1]) / 2 + 110, [C.gold, C.goldHi], 60, 9));
  if (s.foot) { const f = label(s.foot, 0, 700, 34, s.footc || C.ink, t + 900); centerText(f, 960); }
};

/* 템 결과를 한 칸 옮기면 턴키시스템 */
R.shift = s => {
  if (s.title) { const t = h1(s.title, 0, 110, 54, '', 0); centerText(t, 960); }
  const step = 112, x0 = 560, X = n => x0 + (n - 1) * step, yT = 300, yB = 600;
  const lt = label('~템 제시', 120, yT - 30, 36, C.ink, 100);
  const lt2 = label('제시한 쪽 승패', 120, yT + 16, 26, C.muted, 150);
  const lb = label('~턴 제시', 120, yB - 30, 36, C.ink, 300);
  const lb2 = label('턴키시스템이 통하나', 120, yB + 16, 26, C.recv, 350);
  const pl = E('div', 'pill tagg', '한 칸 = 보호막 +1'); place(pl, 120, 430); pl.style.fontSize = '26px'; A(pl, POP, { delay: 1800 });
  const hlT = s.hl ? [5, 8, 9, 10, 11] : [], hlB = hlT.map(n => n + 1);
  for (let n = 1; n <= 12; n++) {
    const r = s.tem[n];
    const a = shield(n, X(n), yT, 76, 200 + n * 60, r === 'W' ? '' : 'r');
    const p = E('div', 'pill ' + (r === 'W' ? 'tagw' : 'tagl'), r === 'W' ? '승' : '패'); p.style.fontSize = '24px'; p.style.padding = '4px 14px'; place(p, 0, yT + 52); centerText(p, X(n)); A(p, POP, { delay: 500 + n * 60 });
    const ok = n >= 2 && s.tem[n - 1] === 'W'; // 턴 1: 템을 보호막 0에서 받아 한방으로 이김 → 막힘
    const b = shield(n, X(n), yB, 76, 1000 + n * 60, 'x');
    const q = E('div', 'pill ' + (ok ? 'recv' : 'tag'), ok ? '통함' : '막힘'); q.style.fontSize = '24px'; q.style.padding = '4px 14px'; if (!ok) q.style.background = '#aeb6c3';
    place(q, 0, yB + 52); centerText(q, X(n)); A(q, POP, { delay: 2400 + n * 90 });
    if (s.hl) {
      if (!hlT.includes(n)) { a.style.opacity = .3; p.style.opacity = .3; } else a.classList.add('hl');
      if (!hlB.includes(n)) { b.style.opacity = .3; q.style.opacity = .3; } else b.classList.add('hl');
    }
    if (n <= 11) {
      const g = s.hl ? hlT.includes(n) : r === 'W';
      line(X(n) + 10, yT + 100, X(n + 1) - 10, yB - 62, g ? C.gold : '#c9ced8', g ? 5 : 3, 1500 + n * 70, 350, g ? 'ahg' : null, g ? null : '6 8');
    }
  }
  if (s.hl) at(3000, () => hlB.forEach(n => burst(X(n), yB, [C.recv, C.gold, '#9db5ff'], 30, 7)));
  const f = label(s.foot || '템을 보호막 k에서 제시받은 쪽 = 턴을 보호막 k+1에서 제시하고 턴키시스템을 받은 쪽', 0, 730, 30, C.gold, 3200); centerText(f, 960);
};

/* 승패표 + 칸마다 받은 쪽 무기 표시 */
R.table3 = s => {
  if (s.title) { const t = h1(s.title, 0, 130, 58, '', 0); centerText(t, 960); }
  const cells = tableCells(s, 330, 100, 200);
  Object.entries(s.marks || {}).forEach(([n, ks]) => {
    ks.forEach((k, j) => {
      const c = E('div', 'chip ' + (k === '슛' ? 'kc1' : 'kc2'), esc(k)); c.style.fontSize = '30px'; c.style.padding = '2px 16px';
      place(c, 0, 466 + j * 56); centerText(c, cells[n - 1].x); A(c, POP, { delay: 1500 + n * 60 + j * 200 });
    });
  });
  const nr = E('div', 'row'); place(nr, 0, 610); centerText(nr, 960); nr.style.gap = '16px'; nr.style.flexWrap = 'nowrap';
  (s.notes || []).forEach(([cls, t], i) => { const c = E('span', 'chip ' + cls, esc(t), nr); c.style.fontSize = '28px'; A(c, POP, { delay: 1900 + i * 250 }); });
  if (s.hl && s.hl.length) at(1700, () => s.hl.forEach(n => burst(cells[n - 1].x, 330, [C.gold, C.goldHi], 30, 7)));
};

/* 다음 강 */
R.next3 = s => {
  const t = h1('다음 강', 0, 160, 110, 'grad', 0); centerText(t, 960);
  disc('?', 960, 470, 260, 'n', '', 300);
  [[-1], [1]].forEach(([k], i) => { const p = curve(`M${960 + k * 140},470 C${960 + k * 350},300 ${960 + k * 520},640 ${960 + k * 760},470`, C.gold, 6, 600 + i * 300, 900, null, null); at(600 + i * 300 + 900, () => p.setAttribute('marker-end', 'url(#ahg)')); });
  const sb = label(s.sub, 0, 680, 54, C.ink, 1200); centerText(sb, 960);
};
