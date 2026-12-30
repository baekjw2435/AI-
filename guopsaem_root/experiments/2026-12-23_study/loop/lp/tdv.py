"""tdv.py 이름 바탕 : 위에서 내려온 자리(tdo)의 짜임을 본다: 층마다 몇 개인지, 바닥이 무엇인지, 바닥 하나를 풀면 위가 얼마나 풀리는지"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); tdo=set(d['tdo'].tolist())
kid=lambda x:[int(z) for z in KN[KS[x]:KS[x]+KL[x]] if V[z]<0]
T=set(); st=[o.root]
while st:      # 뿌리에서 못 푼 자식만 따라 내려가되, 연 자리만 펼친다
    x=st.pop()
    if x in T or V[x]>=0: continue
    T.add(x)
    if x in tdo or not kid(x): st+=kid(x)
T2=T; B=[x for x in T2 if not kid(x)]; F=[x for x in T2 if kid(x) and x not in tdo]; print('산 자리',len(T2),'바닥',len(B),'아직 안 연 것',len(F))
H={}
def h(x):
    s=[x]
    while s:
        y=s[-1]
        if y in H: s.pop(); continue
        q=[z for z in kid(y) if z in T2] if y in tdo else []; m=[z for z in q if z not in H]
        if m: s+=m; continue
        H[y]=1+max([H[z] for z in q],default=-1); s.pop()
    return H[x]
for x in T2: h(x)
c=collections.Counter(H.values()); print('층',max(c),' '.join(f'{k}:{c[k]}' for k in sorted(c))[:400]); print('자식 수',collections.Counter(min(9,len(kid(x))) for x in T2 if R[x]==0).most_common(),'우리',collections.Counter(len(kid(x)) for x in T2 if R[x]==1).most_common(4))
print('바닥 시험 시간',sorted(collections.Counter(round(float(TR[x]),2) for x in B).items())); print('바닥 글자',[(e.S[y],r,k) for (y,r),k in collections.Counter((int(Y[x]),int(R[x])) for x in B).most_common(14)])
need={x:sum(z in T2 for z in kid(x)) for x in T2}; pa=collections.defaultdict(list)
for x in T2:
    if x in tdo:
        for z in kid(x):
            if z in T2: pa[z].append(x)
def gain(b):      # b 가 풀리면 아래가 모두 풀리는 자리 수(위로 이어서)
    n=dict(); s=[b]; k=0
    while s:
        x=s.pop()
        for p in pa[x]:
            n[p]=n.get(p,need[p])-1
            if n[p]==0: k+=1; s.append(p)
    return k
g=sorted(((gain(b),b) for b in B),reverse=True); print('바닥 하나로 위가 풀리는 수',[q[0] for q in g[:20]],'0인 것',sum(q[0]==0 for q in g))
up=[len(pa[b]) for b in B]; print('부모 수',collections.Counter(up).most_common(5))
