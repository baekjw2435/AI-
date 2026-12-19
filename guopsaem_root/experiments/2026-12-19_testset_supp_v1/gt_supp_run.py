#!/usr/bin/env python3
"""Ground truth for the supplementary set testset_supp_v1 (2026-12-19).
Every legal move group: solve the next position with solver_v5 (--init 3 --eps 0.5, 30 s, 512 MB, 1 thread,
v4 proof, --emit-seconds 30), then verify_v4 with all acceptance conditions (solve_common.verify).
argv[1] = hard end (epoch s, start + 60 min). No job starts after hard end - 90 s; a solver still running at the
hard end is stopped (status not_finished_time_limit)."""
import json, sys, time, subprocess
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/tools')
from verify_v3 import ModelV3
import solve_common as sc
HERE = Path(__file__).resolve().parent
DIC = HERE / 'words_2942.txt'; NW = 2942
SOLVER = '/home/user/AI-/.work/measure/solver_v5'
ARGS = ['--seconds', '30', '--tt-mb', '512', '--threads', '1', '--init', '3', '--eps', '0.5',
        '--proof-format', 'v4', '--emit-seconds', '30']
HARD = float(sys.argv[1]); START_DEADLINE = HARD - 90
OUT = HERE / 'run'
M = None
def init():
    global M
    M = ModelV3(DIC.read_bytes(), NW)
def job(j):
    pid, ci, child = j
    d = OUT / pid / f"{ci:02d}"
    rec = {'position': pid, 'child': ci, 'group': child['group'], 'words': child['words'], 'target': child['target']}
    if time.time() > START_DEADLINE:
        rec['status'] = 'not_run_time_limit'; return rec
    d.mkdir(parents=True, exist_ok=True)
    pos = child['pos']
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    v, cnt, used = M.position(pos)
    (d / 'in.txt').write_bytes(M.numeric_input(v, cnt))
    core, st = M.normalize(v, cnt)
    rec.update({'child_vertex': M.names[v], 'child_static': st, 'child_core_words': sum(core) if st == -1 else 0,
                'child_legal_groups': sum(1 for g in M.available[v] if cnt[g] > 0),
                'child_legal_words': sum(cnt[g] for g in M.available[v] if cnt[g] > 0)})
    t0 = time.time(); rec['t_start'] = round(t0, 1)
    try:
        out = subprocess.run([SOLVER, str(d / 'in.txt')] + ARGS + ['--proof', str(d / 'proof.v4.gz')],
                             capture_output=True, text=True, timeout=max(1.0, HARD - t0))
    except subprocess.TimeoutExpired:
        rec['status'] = 'not_finished_time_limit'; rec['t_end'] = round(time.time(), 1); return rec
    rec['solver_wall'] = round(time.time() - t0, 3)
    try: sol = json.loads(out.stdout.strip().splitlines()[-1])
    except Exception: sol = {'result': 'error', 'stderr': out.stderr[-300:]}
    rec['solver'] = sol
    res = sol.get('result')
    rec['status'] = 'unknown'
    if res in ('win', 'loss'):
        if sol.get('proof_error') or not (d / 'proof.v4.gz').exists():
            rec['status'] = 'proof_failed'
        else:
            t1 = time.time()
            ok, vr = sc.verify(DIC, NW, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt', 'W' if res == 'win' else 'L', sol.get('proof_nodes') or 0)
            rec['verify_wall'] = round(time.time() - t1, 3)
            rec['verify'] = {k: vr.get(k) for k in ('verified', 'result_for_player_to_move', 'state_storage', 'proof_sha256', 'acceptance', 'exit_code', 'error')}
            rec['status'] = 'verified' if ok else 'verify_rejected'
            if ok: rec['move_value'] = 'W' if res == 'loss' else 'L'
    rec['t_end'] = round(time.time(), 1)
    return rec
def main():
    T = json.loads((HERE / 'testset_supp_v1.json').read_text(encoding='utf-8'))
    order = sorted(T, key=lambda p: (int(p['id'].split('-')[1]), p['bin']))
    jobs = [(p['id'], ci, ch) for p in order for ci, ch in enumerate(p['children'])]
    with Pool(3, initializer=init) as pool, open(HERE / 'results.jsonl', 'a', encoding='utf-8') as f:
        for r in pool.imap(job, jobs):
            f.write(json.dumps(r, ensure_ascii=False) + '\n'); f.flush()
    print('done', flush=True)
if __name__ == '__main__':
    main()
