"""srcs6.py 이름 바탕 : 바탕 증명에서 '아래에 못 푼 바탕 자리가 없는' 못 푼 자리(샘)를 글자별로 세고, 샘 하나가 풀릴 때 따라 풀릴 자리 수를 어림한다"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); P=o.ptr; K0=o.kn
nm=lambda x:e.S[Y[x]]+('W' if R[x] else 'L')
Z=[x for x in range(n0) if L[x] and V[x]<0]; zs=set(Z); ch={x:[int(z) for z in K0[P[x]:P[x+1]] if V[z]<0] for x in Z}
src=[x for x in Z if not ch[x]]; print('남은',len(Z),'샘',len(src),collections.Counter(map(nm,src)).most_common(25))
tp={int(x):i for i,x in enumerate(o.topo[o.topo>=0])}; Z.sort(key=lambda x:-len(path(x))); lay={}
for x in Z: lay[x]=1+max((lay.get(z,0) for z in ch[x]),default=-1)
print('층별',sorted(collections.Counter(lay.values()).items()))
for h in range(0,9): print(h,collections.Counter(nm(x) for x in Z if lay[x]==h).most_common(12))
import random; random.seed(3)
for x in random.sample(src,min(8,len(src))): print(nm(x),len(path(x)),'…'+' '.join(e.g[g][0] for g in path(x)[-8:]))
par=collections.defaultdict(list)
for x in Z:
    for z in ch[x]: par[z].append(x)
def up(x):      # 이 샘만 있어도 막히는 위 자리 수
    s={x}; q=[x]
    while q:
        for p in par[q.pop()]:
            if p not in s: s.add(p); q.append(p)
    return len(s)
print('샘마다 위에 매달린 수',sorted((up(x) for x in src),reverse=True)[:30])
