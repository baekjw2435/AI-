const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ ...devices['iPhone 13'] });
  const p = await c.newPage();
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => /준비됨|못했습니다/.test(document.getElementById('boot').textContent), null, { timeout: 60000 });
  console.log('BOOT', await p.textContent('#boot'));
  await p.click('#syl button[data-s="꽝"]');
  await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 120000 });
  console.log('VERDICT', await p.textContent('.verdict'));
  const sw = await p.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
  console.log('scrollWidth/innerWidth', sw);
  await p.screenshot({ path: 'shot_mobile.png', fullPage: false });
  await p.evaluate(() => document.getElementById('game').scrollIntoView());
  await p.screenshot({ path: 'shot_mobile_game.png', fullPage: false });
  await b.close();
})();
