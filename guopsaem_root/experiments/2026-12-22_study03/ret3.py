"""UPPER BOUND, no pruning: ignore word consumption except the loop just played (B gets every word back) -> syllables from which B can force 면 (or a stuck A)."""
from facts2 import *; from dead2 import reduce
def closure(W,label):
    by={}
    for w in W: by.setdefault(w[0],[]).append(w)
    out={s:[w for a in {s,conv(s)} for w in by.get(a,())] for s in {w[-1] for w in W}|{'면'}}; ret=set()
    while True:
        new={y for y in out if y!='면' and y not in ret and any(w[-1]=='면' or all(z[-1] in ret or z[-1]=='면' for z in out[w[-1]] if z!=w) for w in out[y])}
        if not new: break
        ret|=new
    print(label,'되돌릴 수 있는 음절',len(ret),'/',len(out)-1,'| 첫 단어별:',{x:x[-1] in ret for x in out and [w for w in W if w[0]=='면']})
W=reduce(F,'면')[1]; closure(W,'처음'); closure(F,'줄이지 않은 사전')
closure([w for w in W if w not in '면억 억지꾼 꾼둑 둑슨 슨몽 몽탄면'.split()],'꾼 길을 쓴 뒤')
closure([w for w in W if w not in '슨몽'.split()],'슨몽만 쓴 뒤')
