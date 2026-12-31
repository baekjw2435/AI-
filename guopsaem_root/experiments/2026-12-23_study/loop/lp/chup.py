"""chup.py 이름 바탕 글자 단어 : 그 글자 자리들에서 그 단어를 낸 답이 이기는 자리와 지는 자리를 가르는 것이 무엇인지(이미 쓴 단어) 센다"""
import sys,collections; import numpy as np; G_,WD=sys.argv[3:5]; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
yy=e.ix[G_]; gw=e.gi[WD]; NN_=len(KS); par=np.concatenate([o.par,d['xpar']]); ks=d['xks']; st=collections.defaultdict(list)
for x in range(n0):
    if Y[x]!=yy or R[x]!=1: continue
    if x not in spl: continue
    for z in K(x):
        if z>=n0 and int(D[z-n0])==gw: st['이김' if V[z]==0 else '짐' if V[z]==1 else '모름'].append((x,int(L[x]),int(V[x])))
print({k:(len(q),'산',sum(t[1] and t[2]<0 for t in q),'푼',sum(t[2]>=0 for t in q)) for k,q in st.items()})
def rows(q): return [set(path(t[0])) for t in q]
a,b,c=(rows(st[k]) for k in ('이김','짐','모름')); F=collections.Counter(g for q in a+b+c for g in q); nm=lambda g:e.g[g][0]
f=lambda q,g: sum(g in s for s in q)/max(1,len(q)); z=sorted(F,key=lambda g:-abs(f(a,g)-f(b,g)))[:26]
for g in z: print(f'  {nm(g)} 이미 씀: 이기는 자리 {f(a,g):.0%} 지는 자리 {f(b,g):.0%} 모르는 자리 {f(c,g):.0%}')
from itertools import combinations
import math
def ent(p): return 0 if p in (0,1) else -p*math.log(p)-(1-p)*math.log(1-p)
def tree(a,b,dep,ind='  '):
    n=len(a)+len(b)
    if dep==0 or not a or not b: print(ind,f'이김 {len(a)} 짐 {len(b)}'); return
    best=min(((sum((len(p)+len(q))/n*ent(len(p)/max(1,len(p)+len(q))) for p,q in (([s for s in a if g in s],[s for s in b if g in s]),([s for s in a if g not in s],[s for s in b if g not in s])) if p or q)),g) for g in F)[1]
    print(ind,'<',nm(best),'씀>'); tree([s for s in a if best in s],[s for s in b if best in s],dep-1,ind+'    '); print(ind,'<',nm(best),'안 씀>'); tree([s for s in a if best not in s],[s for s in b if best not in s],dep-1,ind+'    ')
tree(a,b,3)
