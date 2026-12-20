"""Solve every first move from '학' in the 이지금룰 list: position {initial '학', history [w]} (opponent to move),
one solver_v6 process per word group (--init 3 --eps 0.5, 1 thread, table TT_MB [1024] MB), SECONDS each, 3 at a time.
Every certificate is checked by verify_v4 with all acceptance conditions (solve_common.verify).
usage: run.py SECONDS OUT.jsonl [group ...]"""
import json, sys, subprocess, time, os, collections
from multiprocessing import Pool
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / 'verifier_v3')); sys.path.insert(0, str(H.parents[1] / 'tools'))
from verify_v3 import ModelV3
import solve_common as sc
SOLVER = '/home/user/AI-/.work/fast/solver_v6'
DIC = H / 'words_easygeum_6738.txt'; NW = 6738
M = ModelV3(DIC.read_bytes(), NW)
WORK = Path('/tmp/claude-0/s/277957607726/scratchpad/easy/runs')
SITE_LOSS = {'학예부흥', '학눌', '학상앵', '학용품', '학질병원충', '학력연령', '학생연극'}   # site: 패배로 판별 7
G = collections.defaultdict(list)
for w in sorted(M.words):
    if w[0] == '학': G[M.word_group(w)].append(w)

def job(a):
    g, sec = a
    ws = G[g]; d = WORK / f's{sec}' / f'g{g}'; d.mkdir(parents=True, exist_ok=True)
    pos = {'initial_syllable': '학', 'history': [ws[0]]}
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    v, cnt, used = M.position(pos)
    (d / 'in.txt').write_bytes(M.numeric_input(v, cnt))
    proof = d / 'proof.v4.gz'
    if proof.exists(): proof.unlink()
    cmd = [SOLVER, str(d / 'in.txt'), '--seconds', str(sec), '--tt-mb', os.environ.get('TT_MB', '1024'), '--threads', '1', '--init', '3', '--eps', '0.5',
           '--proof', str(proof), '--proof-format', 'v4']
    t0 = time.time(); r = subprocess.run(cmd, capture_output=True, text=True); wall = time.time() - t0
    lines = [l for l in r.stdout.splitlines() if l.startswith('{"result')]
    s = json.loads(lines[-1]) if lines else {'result': 'error', 'tail': (r.stdout + r.stderr)[-300:]}
    row = {'group': g, 'words': ws, 'end': M.names[M.edges[g][1]], 'site_loss': bool(SITE_LOSS & set(ws)), 'budget': sec,
           'result_opponent': s.get('result'), 'seconds': s.get('seconds'), 'nodes': s.get('nodes'), 'wall': round(wall, 2),
           'proof_nodes': s.get('proof_nodes')}
    if s.get('result') in ('win', 'loss') and proof.exists():
        ok, vr = sc.verify(DIC, NW, d / 'pos.json', proof, d / 'in.txt', 'W' if s['result'] == 'win' else 'L', s.get('proof_nodes') or 0)
        row['verified'] = ok
        row['move'] = ('패' if s['result'] == 'win' else '승') if ok else None
        if not ok: row['verify_detail'] = {k: vr.get(k) for k in ('verified', 'result_for_player_to_move', 'acceptance', 'exit_code', 'error')}
    return row

if __name__ == '__main__':
    sec = sys.argv[1]; out = Path(sys.argv[2])
    gs = [int(x) for x in sys.argv[3:]] or sorted(G, key=lambda g: G[g][0])
    with open(out, 'a') as f, Pool(3) as pool:
        for row in pool.imap_unordered(job, [(g, sec) for g in gs]):
            f.write(json.dumps(row, ensure_ascii=False) + '\n'); f.flush()
            print(row['words'][0], row['result_opponent'], row.get('seconds'), row.get('move'), flush=True)
    print('done', time.strftime('%H:%M:%S'), flush=True)
