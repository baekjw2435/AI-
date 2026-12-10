#!/usr/bin/env python3
"""Size of every position of the clean root segments (2026-12-10): static label and canonical word count.

usage: sizes.py ROUNDS.json DICT WORD_COUNT OUT.json [MIN_LEN]
Same position convention as review.py. Cheap (normalize only, no search); used to order the searches.
"""
import json
from multiprocessing import Pool
from pathlib import Path
import sys

G = Path('/home/user/AI-/guopsaem_root')
sys.path.insert(0, str(G / 'verifier_v3'))
from verify_v3 import ModelV3  # noqa: E402

M = None


def init(dic, n):
    global M
    M = ModelV3(Path(dic).read_bytes(), n)


def one(job):
    r, si = job
    seg = r['root_segments'][si]
    mv = r['moves']
    used = sorted({x['word'] for x in mv[:seg['from']] if x['word'] in M.word_group_key})
    segw = [x['word'] for x in mv[seg['from']:seg['to']]]
    rows = []
    for k in range(seg['from'], seg['to'] + 1):
        pos = {'initial_syllable': seg['start_syllable'], 'history': segw[:k - seg['from']], 'initial_used_words': used}
        try:
            cur, cnt, _ = M.position(pos)
            core, st = M.normalize(cur, cnt)
            rows.append({'k': k, 'static': st, 'core_words': sum(core) if st == -1 else 0})
        except Exception as e:  # noqa: BLE001
            rows.append({'k': k, 'error': str(e)[:120]})
    return {'match_id': r['match_id'], 'round': r['round'], 'seg': si, 'from': seg['from'], 'to': seg['to'],
            'round_moves': len(mv), 'loser': r['loser'], 'rows': rows}


def main():
    rounds, dic, n, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    min_len = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    R = json.loads(Path(rounds).read_text(encoding='utf-8'))['rounds']
    jobs = [(r, i) for r in R if not r['skill_mode'] and not r['letter_ban_mode']
            for i, s in enumerate(r['root_segments']) if s['length'] >= min_len]
    with Pool(3, initializer=init, initargs=(dic, n)) as p:
        res = p.map(one, jobs, chunksize=4)
    Path(out).write_text(json.dumps(res, ensure_ascii=False) + '\n', encoding='utf-8')
    print('segments', len(res), 'positions', sum(len(x['rows']) for x in res))


if __name__ == '__main__':
    main()
