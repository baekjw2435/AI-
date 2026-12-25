"""paths.py 글자 : 그 글자가 규칙만으로 이기게 만들려면 어떤 단어를 막아야 하는지(값싼 차례)"""
import sys,functools; sys.path[:0]=['.','lp','cross']
from naive import W as WW,acc
S=sorted({c for w in WW for c in acc[w]}|{w[-1] for w in WW}); out={s:[] for s in S}; inn={s:[] for s in S}
for w in WW:
    for c in set(acc[w]): out[c].append(w)
    inn[w[-1]].append(w)
INF=(10**6,())
def add(a,b): t=tuple(sorted(set(a[1])|set(b[1]))); return (len(t),t)
@functools.lru_cache(None)
def cL(y,d,ban):
    if not out[y]: return (0,())
    r=(0,())
    for w in out[y]:
        z=w[-1]
        o=(1,(w,))
        if d>0 and z!=y and z not in ban:
            c=cW(z,d-1,ban|{y},w)
            if c[0]<1 or (c[0]<=6 and len(set(c[1])-set(r[1]))<=1): o=c
            elif c[0]<=6: o=min(o,c,key=lambda t:len(set(t[1])-set(r[1])))
        r=add(r,o)
        if r[0]>14: return INF
    return r
@functools.lru_cache(None)
def cW(z,d,ban,frm):
    lp=[w for w in out[z] if w[-1]==z]; best=INF
    if len(lp)%2==1:
        k=[w for w in inn[z] if w not in lp and w!=frm]
        if len(k)<14: best=(len(k),tuple(sorted(k)))
    if d>0:
        for w in out[z]:
            u=w[-1]
            if u==z or u in ban: continue
            c=cL(u,d-1,ban|{z})
            if c[0]<best[0]: best=c
    return best
x=sys.argv[1]; R=[]
if len(sys.argv)>2:
    for y in sys.argv[2]: print(y,"L로 만들기",[cL(y,d,frozenset(x)) for d in (1,2,3)][-1],"W로 만들기",cW(y,3,frozenset(x),""))
    sys.exit()
for w in out[x]:
    if w[-1]==x: continue
    for d in (1,2,3):
        c=cL(w[-1],d,frozenset(x))
        if c[0]<15: R.append((c[0],w,d,' '.join(c[1])))
seen=set()
for r in sorted(R):
    if (r[1],r[3]) in seen: continue
    seen.add((r[1],r[3])); print(r[0],r[1],'나감',len(out[r[1][-1]]),':',r[3][:170])
