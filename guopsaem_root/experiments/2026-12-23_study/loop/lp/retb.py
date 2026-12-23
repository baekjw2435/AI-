"""되돌리기 제한의 막은 단어 모음. free=풀어 준 단어"""
import sys,collections; sys.path[:0]=['.','lp']; from naive import W as WW,acc; from mkq import *
R면={y for w in WW if w[-1]=='면' for y in acc[w]}; BAN0={w for w in WW if w[-1]!='면' and w[-1] in R면}
ex=collections.defaultdict(list); [ex[y].append(w) for w in WW for y in acc[w]]
ONLY={w for y in ex if all(w in BAN0 for w in ex[y]) for w in ex[y]}   # 막힌 답뿐인 글자
USED=set().union(*[{l.split()[2] for l in open(f) if l[0]=='M'} for f in ('lp/r10.wit','lp/r9.wit')])&BAN0
def ban(free=()): return BAN0-ONLY-USED-set(free)
