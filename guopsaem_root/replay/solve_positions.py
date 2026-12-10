#!/usr/bin/env python3
"""Solve a short list of named positions and check them with verify_v4 (2026-12-10).

usage: solve_positions.py DICT WORD_COUNT WORK LIST.json [--cap S] [--workers W] [--tt-mb MB]
LIST.json: [{"name": ..., "initial_syllable": ..., "history": [...], "initial_used_words": [...]}, ...]
Each position goes to WORK/<name>/ (pos.json, in.txt, proof.v4.gz); results to WORK/results.json.
"""
import argparse
import json
from multiprocessing import Pool
from pathlib import Path
import sys

G = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(G / 'verifier_v3')); sys.path.insert(0, str(G / 'tools'))
from verify_v3 import ModelV3  # noqa: E402
import solve_common as sc  # noqa: E402

A = M = GW = None


def init(a):
    global A, M, GW
    A = a
    M = ModelV3(Path(a.dict).read_bytes(), a.n)
    GW = {}
    for w in M.words:
        GW.setdefault(M.word_group(w), []).append(w)


def one(p):
    d = Path(A.work) / p['name']
    d.mkdir(parents=True, exist_ok=True)
    pos = {k: p[k] for k in ('initial_syllable', 'history', 'initial_used_words') if k in p}
    (d / 'pos.json').write_bytes(json.dumps(pos, ensure_ascii=False).encode('utf-8'))
    cur, cnt, used = M.position(pos)
    core, st = M.normalize(cur, cnt)
    (d / 'in.txt').write_bytes(M.numeric_input(cur, cnt))
    sol = sc.solve(d / 'in.txt', d / 'proof.v4.gz', A.cap, A.tt_mb)
    rec = {'name': p['name'], 'at': M.names[cur], 'static': st, 'core_words': sum(core) if st == -1 else 0,
           'result': sol.get('result'), 'seconds': sol.get('seconds')}
    if rec['result'] in ('win', 'loss') and (d / 'proof.v4.gz').exists():
        ok, v = sc.verify(Path(A.dict), A.n, d / 'pos.json', d / 'proof.v4.gz', d / 'in.txt',
                          'W' if rec['result'] == 'win' else 'L', sol.get('proof_nodes') or 0)
        rec.update({'verified': ok, 'proof_sha256': v.get('proof_sha256'), 'proof_nodes': sol.get('proof_nodes')})
        g = sol.get('best_group')
        if rec['result'] == 'win' and g is not None and g >= 0:
            rec['winning_words'] = sorted(w for w in GW.get(g, []) if w not in used)
    (d / 'result.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dict'); ap.add_argument('n', type=int); ap.add_argument('work'); ap.add_argument('list')
    ap.add_argument('--cap', type=float, default=30.0); ap.add_argument('--workers', type=int, default=3)
    ap.add_argument('--tt-mb', type=int, default=1024)
    a = ap.parse_args()
    P = json.loads(Path(a.list).read_text(encoding='utf-8'))
    out = []
    with Pool(a.workers, initializer=init, initargs=(a,)) as pool:
        for r in pool.imap_unordered(one, P):
            print(json.dumps(r, ensure_ascii=False), flush=True)
            out.append(r)
    Path(a.work, 'results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
