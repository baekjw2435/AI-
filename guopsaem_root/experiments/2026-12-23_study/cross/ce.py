# 가장 작은 반례: 점 0=면. p:0->1, q:0->2. 다른 단어는 다중 간선. {p}만 A패, {q}만 A패, 둘 다면 A승
import itertools,functools,sys
def win(edges):
    E=tuple(edges)
    @functools.lru_cache(None)
    def f(s,mask):
        for i,(a,b) in enumerate(E):
            if a==s and not mask>>i&1 and not f(b,mask|1<<i): return True
        return False
    return f(0,0)
def search(n,k):
    arcs=[(a,b) for a in range(1,n) for b in range(n)]
    out=[]
    for tgt in ((1,2),(1,1)):
        if tgt[1]>=n: continue
        p,q=(0,tgt[0]),(0,tgt[1])
        for es in itertools.combinations_with_replacement(arcs,k):
            if win((p,)+es) or win((q,)+es): continue
            if win((p,q)+es): out.append((p,q)+es)
    return out
for k in range(1,7):
    for n in range(2,5):
        r=search(n,k)
        if r: print('나머지 단어',k,'점',n,len(r),r[:4]); break
    if r: break
    print(k,'없음',flush=True)
