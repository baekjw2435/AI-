#!/usr/bin/env python3
"""Check a 돌림단어 pair list against the 2,280-word game (2026-12-19).

usage: check_dolim_pairs.py PAIRS.txt WORDS_2280.txt
PAIRS.txt: one "A, B" per line (A then its partner B; each pair appears in both orders).
Checks: symmetry, one partner per word, no overlap with the game list, which pairs ModelV3
cancels by itself (single-source 2-cycles and loop pairs), and the dueum pair condition
(path inferiority, ggeugle docs '두음 법칙 끝말잇기/돌림 단어 쌍 제거') for every pair.
"""
import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'verifier_v3'))
from verify_v3 import ModelV3, conv  # noqa: E402

P = [l.strip().split(', ') for l in Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines() if l.strip()]
W = set(Path(sys.argv[2]).read_text(encoding='utf-8').split())
pw = {x for p in P for x in p}
st = set(map(tuple, P))
print('lines', len(P), 'pairs', len(P) // 2, 'distinct words', len(pw), 'overlap with game list', len(pw & W))
print('asymmetric lines', [p for p in P if (p[1], p[0]) not in st])
print('words with more than one partner', [w for w, n in Counter(a for a, _ in P).items() if n > 1])
F = sorted(W | pw)
M = ModelV3('\n'.join(F).encode(), len(F))
partner = {}
for i, j in M.pairs:
    partner[i] = j; partner[j] = i
loops = set(M.loops)
loop_pairs = [(a, b) for a, b in P if a < b and M.word_group(a) in loops and M.word_group(b) in loops]
model_pairs = [(a, b) for a, b in P if a < b and partner.get(M.word_group(a)) == M.word_group(b)]
rest = [(a, b) for a, b in P if a < b and (a, b) not in loop_pairs and (a, b) not in model_pairs]
print('model cancels: 2-cycles', len(model_pairs), 'loop pairs', len(loop_pairs), 'not by the model', rest)
starts = {w[0] for w in F}


def succ(r):
    return {s for s in (r, conv(r)) if s and s in starts}


ALL = [chr(0xAC00 + i) for i in range(11172)]


def dueum_pair_ok(A, B):
    for end, first in ((B[-1], A[0]), (A[-1], B[0])):
        if first not in succ(end):
            return False
        if not all(succ(end) <= succ(r) for r in ALL if r != end and first in succ(r)):
            return False
    return True


print('pairs failing the dueum pair condition', [(a, b) for a, b in P if a < b and not dueum_pair_ok(a, b)])
for name, m in (('game list', ModelV3(Path(sys.argv[2]).read_bytes(), len(W))), ('game list + pairs', M)):
    cur, cnt, _ = m.position({'initial_syllable': '면', 'history': []})
    core, s = m.normalize(cur, cnt)
    print(name, 'words', len(m.words), '면 normal form: words', sum(core), 'groups', sum(1 for x in core if x))
