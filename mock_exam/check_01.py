#!/usr/bin/env python3
"""Check problem 1: answer is a depth-1 (한방) word of [가] in the standard attack list and has no reply in the
standard dictionary; distractors are standard words, not attack words, and have the example replies."""
import re, sys, collections
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / 'guopsaem_root' / 'verifier_v3'))
from verify_v3 import conv  # noqa: E402
def parse(p):
    d = collections.defaultdict(dict); cur = None
    for l in open(p, encoding='utf-8'):
        l = l.strip()
        if not l: continue
        m = re.match(r'\[(.+)\]$', l)
        if m: cur = m.group(1); continue
        k, ws = l.split(':', 1); d[cur][int(k.split()[1])] = [w.strip() for w in ws.split(',') if w.strip()]
    return d
A = parse(H / 'data/attack_standard_20261220220257.txt')
atk = {w for dd in A.values() for ws in dd.values() for w in ws}
D = [l.strip() for l in open(H.parent / 'standard_words.txt', encoding='utf-8') if l.strip()]
DS = set(D); st = collections.defaultdict(set)
for w in D:
    if len(w) >= 2: st[w[0]].add(w)
def replies(w):
    t = w[-1]; c = conv(t)
    return st[t] | (st[c] if c and c != t else set())
ans, wrong = '가뿐', {'가방': '방석', '가수': '수박', '가족': '족발', '가위': '위로'}
ok = ans in A['가'].get(1, []) and ans in DS and not replies(ans)
for w, r in wrong.items():
    ok &= w in DS and w not in atk and r in replies(w)
print('problem 1 OK' if ok else 'problem 1 FAILED')
sys.exit(0 if ok else 1)
