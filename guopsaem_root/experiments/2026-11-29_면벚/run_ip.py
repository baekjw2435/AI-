#!/usr/bin/env python3
"""면 → 면벚 → 벚꽃잎 (forced) → the first 면 receiver to move at 잎 (2026-11-29, Astra's plan).

usage: PROVEN_DIR=WORK/proven run_ip.py WORK SECONDS TT_MB KEEP
One solver_v5 call on WORK/p_ip.txt (search limit SECONDS, certificate v4 if solved), saved state WORK/p_ip/state.tt
(KEEP entries with the most work) kept when undecided. Search hints: the proven records exported from the basic 면
state guop3683-states-2026-11-29-s5 (PROVEN_DIR/merged.pc; hints only, certificates are rebuilt and verified).
A solved position is verified with verify_v4 (all acceptance conditions). Writes WORK/p_ip/result.json.
"""
import json
import sys
import time
from pathlib import Path

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'tools'))
import solve_common as sc  # noqa: E402

DIC = G / 'words_3683.txt'
work, seconds, ttmb, keep = Path(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
d = work / 'p_ip'; d.mkdir(exist_ok=True)
t0 = time.time()
sol = sc.solve(work / 'p_ip.txt', d / 'proof.v4.gz', seconds, ttmb, tt=d / 'state.tt', log=d / 'solver.log',
               keep_unknown=True, tt_save_max=keep)
rec = {'position': json.loads((work / 'p_ip.json').read_text(encoding='utf-8')), 'dictionary': str(DIC),
       'search_limit_seconds': seconds, 'tt_mb': ttmb, 'keep': keep, 'solver_wall_seconds': round(time.time() - t0, 3),
       'solver': sol}
if sol.get('result') in ('win', 'loss') and (d / 'proof.v4.gz').exists():
    want = 'W' if sol['result'] == 'win' else 'L'
    t1 = time.time()
    ok, v = sc.verify(DIC, 3683, work / 'p_ip.json', d / 'proof.v4.gz', work / 'p_ip.txt', want, sol.get('proof_nodes') or 0)
    rec.update({'verified': ok, 'verify_wall_seconds': round(time.time() - t1, 3), 'verify': v})
(d / 'result.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({'result': sol.get('result'), 'seconds': sol.get('seconds'), 'mid_calls': sol.get('mid_calls'),
                  'proof_nodes': sol.get('proof_nodes'), 'emit_seconds': sol.get('emit_seconds'),
                  'verified': rec.get('verified'), 'state_kept': sol.get('state_kept')}, ensure_ascii=False))
