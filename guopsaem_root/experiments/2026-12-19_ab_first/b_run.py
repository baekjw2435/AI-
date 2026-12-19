"""B: pn/dn of each position itself (player to move), solver_v5 --init 3 --eps 0.5, 1 thread.
 t2: --seconds 2 (tt 128 MB); n200k: --nodes 200000 (tt 64 MB, no time limit in practice). No proofs."""
import json, sys, subprocess, time
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
L = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_labels_v1')
SOLVER = '/home/user/AI-/.work/measure/solver_v5'
M = ModelV3((L.parent / '2026-12-19_testset_v1' / 'words_2942.txt').read_bytes(), 2942)
OUT = Path('b_inputs'); OUT.mkdir(exist_ok=True)
def job(it):
    d = OUT / it['id'].replace(':', '_').replace('/', '_'); d.mkdir(exist_ok=True)
    v, k, u = M.position(it['position']); (d / 'in.txt').write_bytes(M.numeric_input(v, k))
    rec = {'id': it['id']}
    for tag, args in (('t2', ['--seconds', '2', '--tt-mb', '128']), ('n200k', ['--nodes', '200000', '--seconds', '120', '--tt-mb', '64'])):
        t0 = time.time()
        o = subprocess.run([SOLVER, str(d / 'in.txt'), '--threads', '1', '--init', '3', '--eps', '0.5'] + args, capture_output=True, text=True)
        try: s = json.loads(o.stdout.strip().splitlines()[-1])
        except Exception: s = {'result': 'error', 'err': o.stderr[-200:]}
        rec[tag] = {k2: s.get(k2) for k2 in ('result', 'pn', 'dn', 'mid_calls', 'seconds', 'best_group', 'reason')}; rec[tag]['wall'] = round(time.time() - t0, 3)
    return rec
if __name__ == '__main__':
    sel = set(json.load(open('b_positions.json')))
    items = [json.loads(l) for l in open(L / 'labels_v1.jsonl')]
    items = [it for it in items if it['id'] in sel]
    with Pool(3) as p, open('b_pndn.jsonl', 'w') as f:
        for r in p.imap_unordered(job, items, chunksize=2):
            f.write(json.dumps(r, ensure_ascii=False) + '\n'); f.flush()
    print('done', flush=True)
