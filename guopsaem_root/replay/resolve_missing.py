#!/usr/bin/env python3
"""Rebuild missing turning-point certificates of a step_up.py run (2026-12-10).

usage: PROVEN_DIR=... resolve_missing.py STEP.json DICT WORD_COUNT WORK [--cap S]
step_up.py before the fix kept only the later position of each turning point; the earlier one (P_k, a win for
the player who moved) was deleted when the next position up was not also a win. This re-solves each such P_k from
its pos.json with the same limit, checks it with verify_v4 and adds the record under 'rebuilt' in STEP.json.
"""
import argparse
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import step_up  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('step'); ap.add_argument('dict'); ap.add_argument('n', type=int); ap.add_argument('work')
    ap.add_argument('--cap', type=float, default=30.0)
    a = ap.parse_args()
    step_up.init(a, time.time() + 10 ** 6)
    d = json.loads(Path(a.step).read_text(encoding='utf-8'))
    for s in d['segments']:
        for t in s['turning_points']:
            k = t['ply'] - 1
            for kk in (k, k + 1):
                p = Path(a.work) / s['key'] / f'p{kk}'
                if (p / 'proof.v4.gz').exists():
                    continue
                pos = json.loads((p / 'pos.json').read_text(encoding='utf-8'))
                rec = step_up.search(p, pos)
                old = s['results'][str(kk)]
                same = rec.get('verified') and rec['result'] == old['result']
                s.setdefault('rebuilt', {})[str(kk)] = rec
                print(s['key'], kk, old['result'], '->', rec['result'], 'verified' if rec.get('verified') else 'NOT verified',
                      'same' if same else 'DIFFERENT', flush=True)
    Path(a.step).write_text(json.dumps(d, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
