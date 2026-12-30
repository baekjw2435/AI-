"""deepest.py 이름 바탕 : 지금 파고 있는 뿌리에서 증명수가 가장 작은 길을 따라 내려가며 갈래마다 상태를 보인다"""
import sys,os; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); P=dict(zip(d['pvk'].tolist(),d['pvv'].tolist())) if 'pvk' in d else {}
K=lambda x:[int(z) for z in KN[KS[x]:KS[x]+KL[x]]]; W=lambda x:e.g[path(x)[-1]][0] if len(path(x)) else ''
from functools import lru_cache
sys.setrecursionlimit(10000); mem={}
def pn(x):
    if V[x]>=0: return 0.0
    if x in mem: return mem[x]
    if x not in spl: r=P.get(x,3.0)
    else:
        q=[pn(z) for z in K(x) if V[z]<0]; r=(min(q) if R[x] else sum(q)) if q else 0
    mem[x]=r; return r
for x in sorted((x for x in spl if x<n0 and V[x]<0),key=pn)[:int(os.environ.get('N','6'))]:
    p=[e.g[g][0] for g in path(x)]; print('##',e.S[Y[x]],'LW'[R[x]],round(pn(x),1),' '.join(p[-6:]))
    d_=0
    while x in spl and d_<14:
        q=sorted([(pn(z),z) for z in K(x) if V[z]<0],reverse=not R[x])
        if not q: break
        print('  '*d_,'LW'[R[x]],f'{len(q)}/{KL[x]}',' '.join(f'{W(z)}:{v:.1f}{"" if z in spl else "·"}' for v,z in q[:7])); x=q[0][1]; d_+=1
