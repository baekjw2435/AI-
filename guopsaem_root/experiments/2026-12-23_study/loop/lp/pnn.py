"""pnn.py 이름 바탕 : 뉘 길목마다 본 계산기가 펼친 그림에서, 이김/짐을 끝내는 데 남은 잎 수(증명수·반증수, 겹침은 갑절로 셀 수 있음)"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
sys.setrecursionlimit(10000000)
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if c[1]=='뉘']; INF=10**9; W={}; D={}
# 받은 쪽이 이기는 데 드는 잎 w(x)=min 자식 d, 지는 데 드는 잎 d(x)=합 자식 w
def go(x0):
    st=[x0]
    while st:
        x=st[-1]
        if x in W: st.pop(); continue
        if V[x]==1: W[x],D[x]=0,INF; st.pop(); continue
        if V[x]==0: W[x],D[x]=INF,0; st.pop(); continue
        k=kid(x)
        if not k: W[x],D[x]=1,1; st.pop(); continue
        u=[z for z in k if z not in W]
        if u: st.extend(u); continue
        W[x]=min(D[z] for z in k); D[x]=min(INF,sum(W[z] for z in k)); st.pop()
r=[]
for c in C: go(c); r.append((min(W[c],D[c]),c,W[c],D[c],len(path(c)),KL[c]))
r.sort(); print('마디',len(Y),'본 것',len(W)); print('자식 없는 뉘',sum(a[5]==0 for a in r),'/',len(r)); print([a[1:] for a in r[:25]]); print('이김 쪽',collections.Counter(min(a[2],50) for a in r).most_common(12)); print('짐 쪽',collections.Counter(min(a[3],50) for a in r).most_common(12))
for a in r[:3]:
    c=a[1]; print(c,[(S[Y[z]],int(V[z]),W.get(z),D.get(z),int(KL[z])) for z in kid(c)])
