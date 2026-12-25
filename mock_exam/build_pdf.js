// Build the exam PDF (A3) from front_page.html, or the answer sheet (A4) from answer_page.html, with Playwright's Chromium.
// Usage: node build_pdf.js <dir holding @fontsource/{noto-serif-kr,noto-sans-kr,tinos}> <out.pdf> [page.html, default front_page.html]
// The page itself loads Google Fonts, whose Korean fonts are variable fonts; Chromium embeds those in a PDF
// as Type 3 fonts. Static @fontsource files give ordinary embedded fonts, so this script swaps them in.
// Real exam fonts (HY신명조 etc.) are used only if installed on the computer that runs this.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [fsdir, out, src = 'front_page.html'] = process.argv.slice(2);
const here = __dirname;
let html = fs.readFileSync(path.join(here, src), 'utf8');
const css = [['noto-serif-kr', [400, 700]], ['noto-sans-kr', [500, 800]], ['tinos', [400, 700, '400-italic']]]
  .flatMap(([f, ws]) => ws.map(w => `<link rel="stylesheet" href="file://${path.resolve(fsdir, '@fontsource', f, w + '.css')}">`)).join('\n');
html = html.replace(/<link rel="preconnect"[^>]*>\n<link href="https:\/\/fonts\.googleapis\.com[^>]*>/, css);
if (!html.includes('@fontsource')) throw new Error('font link not replaced');
const tmp = path.join(path.dirname(path.resolve(out)), '_print.html');
fs.writeFileSync(tmp, html);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + tmp, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await b.close(); fs.unlinkSync(tmp); console.log('wrote', out);
})();
