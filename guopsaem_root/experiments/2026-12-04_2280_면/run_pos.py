#!/usr/bin/env python3
"""One position of the 면벚 branch (2026-11-30): search, certificate v4 if solved, verify_v4.

usage: [PROVEN_DIR=DIR/proven] run_pos.py DICT WORD_COUNT DIR SECONDS TT_MB KEEP
DIR holds pos.json and in.txt. One solver_v5 call (search limit SECONDS), saved state DIR/state.tt (KEEP entries with
the most work) kept when undecided. With PROVEN_DIR, the proven records in PROVEN_DIR/merged.pc are loaded as search
hints (hints only: certificates are rebuilt and verified). A solved position is verified with verify_v4 (all
acceptance conditions of solve_common.verify). Writes DIR/result.json.
"""
import json
import sys
import time
from pathlib import Path

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'tools'))
import solve_common as sc  # noqa: E402


DIC, N = Path(sys.argv[1]), int(sys.argv[2])
d, seconds, ttmb, keep = Path(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
t0 = time.time()
sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', seconds, ttmb, tt=d / 'state.tt', log=d / 'solver.log',
               keep_unknown=True, tt_save_max=keep)
rec = {'position': json.loads((d / 'pos.json').read_text(encoding='utf-8')), 'dictionary': str(DIC),
       'search_limit_seconds': seconds, 'tt_mb': ttmb, 'keep': keep, 'solver_wall_seconds': round(time.time() - t0, 3),
       'solver': sol}
if sol.get('result') in ('win', 'loss') and (d / 'proof.v4.gz').exists():
    want = 'W' if sol['result'] == 'win' else 'L'
    t1 = time.time()
    ok, v = sc.verify(DIC, N, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt', want, sol.get('proof_nodes') or 0)
    rec.update({'verified': ok, 'verify_wall_seconds': round(time.time() - t1, 3), 'verify': v})
(d / 'result.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({'result': sol.get('result'), 'seconds': sol.get('seconds'), 'mid_calls': sol.get('mid_calls'),
                  'proof_nodes': sol.get('proof_nodes'), 'emit_seconds': sol.get('emit_seconds'),
                  'verified': rec.get('verified'), 'state_kept': sol.get('state_kept')}, ensure_ascii=False))
