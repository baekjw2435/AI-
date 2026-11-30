// 강의 HTML(슬라이드 엔진)을 가상 시간으로 한 프레임씩 그립니다.
//   node render_slides.js settle  LECTURE.html OUT.json
//       슬라이드마다 애니메이션이 다 끝나는 데 걸리는 시간(ms)을 잽니다.
//   node render_slides.js frames  LECTURE.html SCHEDULE.json F0 F1 OUT.mp4
//       SCHEDULE.json = { fps, total_ms, starts_ms:[슬라이드 시작 시각...] } 에 따라 프레임 F0..F1-1을 그려 mp4로 저장합니다.
//       F0 앞부분은 그리지 않고 시간만 돌려서(같은 난수·같은 상태) 여러 조각으로 나눠 그려도 이어 붙인 결과가 같습니다.
// 시간은 페이지 안의 setTimeout·requestAnimationFrame·performance.now·Date·Math.random을 바꿔 끼워 가상으로 흐르게 하고,
// 모든 애니메이션(element.animate, CSS animation/transition)은 멈춘 뒤 그 시각으로 맞춥니다. 그래서 프레임이 빠지거나 밀리지 않습니다.
'use strict';
const path = require('path');
const fs = require('fs');
const { spawn } = require('child_process');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); }

const VIRTUAL_TIME = () => {
  let vt = 0, seq = 0, rafSeq = 0;
  const timers = new Map();
  let rafs = [];
  window.setTimeout = (fn, ms, ...args) => { const id = ++seq; timers.set(id, { t: vt + Math.max(0, +ms || 0), fn, args, id }); return id; };
  window.clearTimeout = id => { timers.delete(id); };
  window.setInterval = (fn, ms, ...args) => { const id = ++seq; const rec = { t: vt + Math.max(1, +ms || 1), fn: (...a) => { rec.t = vt + Math.max(1, +ms || 1); timers.set(id, rec); fn(...a); }, args, id }; timers.set(id, rec); return id; };
  window.clearInterval = id => { timers.delete(id); };
  window.requestAnimationFrame = fn => { const id = ++rafSeq; rafs.push({ id, fn }); return id; };
  window.cancelAnimationFrame = id => { rafs = rafs.filter(r => r.id !== id); };
  Object.defineProperty(performance, 'now', { value: () => vt, configurable: true });
  const T0 = 1767225600000;
  Date.now = () => T0 + Math.floor(vt);
  let s = 20261129;
  Math.random = () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const created = new WeakMap(), done = new WeakSet();
  const origAnimate = Element.prototype.animate;
  Element.prototype.animate = function (k, o) { const a = origAnimate.call(this, k, o); a.pause(); created.set(a, vt); return a; };
  function runTimersUntil(t) {
    for (;;) {
      let best = null;
      for (const x of timers.values()) if (x.t <= t + 1e-9 && (!best || x.t < best.t || (x.t === best.t && x.id < best.id))) best = x;
      if (!best) return;
      timers.delete(best.id);
      if (best.t > vt) vt = best.t;
      try { best.fn(...best.args); } catch (e) { console.error(e); }
    }
  }
  const STEP = 1000 / 60;
  window.__vt = {
    now: () => vt,
    advanceTo(t) {
      while (vt < t - 1e-9) {
        const k = Math.floor(vt / STEP + 1e-9) + 1, tick = k * STEP;
        const next = Math.min(t, tick);
        runTimersUntil(next); vt = next;
        if (next === tick) { const list = rafs; rafs = []; for (const r of list) { try { r.fn(vt); } catch (e) { console.error(e); } } }
      }
      runTimersUntil(t);
    },
    sync() {
      let live = 0;
      for (const a of document.getAnimations()) {
        if (done.has(a)) continue;
        let t0 = created.get(a); if (t0 === undefined) { t0 = vt; created.set(a, t0); }
        const local = vt - t0;
        const end = a.effect ? a.effect.getComputedTiming().endTime : 0;
        if (Number.isFinite(end) && local >= end) { done.add(a); try { a.finish(); } catch (e) { } continue; }
        if (a.playState !== 'paused') a.pause();
        a.currentTime = local;
        if (Number.isFinite(end)) live++;
      }
      return live;
    },
    pendingTimers: () => timers.size,
  };
};

const RENDER_CSS = `
  html, body { margin: 0 !important; background: #fff !important; }
  #controls, #help { display: none !important; }
  #scaler { position: fixed !important; left: 0 !important; top: 0 !important; width: 1920px !important; height: 1080px !important; }
  #stage { transform: none !important; border-radius: 0 !important; box-shadow: none !important; }
`;

async function openPage(browser, html) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', String(e)));
  await page.addInitScript(VIRTUAL_TIME);
  await page.goto('file://' + path.resolve(html));
  await page.addStyleTag({ content: RENDER_CSS });
  // 슬라이드에 나오는 모든 글자의 글꼴 조각을 미리 받아 둡니다(처음 나오는 글자가 다른 글꼴로 한 프레임 보이는 일 방지).
  await page.evaluate(async () => {
    const text = JSON.stringify(SLIDES) + document.body.innerText + '즈몬켈법을득죄쇄권첩섭형틀름률즐균킨릿샅준쾌읍0123456789수/·…›→←';
    const uniq = [...new Set([...text])].join('');
    const fonts = ['400 100px "Black Han Sans"', '400 40px "Noto Sans KR"', '500 40px "Noto Sans KR"', '700 40px "Noto Sans KR"',
      '900 40px "Noto Sans KR"', '500 30px "JetBrains Mono"', '800 30px "JetBrains Mono"'];
    for (const f of fonts) await document.fonts.load(f, uniq);
    await document.fonts.ready;
  });
  const ok = await page.evaluate(() => document.fonts.check('400 100px "Black Han Sans"', '즈') && document.fonts.check('700 40px "Noto Sans KR"', '즈'));
  if (!ok) throw new Error('글꼴을 받지 못했습니다');
  await page.waitForFunction(() => document.getElementById('count').textContent.trim().startsWith('1 /'));
  return page;
}

async function settle(html, out) {
  const browser = await chromium.launch();
  const page = await openPage(browser, html);
  const res = await page.evaluate(() => {
    const n = SLIDES.length, out = [];
    for (let i = 0; i < n; i++) {
      const t0 = __vt.now() + 1000;
      __vt.advanceTo(t0); window.lectureGo(i); __vt.sync();
      let t = t0;
      for (;;) {
        t += 50; __vt.advanceTo(t);
        const live = __vt.sync();
        if ((live === 0 && __vt.pendingTimers() === 0) || t - t0 > 20000) break;
      }
      out.push(Math.round(t - t0));
    }
    return out;
  });
  fs.writeFileSync(out, JSON.stringify(res));
  await browser.close();
  console.log(JSON.stringify({ slides: res.length, max_ms: Math.max(...res) }));
}

async function frames(html, schedFile, f0, f1, outMp4) {
  const sched = JSON.parse(fs.readFileSync(schedFile, 'utf8'));
  const fps = sched.fps, starts = sched.starts_ms;
  const browser = await chromium.launch();
  const page = await openPage(browser, html);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', sched.preset || 'medium', '-crf', String(sched.crf || 18), '-pix_fmt', 'yuv420p', '-r', String(fps), outMp4],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  let next = 1;  // 슬라이드 1(번호 0)은 페이지가 열릴 때 가상 시각 0에 이미 나와 있습니다.
  const t_begin = Date.now();
  for (let f = 0; f < f1; f++) {
    const t = f * 1000 / fps;
    const go = [];
    while (next < starts.length && starts[next] <= t) go.push([starts[next], next++]);
    const draw = f >= f0;
    await page.evaluate(([go, t, draw]) => {
      for (const [ts, i] of go) { __vt.advanceTo(ts); window.lectureGo(i); __vt.sync(); }
      __vt.advanceTo(t);
      if (draw) __vt.sync();
    }, [go, t, draw]);
    if (!draw) continue;
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - f0) % 300 === 0) console.error(`[${path.basename(outMp4)}] frame ${f - f0}/${f1 - f0}  ${((Date.now() - t_begin) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  await browser.close();
}

module.exports = { VIRTUAL_TIME, RENDER_CSS, openPage };
if (require.main === module) (async () => {
  const [mode, ...a] = process.argv.slice(2);
  if (mode === 'settle') await settle(a[0], a[1]);
  else if (mode === 'frames') await frames(a[0], a[1], +a[2], +a[3], a[4]);
  else { console.error('usage: settle HTML OUT.json | frames HTML SCHEDULE.json F0 F1 OUT.mp4'); process.exit(2); }
})().catch(e => { console.error(e); process.exit(1); });
