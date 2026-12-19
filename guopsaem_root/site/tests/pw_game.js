const { chromium } = require('playwright');
const game = '면대칭 칭칭 칭굉 굉굉 굉확 확확 확산면 면벚 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균형형 형애긍 긍휼 휼형 형형 형광면 면사포구름 늠쩍 쩍쩍 쩍하면 면역첩 첩첩 첩섭 섭섭 섭벽 벽개면'.split(' ');
const stops = new Set(['섭섭', '벽개면']);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  const logs = []; p.on('pageerror', e => logs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') logs.push(m.text()); });
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => /준비됨|못했습니다/.test(document.getElementById('boot').textContent), null, { timeout: 60000 });
  console.log('BOOT', await p.textContent('#boot'));
  console.log('SUB', await p.textContent('.sub'));
  await p.selectOption('#sec', '2');
  await p.click('#syl button[data-s="면"]');
  for (const w of game) {
    await p.waitForSelector(`#moves button[data-w="${w}"]`, { timeout: 60000 });
    if (stops.has(w) || w === '형광면') {
      // wait for this position's rows to finish before moving on
      const t0 = Date.now();
      await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 300000 });
      console.log(`AT ${w} (before playing it): finished after ${Date.now() - t0} ms; VERDICT`, await p.textContent('.verdict'));
      (await p.$$eval('.mv', els => els.map(e => e.innerText.replace(/\s+/g, ' ')))).forEach(r => console.log('  ROW', r));
    }
    await p.click(`#moves button[data-w="${w}"]`);
  }
  const t0 = Date.now();
  await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 300000 });
  console.log(`AFTER 벽개면: finished after ${Date.now() - t0} ms; VERDICT`, await p.textContent('.verdict'));
  (await p.$$eval('.mv', els => els.map(e => e.innerText.replace(/\s+/g, ' ')))).forEach(r => console.log('  ROW', r));
  await p.screenshot({ path: 'shot_game.png', fullPage: false });
  console.log(logs.join('\n') || 'no page errors');
  await b.close();
})();
