#!/usr/bin/env python3
"""Check the user's 2026-12-20 lists (main 254 lines, extra 223 lines, 672 pair lines) against the new dictionary
and against compare.py's candidate (words_2964.txt). Writes words_2948.txt (main words + pair words)."""
import sys, json, collections
from pathlib import Path
H = Path(__file__).resolve().parent; G = H.parents[1]
sys.path.insert(0, str(G / 'verifier_v3'))
from verify_v3 import conv  # noqa: E402
def lines(p): return [l.strip().lstrip('\ufeff') for l in open(p, encoding='utf-8') if l.strip()]
def syl(p):
    d = {}
    for l in lines(p):
        s, r = l.split(':', 1); d[s.strip()] = [w.strip() for w in r.split(',') if w.strip()]
    return d
main = syl(G / 'source/list_2026-12-20_main_254.txt'); extra = syl(G / 'source/list_2026-12-20_extra_223.txt')
pairs = [tuple(x.strip() for x in l.split(',')) for l in lines(G / 'source/list_2026-12-20_dolim_pairs_672.txt')]
D = lines(G / 'source/dictionary_2026-12-19_465170.txt'); DS = set(D)
U = set(main) | set(extra); pw = {w for p in pairs for w in p}
by = collections.defaultdict(list)
for w in D:
    if len(w) >= 2: by[w[0]].append(w)
def startwords(s):
    o = list(by.get(s, [])); c = conv(s)
    if c and c != s: o += by.get(c, [])
    return o
bad = [s for d in (main, extra) for s, ws in d.items() if set(ws) != {w for w in startwords(s) if w[-1] in U} - pw]
st = set(pairs)
link = lambda a, b: b[0] in (a[-1], conv(a[-1]))
res = {'lines_not_matching_dictionary': bad, 'pair_asymmetric': [p for p in pairs if (p[1], p[0]) not in st],
       'pair_words_not_in_dictionary': sorted(pw - DS), 'pairs_not_2cycle': [p for p in pairs if not (link(*p) and link(p[1], p[0]))]}
eng = {w for ws in main.values() for w in ws} | pw
mine = set(lines(H / 'words_2964.txt'))
res.update(engine_words=len(eng), only_in_2964=sorted(mine - eng), only_in_upload=sorted(eng - mine))
old = set(lines(G / 'syllables_255.txt')[0].split()) if len(lines(G / 'syllables_255.txt')) == 1 else set(x for l in lines(G / 'syllables_255.txt') for x in l.split())
res.update(main_syllables_added=sorted(set(main) - old), main_syllables_removed=sorted(old - set(main)))
(H / 'words_2948.txt').write_text('\n'.join(sorted(eng)) + '\n', encoding='utf-8')
print(json.dumps(res, ensure_ascii=False, indent=1))
