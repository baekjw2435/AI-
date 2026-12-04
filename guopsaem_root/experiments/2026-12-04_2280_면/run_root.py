#!/usr/bin/env python3
"""Basic presentation of one syllable (no word used) in a given dictionary: one solver_v5 call, certificate v4 if
solved, verify_v4 with every acceptance condition (2026-12-04, the 2,280-word list).

usage: run_root.py DICT WORD_COUNT SYL WORK SECONDS TT_MB KEEP
Writes WORK/<SYL>/pos.json, in.txt, solver.log, result.json; the search state WORK/<SYL>/state.tt (KEEP entries with
the most work) is kept when the position is undecided (and loaded again by a later call: resume).
"""
import json
import sys
import time
from pathlib import Path

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'tools'))
from verify_v3 import ModelV3  # noqa: E402
import solve_common as sc  # noqa: E402

dic, n, syl, work = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
seconds, ttmb, keep = float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
m = ModelV3(dic.read_bytes(), n)
d = work / syl; d.mkdir(parents=True, exist_ok=True)
pos = {'initial_syllable': syl, 'history': []}
(d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
cur, cnt, _ = m.position(pos)
(d / 'in.txt').write_bytes(m.numeric_input(cur, cnt))
carried = sc.state_carried_seconds(d / 'state.tt') if (d / 'state.tt').exists() else 0.0
t0 = time.time()
sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', seconds, ttmb, tt=d / 'state.tt', log=d / 'solver.log',
               keep_unknown=True, tt_save_max=keep)
rec = {'syllable': syl, 'position': pos, 'dictionary': str(dic), 'dictionary_sha256': sc.sha256_file(dic), 'word_count': n,
       'search_limit_seconds': seconds, 'tt_mb': ttmb, 'keep': keep, 'carried_before': carried,
       'started': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(t0)), 'solver_wall_seconds': round(time.time() - t0, 3),
       'solver': sol}
if sol.get('result') in ('win', 'loss') and (d / 'proof.v4.gz').exists():
    want = 'W' if sol['result'] == 'win' else 'L'
    t1 = time.time()
    ok, v = sc.verify(dic, n, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt', want, sol.get('proof_nodes') or 0)
    rec.update({'verified': ok, 'verify_wall_seconds': round(time.time() - t1, 3), 'verify': v})
(d / 'result.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({'syl': syl, 'result': sol.get('result'), 'seconds': sol.get('seconds'), 'mid_calls': sol.get('mid_calls'),
                  'proof_nodes': sol.get('proof_nodes'), 'emit_seconds': sol.get('emit_seconds'), 'verified': rec.get('verified'),
                  'state_kept': sol.get('state_kept'), 'carried_after': sc.state_carried_seconds(d / 'state.tt') if (d / 'state.tt').exists() else None},
                 ensure_ascii=False))
