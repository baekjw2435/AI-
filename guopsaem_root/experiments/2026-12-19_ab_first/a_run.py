"""A: 2 s total search budget per position, all legal moves of the 42 test positions (v1 15 + supp 27).
solver_v6 --multi-out (one process per position, 1 thread); every emitted proof is checked by verify_v4
through solve_common.verify (all acceptance conditions). Writes a_results.jsonl (one line per variant x position)."""
import json, sys, subprocess, time, os
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_proof_labels')
import common as C
E = Path('/home/user/AI-/.work/research/guopsaem_root/experiments')
SOLVER = '/home/user/AI-/.work/fast/solver_v6'
OUT = Path('/tmp/claude-0/s/277957607726/scratchpad/ab/a_out' + os.environ.get('A_BUDGET', ''))
VARIANTS = {
    'V0': ['--init', '1', '--eps', '0.25', '--alloc', 'equal', '--share', '0'],
    'V1': ['--init', '3', '--eps', '0.5', '--alloc', 'equal', '--share', '0'],
    'V2': ['--init', '3', '--eps', '0.5', '--alloc', 'iter', '--share', '0'],
    'V3': ['--init', '3', '--eps', '0.5', '--alloc', 'equal', '--share', '1'],
    'V4': ['--init', '3', '--eps', '0.5', '--alloc', 'iter', '--share', '1'],
}
BUDGET = os.environ.get('A_BUDGET', '2')
COMMON = ['--budget', BUDGET, '--tt-mb', '64', '--threads', '1', '--proof-format', 'v4', '--slice0', '0.02', '--emit-each', '10']

POS = {}
for name, src in (('2026-12-19_testset_v1/testset_v1.json', 'v1'), ('2026-12-19_testset_supp_v1/testset_supp_v1.json', 'supp')):
    for p in json.load(open(E / name)):
        POS[src + ':' + p['id']] = p
GT = {}
for l in open(E / '2026-12-19_labels_v1/labels_v1.jsonl'):
    r = json.loads(l)
    if r['id'] in POS:
        GT[r['id']] = {m['group']: m['value'] for m in r['moves']}


def job(a):
    var, pid = a
    p = POS[pid]
    d = OUT / var / pid.replace(':', '_')
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob('g*.v4.gz'):
        f.unlink()
    v, cnt, used = C.M.position(p['position'])
    inp = d / 'parent_in.txt'
    inp.write_bytes(C.M.numeric_input(v, cnt))
    t0 = time.time()
    r = subprocess.run([SOLVER, str(inp), '--multi-out', str(d)] + VARIANTS[var] + COMMON, capture_output=True, text=True)
    solver_wall = time.time() - t0
    lines = [json.loads(x) for x in r.stdout.splitlines() if x.startswith('{')]
    summ = [x for x in lines if x.get('summary')]
    kids = {x['g']: x for x in lines if not x.get('summary')}
    words = {c['group']: c['words'] for c in p['children']}
    rows = []
    tv = time.time()
    for g, w in words.items():
        k = kids.get(g)
        row = {'g': g, 'gt': GT[pid].get(g, '?'), 'in_solver': k is not None}
        if k:
            row.update({x: k.get(x) for x in ('stat', 'result', 'search_seconds', 'proof_nodes', 'emit_seconds', 'proof_error')})
            if k['result'] in ('win', 'loss') and k.get('proof'):
                cd = d / ('c%d' % g)
                cd.mkdir(exist_ok=True)
                pos = dict(p['position']); pos['history'] = [w[0]]
                (cd / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
                cv, ccnt, _ = C.M.position(pos)
                (cd / 'in.txt').write_bytes(C.M.numeric_input(cv, ccnt))
                os.replace(k['proof'], cd / 'proof.v4.gz')
                t1 = time.time()
                ok, vr = C.verify(cd, 'W' if k['result'] == 'win' else 'L', k.get('proof_nodes') or 0)
                row['verify_seconds'] = time.time() - t1
                row['verified'] = ok
                if not ok:
                    row['verify_detail'] = vr
                row['move_value'] = 'L' if k['result'] == 'win' else 'W'
        rows.append(row)
    verify_wall = time.time() - tv
    extra = sorted(set(kids) - set(words))
    return {'variant': var, 'position': pid, 'exit': r.returncode, 'stderr': r.stderr[-300:],
            'solver_wall': solver_wall, 'verify_wall': verify_wall, 'summary': summ[0] if summ else None,
            'extra_solver_groups': extra, 'moves': rows}


if __name__ == '__main__':
    out = Path(sys.argv[1])
    jobs = [(v, pid) for pid in POS for v in VARIANTS]
    with open(out, 'w') as f, Pool(3) as pool:
        for res in pool.imap_unordered(job, jobs):
            f.write(json.dumps(res, ensure_ascii=False) + '\n'); f.flush()
    print('done', time.strftime('%H:%M:%S'), flush=True)
