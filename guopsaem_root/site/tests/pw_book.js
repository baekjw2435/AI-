const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  const logs = []; p.on('pageerror', e => logs.push('PAGEERROR ' + e.message)); p.on('console', m => { if (m.type() === 'error') logs.push(m.text()); });
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => /준비됨|못했습니다/.test(document.getElementById('boot').textContent), null, { timeout: 60000 });
  console.log('BOOT', await p.textContent('#boot'));
  await p.selectOption('#sec', '1');
  await p.click('#syl button[data-s="면"]');
  for (const w of ['면겅', '겅겅', '겅뚱', '뚱뚱', '뚱그스름', '늠름', '늠균', '균핵균', '균형형']) {
    await p.waitForSelector(`#moves button[data-w="${w}"]`, { timeout: 30000 });
    await p.click(`#moves button[data-w="${w}"]`);
  }
  const t0 = Date.now();
  await p.waitForFunction(() => document.querySelectorAll('.mv').length > 0, null, { timeout: 30000 });
  let firstAll = null;
  for (let i = 0; i < 300; i++) {
    const st = await p.$$eval('.mv .badge', els => els.map(e => e.textContent));
    if (!firstAll && st.every(t => !/대기/.test(t))) firstAll = Date.now() - t0;
    const s = await p.textContent('#board .status');
    if (/계산 (\d+)\/\1$/.test(s)) break;
    await p.waitForTimeout(100);
  }
  console.log('all rows had a first result after', firstAll, 'ms; finished after', Date.now() - t0, 'ms');
  console.log('VERDICT', await p.textContent('.verdict'));
  (await p.$$eval('.mv', els => els.map(e => e.innerText.replace(/\s+/g, ' ')))).forEach(r => console.log('ROW', r));
  console.log(logs.join('\n'));
  await b.close();
})();
