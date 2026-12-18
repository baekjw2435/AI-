const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  const logs = []; p.on('console', m => logs.push(m.type() + ': ' + m.text())); p.on('pageerror', e => logs.push('PAGEERROR ' + e.message));
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => /준비됨|못했습니다/.test(document.getElementById('boot').textContent), null, { timeout: 60000 });
  console.log('BOOT', await p.textContent('#boot'));
  const used = "꾼둑 둑슨 슨몽 몽탄면 면벚 벚꽃잎 잎혀 혀면 면긍 긍휼 휼방지쟁 쟁볕 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅궤 궤틀 틀기름 늠름 늠급 급급 급창 창름 늠균 균핵균 균륜 륜전인쇄 없는단어";
  await p.fill('#rm', used); await p.click('#rmok');
  console.log('RM', await p.textContent('#rmst'));
  await p.click('#syl button[data-s="쇄"]');
  await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 60000 });
  console.log('VERDICT', await p.textContent('.verdict'));
  const rows = await p.$$eval('.mv', els => els.map(e => e.innerText.replace(/\s+/g, ' ')));
  rows.forEach(r => console.log('ROW', r));
  await p.screenshot({ path: 'shot_desktop.png', fullPage: false });
  // play 쇄빙 then check the reply list
  await p.click('#moves button[data-w="쇄빙"]');
  await p.waitForFunction(() => /계산 (\d+)\/\1$/.test(document.querySelector('#board .status')?.textContent || ''), null, { timeout: 60000 });
  console.log('AFTER 쇄빙', await p.textContent('.verdict'), '|', (await p.$$eval('.mv', els => els.slice(0, 3).map(e => e.innerText.replace(/\s+/g, ' ')))).join(' || '));
  console.log(logs.filter(l => !/favicon/.test(l)).slice(0, 10).join('\n'));
  await b.close();
})();
(async () => {
  await new Promise(r => setTimeout(r, 100));
})();
