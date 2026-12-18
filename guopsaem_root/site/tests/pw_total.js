const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  const logs = []; p.on('pageerror', e => logs.push('PAGEERROR ' + e.message));
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => /준비됨|못했습니다/.test(document.getElementById('boot').textContent), null, { timeout: 60000 });
  console.log('time setting:', await p.$eval('#sec', e => e.options[e.selectedIndex].text));
  for (const syl of ['면', '락', '형']) {
    const t0 = Date.now();
    await p.click(`#syl button[data-s="${syl}"]`);
    await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 60000, polling: 50 });
    const ms = Date.now() - t0;
    const rows = await p.$$eval('.mv', els => els.map(e => e.innerText.replace(/\s+/g, ' ')));
    const words = await p.textContent('.now');
    console.log(`${syl}: ${rows.length} moves, all shown in ${ms} ms | ${words.replace(/\s+/g, ' ')} | ${await p.textContent('.verdict')}`);
    rows.slice(0, 4).forEach(r => console.log('   ', r.slice(0, 110)));
  }
  console.log(logs.join('\n'));
  await b.close();
})();
