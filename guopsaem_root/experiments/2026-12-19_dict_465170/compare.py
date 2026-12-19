#!/usr/bin/env python3
"""New game dictionary (2026-12-19, 465,170 words) vs the 2,942-word engine list.
Rule of the 255 syllable lines (checked: reproduces 2,280 list + the in-set pair words): a word belongs to the
line of syllable s when it starts with s (or the dueum form of s) and its last syllable is one of the 255.
usage: python3 compare.py  (writes new_words.txt, words_2964.txt, impact.json next to this file)"""
import sys, json, collections
from pathlib import Path
H = Path(__file__).resolve().parent; G = H.parents[1]
sys.path.insert(0, str(G / 'verifier_v3'))
from verify_v3 import ModelV3, conv  # noqa: E402
def load(p): return [l.strip().lstrip('\ufeff') for l in open(p, encoding='utf-8') if l.strip()]
D = set(load(G / 'source/dictionary_2026-12-19_465170.txt'))
S = set(x for l in load(G / 'syllables_255.txt') for x in l.split())
S281 = set(x for l in load(G / 'site/syllables_281.txt') for x in l.split())
W2280 = set(load(G / 'words_2280.txt')); W2942 = set(load(G / 'experiments/2026-12-19_testset_v1/words_2942.txt'))
pairs = W2942 - W2280
st = S | {conv(s) for s in S if conv(s)}
C = {w for w in D if len(w) >= 2 and w[0] in st and w[-1] in S}
new = sorted(C - W2942)
out = {'dictionary_words': len(D), 'list_words_missing_from_dictionary': sorted(W2942 - D),
       'closure_words': len(C), 'closure_minus_2280': len(C - W2280), 'closure_pair_words': len(C & pairs),
       '2280_not_in_closure': sorted(W2280 - C), 'new_words': new}
W1 = sorted(W2942 | set(new))
(H / 'new_words.txt').write_text('\n'.join(new) + '\n', encoding='utf-8')
(H / 'words_2964.txt').write_text('\n'.join(W1) + '\n', encoding='utf-8')
M0 = ModelV3('\n'.join(sorted(W2942)).encode(), len(W2942)); M1 = ModelV3('\n'.join(W1).encode(), len(W1))
out['model'] = {'2942': [len(M0.keys), len(M0.edges)], str(len(W1)): [len(M1.keys), len(M1.edges)]}
rows = {}
for s in sorted(S281):
    r = []
    for M in (M0, M1):
        cur, cnt, _ = M.position({'initial_syllable': s, 'history': []})
        core, sta = M.normalize(cur, cnt)
        r.append({'static': sta, 'core_words': sum(core) if sta == -1 else 0, 'first_words': sum(cnt[g] for g in M.available[cur])})
    rows[s] = r
out['start_positions_changed'] = sum(1 for r in rows.values() if r[0] != r[1])
out['first_words_changed'] = {s: [r[0]['first_words'], r[1]['first_words']] for s, r in rows.items() if r[0]['first_words'] != r[1]['first_words']}
X26 = S281 - S; P = set(pairs)
cand = [w for w in D if len(w) >= 2 and w not in P and ((w[0] in st and w[-1] in X26) or (w[0] in X26 and w[-1] in S))]
out['S_X26_words_not_in_pair_list'] = len(cand)
(H / 'impact.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({k: v for k, v in out.items() if k != 'first_words_changed'}, ensure_ascii=False))
print('first words changed:', out['first_words_changed'])
