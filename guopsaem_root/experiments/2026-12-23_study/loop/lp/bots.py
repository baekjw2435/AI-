"""bots.py 이름 바탕 : 아직 못 푼 바닥 자리의 수순을 보인다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); tdo=set(d['tdo'].tolist())
kid=lambda x:[int(z) for z in KN[KS[x]:KS[x]+KL[x]] if V[z]<0]
T=set(); st=[o.root]
while st:
    x=st.pop()
    if x in T or V[x]>=0: continue
    T.add(x)
    if x in tdo or not kid(x): st+=kid(x)
B=[x for x in T if not kid(x)]; P={}; 
for x in B: P[x]=[e.g[g][0] for g in path(x)]
B.sort(key=lambda x:(e.S[Y[x]],P[x])); com=None
c=collections.Counter(w for x in B for w in set(P[x])); al=[w for w in c if c[w]==len(B)]; print('바닥',len(B),'모두가 쓴 단어',len(al),' '.join(al)[:300]); print('길이',sorted(len(P[x]) for x in B))
k2=[(w,k) for w,k in c.most_common() if k<len(B)][:30]; print('자주 쓰인 단어',k2)
for x in B: print(e.S[Y[x]],'LW'[R[x]],f'{TR[x]:.1f}','자리' if x<n0 else '나눔',len(P[x]),' '.join(w for w in P[x][-9:]))
