// GPT v0.3 엔진(runtime.cjs의 analyze)을 임의 단어 목록 + 국면(입력 음절, 사용 단어)으로 호출. 후보 단어별 상태 반환.
const path = require('path');
const mod = require(path.resolve(process.argv[2]));
const cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = [];
for (const c of cases) {
  const status = {};
  try {
    mod.analyze({ words: c.words, input: c.input, used: c.used.join(' '), seconds: c.seconds }, ev => {
      if (ev.type === 'result') for (const r of ev.rows) status[r.word] = r.status;
      if (ev.type === 'ready') for (const r of ev.rows) if (!(r.word in status)) status[r.word] = 'unknown';
    });
    out.push(status);
  } catch (e) { out.push({ERROR: e.message}); }
}
process.stdout.write(JSON.stringify(out));
