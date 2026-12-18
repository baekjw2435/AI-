const fs = require('fs'), crypto = require('crypto'), { execFileSync } = require('child_process');
const { Model } = require('./model.js');
const createSolver = require('./solver.js'), createVerifier = require('./verifier.js');
const DICT = '/home/user/AI-/guopsaem_root/words_2280.txt';
const dictBytes = fs.readFileSync(DICT);
const m = new Model(dictBytes.toString('utf8'));
const used = "꾼둑 둑슨 슨몽 몽탄면 면벚 벚꽃잎 잎혀 혀면 면긍 긍휼 휼방지쟁 쟁볕 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅궤 궤틀 틀기름 늠름 늠급 급급 급창 창름 늠균 균핵균 균륜 륜전인쇄".split(' ');
async function solve(input, args) {
  let out = '', err = '';
  const S = await createSolver({ print: s => out += s + '\n', printErr: s => err += s + '\n' });
  S.FS.writeFile('/in.txt', input);
  let code; try { code = S.callMain(['/in.txt', ...args]); } catch (e) { code = e.status ?? String(e); }
  let proof = null; try { proof = S.FS.readFile('/proof.v4.gz'); } catch (e) {}
  return { code, json: JSON.parse(out.trim().split('\n').pop()), err, proof };
}
async function verify(posBytes, input, proof) {
  let out = '', err = '';
  const V = await createVerifier({ print: s => out += s + '\n', printErr: s => err += s + '\n' });
  V.FS.writeFile('/dict.txt', dictBytes); V.FS.writeFile('/pos.json', posBytes); V.FS.writeFile('/in.txt', input); V.FS.writeFile('/proof.v4.gz', proof);
  let code; try { code = V.callMain(['--dictionary', '/dict.txt', '--expected-word-count', '2280', '--position', '/pos.json', '--proof', '/proof.v4.gz', '--input', '/in.txt']); } catch (e) { code = e.status ?? String(e); }
  return { code, json: JSON.parse(out.trim() || '{}'), err };
}
(async () => {
  const tmp = '/home/user/AI-/.work/site/tmp'; fs.mkdirSync(tmp, { recursive: true });
  // 1) deterministic node-limited comparison with the native solver
  for (const hist of [['쇄락'], ['쇄소건즐'], []]) {
    const pos = { initial_syllable: '쇄', history: hist, initial_used_words: used };
    const { cur, counts } = m.position(pos); const input = m.numericInput(cur, counts);
    fs.writeFileSync(tmp + '/in.txt', input);
    const args = ['--seconds', '1000', '--nodes', '300000', '--tt-mb', '64', '--threads', '1'];
    const t0 = Date.now(); const w = await solve(input, args); const tw = Date.now() - t0;
    const t1 = Date.now(); const nat = JSON.parse(execFileSync('/home/user/AI-/.work/measure/solver_v5', [tmp + '/in.txt', ...args]).toString().trim().split('\n').pop()); const tn = Date.now() - t1;
    const keys = ['result', 'mid_calls', 'child_gens', 'pn', 'dn', 'best_group', 'tt_entries', 'tt_capacity'];
    const same = keys.every(k => w.json[k] === nat[k]);
    console.log(hist.join() || 'root', 'same', same, keys.map(k => `${k}=${w.json[k]}/${nat[k]}`).join(' '), `wasm ${tw}ms native ${tn}ms`);
  }
  // 2) solve + proof + verify (wasm and native verifier) on the children of 쇄
  for (const mv of m.moves(m.position({ initial_syllable: '쇄', history: [], initial_used_words: used }).cur, m.position({ initial_syllable: '쇄', history: [], initial_used_words: used }).counts, new Set(used))) {
    const w0 = mv.words[0];
    const pos = { initial_syllable: '쇄', history: [w0], initial_used_words: used };
    const posBytes = Buffer.from(JSON.stringify(pos));
    const { cur, counts } = m.position(pos); const input = m.numericInput(cur, counts);
    const r = await solve(input, ['--seconds', '1', '--tt-mb', '64', '--threads', '1', '--proof', '/proof.v4.gz', '--proof-format', 'v4']);
    let vres = '-', nres = '-';
    if (r.proof) {
      const v = await verify(posBytes, input, r.proof);
      vres = `${v.code} ${v.json.verified} ${v.json.result_for_player_to_move} ${v.json.state_storage}`;
      fs.writeFileSync(tmp + '/pos.json', posBytes); fs.writeFileSync(tmp + '/proof.v4.gz', r.proof); fs.writeFileSync(tmp + '/in.txt', input);
      const n = JSON.parse(execFileSync('/home/user/AI-/.work/measure/verify_v4', ['--dictionary', DICT, '--expected-word-count', '2280', '--position', tmp + '/pos.json', '--proof', tmp + '/proof.v4.gz', '--input', tmp + '/in.txt']).toString());
      nres = `${n.verified} ${n.result_for_player_to_move}`;
    }
    console.log(mv.words.join(','), '->', r.json.result, (r.json.seconds).toFixed(3), 'pn', r.json.pn, 'dn', r.json.dn, 'best', r.json.best_group >= 0 ? m.groupWords[r.json.best_group].join(',') : '', '| wasm verify:', vres, '| native verify:', nres);
  }
})();
