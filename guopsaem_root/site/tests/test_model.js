const fs = require('fs'), crypto = require('crypto');
const { Model } = require('./model.js');
const m = new Model(fs.readFileSync('/home/user/AI-/.work/research/guopsaem_root/site/words_2948.txt', 'utf8'));
const cases = JSON.parse(fs.readFileSync('cases.json', 'utf8'));
let bad = 0;
const h = b => crypto.createHash('sha256').update(b).digest('hex');
for (const c of cases) {
  const { cur, counts } = m.position(c.pos);
  const { core, stat } = m.normalize(cur, counts);
  const ok = cur === c.cur && h(m.numericInput(cur, counts)) === c.inp && stat === c.stat && h(Buffer.from(core)) === c.core;
  if (!ok) { bad++; if (bad < 4) console.log('MISMATCH', JSON.stringify(c.pos).slice(0, 120), cur, c.cur, stat, c.stat); }
}
console.log('vertices', m.keys.length, 'groups', m.edges.length, 'cases', cases.length, 'mismatches', bad);
