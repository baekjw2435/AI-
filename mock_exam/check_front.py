#!/usr/bin/env python3
"""Check front-page problems 1-4.
한방 problem: the answer is a depth-1 word of [syllable] in the assigned attack list AND has no reply in the
assigned dictionary; every distractor is in the dictionary, absent from the attack list at every depth, and the
example reply in the explanation really follows it.
한방아님 problem ("다음 중 한방단어가 아닌 것은?"): the answer is in the dictionary, its smallest depth in the attack
list is not 1 (a 공격단어, or absent from the list), and the example reply really follows it; every distractor is a depth-1 word
of the attack list AND has no reply in the dictionary."""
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

SRC = {'표준': ('data/attack_standard_20261220220257.txt', 'standard_words.txt'),
       '복합': ('data/attack_complex_20261220220316.txt', 'words.txt')}
_cache = {}
def load(dic):
    if dic not in _cache:
        a, w = SRC[dic]
        A = parse(H / a)
        mind = {}
        for dd in A.values():
            for d, ws in dd.items():
                for x in ws: mind[x] = min(mind.get(x, 99), d)
        D = [l.strip() for l in open(H.parent / w, encoding='utf-8') if l.strip()]
        st = collections.defaultdict(set)
        for x in D:
            if len(x) >= 2: st[x[0]].add(x)
        _cache[dic] = (A, mind, set(D), st)
    return _cache[dic]

# 한방: (no, dictionary, '한방', syllable, answer, {distractor: example reply})
# 한방아님: (no, dictionary, '한방아님', None, (answer, example reply), [distractors])
PROBLEMS = [
    (1, '표준', '한방', '가', '가뿐', {'가방': '방석', '가수': '수박', '가족': '족발', '가위': '위로'}),
    (2, '복합', '한방', '사', '사이드스텝', {'사과': '과자', '사자': '자동차', '사진': '진주', '사탕': '탕수육'}),
    (3, '표준', '한방아님', None, ('명백', '백조'), ['썰렁', '애틋', '느슨', '마뜩']),
    (4, '복합', '한방아님', None, ('바껕', '껕모습'), ['말해줘', '한번쯤', '등아픔', '빅세븐']),
]
allok = True
for no, dic, kind, syl, ans, wrong in PROBLEMS:
    A, mind, DS, st = load(dic)
    def replies(w):
        t = w[-1]; c = conv(t)
        return st[t] | (st[c] if c and c != t else set())
    if kind == '한방':
        ok = ans in A[syl].get(1, []) and ans in DS and not replies(ans) and ans.startswith(syl)
        counts = []
        for w, r in wrong.items():
            ok &= w.startswith(syl) and w in DS and w not in mind and r in replies(w)
            counts.append(len(replies(w)))
        print(f'problem {no} ({dic} 한방) {"OK" if ok else "FAILED"}: {ans} [depth {mind.get(ans)}, replies 0]; '
              f'distractor replies {min(counts)}-{max(counts)}')
    else:
        ans, r = ans
        ok = ans in DS and mind.get(ans) != 1 and r in replies(ans)
        for w in wrong:
            ok &= w in DS and mind.get(w) == 1 and not replies(w)
        print(f'problem {no} ({dic} 한방 아님) {"OK" if ok else "FAILED"}: {ans} [depth {mind.get(ans)}, '
              f'replies {len(replies(ans))}, e.g. {r}]; distractors {", ".join(wrong)} are depth 1 with 0 replies')
    allok &= ok
sys.exit(0 if allok else 1)
