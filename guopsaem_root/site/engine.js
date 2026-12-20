// 구없샘 engine worker: solves one position with solver_v5 (WebAssembly build of solver_v5/solver_v5.cpp),
// writes its v4 certificate and checks it with verify_v4 (WebAssembly build of verifier_v4/verify_v4.cpp),
// using every acceptance condition of tools/solve_common.py verify(): exit code 0, verified true, the expected
// result, deflate-exact state storage, and the SHA-256 of dictionary, position, input and proof.
// Also usable from the page itself (no worker) through self.Engine.
'use strict';
self.Engine = (() => {
  let mods = null, dict = null, wordCount = 0;

  async function init(base) {
    if (typeof createSolver === 'undefined') importScripts(base + 'solver.js', base + 'verifier.js');
    const get = p => fetch(base + p).then(r => { if (!r.ok) throw new Error(p + ' ' + r.status); return r.arrayBuffer(); });
    const [s, v, d] = await Promise.all([get('solver.wasm'), get('verifier.wasm'), get('words_2948.txt')]);
    mods = { s: await WebAssembly.compile(s), v: await WebAssembly.compile(v) };
    dict = new Uint8Array(d);
    wordCount = new TextDecoder().decode(dict).split(/\s+/).filter(Boolean).length;
  }

  function instance(factory, mod, out) {
    return factory({
      print: x => out.push(x), printErr: x => out.err.push(x),
      instantiateWasm(imports, receive) { WebAssembly.instantiate(mod, imports).then(i => receive(i, mod)); return {}; },
    });
  }

  function run(M, args) {
    try { return M.callMain(args); } catch (e) { if (e && typeof e.status === 'number') return e.status; throw e; }
  }

  async function sha(bytes) {
    const h = await crypto.subtle.digest('SHA-256', bytes);
    return [...new Uint8Array(h)].map(x => x.toString(16).padStart(2, '0')).join('');
  }

  // job = {input: solver input text, pos: position JSON text, seconds, ttmb}
  async function job(j) {
    const enc = new TextEncoder(), out = []; out.err = [];
    const S = await instance(createSolver, mods.s, out);
    const inBytes = enc.encode(j.input);
    S.FS.writeFile('/in.txt', inBytes);
    const code = run(S, ['/in.txt', '--seconds', String(j.seconds), '--tt-mb', String(j.ttmb), '--threads', '1',
      '--proof', '/p.v4.gz', '--proof-format', 'v4', '--emit-seconds', String(Math.max(5, 3 * j.seconds))]);
    const line = out.filter(l => l.startsWith('{"result"')).pop();
    if (!line) throw new Error(out.err.join(' ').slice(0, 300) || 'solver exit ' + code);
    const r = JSON.parse(line);
    const res = { result: r.result, seconds: r.seconds, pn: r.pn, dn: r.dn, best: r.best_group, mid: r.mid_calls,
      proofNodes: r.proof_nodes, proofError: r.proof_error, verified: false };
    let proof = null;
    try { proof = S.FS.readFile('/p.v4.gz'); } catch (e) { /* no certificate */ }
    if ((r.result === 'win' || r.result === 'loss') && proof) {
      const vo = []; vo.err = [];
      const V = await instance(createVerifier, mods.v, vo);
      const posBytes = enc.encode(j.pos);
      V.FS.writeFile('/d.txt', dict); V.FS.writeFile('/pos.json', posBytes);
      V.FS.writeFile('/in.txt', inBytes); V.FS.writeFile('/p.v4.gz', proof);
      const vc = run(V, ['--dictionary', '/d.txt', '--expected-word-count', String(wordCount), '--position', '/pos.json',
        '--proof', '/p.v4.gz', '--input', '/in.txt']);
      let v = {};
      try { v = JSON.parse(vo.join('\n')); } catch (e) { /* not accepted */ }
      const [hd, hp, hi, hq] = await Promise.all([sha(dict), sha(posBytes), sha(inBytes), sha(proof)]);
      res.checks = {
        exit_code_0: vc === 0, verified_true: v.verified === true,
        result: v.result_for_player_to_move === (r.result === 'win' ? 'W' : 'L'),
        state_storage: v.state_storage === 'deflate-exact', dictionary_sha256: v.dictionary_sha256 === hd,
        position_sha256: v.position_sha256 === hp, input_sha256: v.input_sha256 === hi, proof_sha256: v.proof_sha256 === hq,
      };
      res.verified = Object.values(res.checks).every(Boolean);
      res.proofSha = hq;
    }
    return res;
  }

  return { init, job };
})();

if (typeof WorkerGlobalScope !== 'undefined' && self instanceof WorkerGlobalScope) {
  self.onmessage = async e => {
    const m = e.data;
    try {
      if (m.type === 'init') { await self.Engine.init(m.base); postMessage({ type: 'ready' }); }
      else postMessage({ type: 'done', id: m.id, res: await self.Engine.job(m) });
    } catch (err) {
      postMessage({ type: 'error', id: m.id, error: String((err && err.message) || err) });
    }
  };
}
