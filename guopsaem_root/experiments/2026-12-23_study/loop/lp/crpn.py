"""crpn.py 이름 바탕 : 뉘가 아닌 길목마다, 바라는 답을 끝내는 데 가장 적게 드는 잎 묶음을 뽑는다. lp/이름.two 에 [잎, 글자, 우리, 바라는 답, 길, [[길목, 묶음 크기]..], 물은 시간] 을 적는다. 아래 셈은 pnn.py 와 같다. (pnn.py: 뉘 길목마다 본 계산기가 펼친 그림에서, 이김/짐을 끝내는 데 남은 잎 수(증명수·반증수, 겹침은 갑절로 셀 수 있음)"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
sys.setrecursionlimit(10000000)
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if c[1]!='뉘']; INF=10**9; W={}; D={}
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
import json,os
def pset(c,w):
    """가장 싼 증명 나무의 잎들(겹침은 한 번만)"""
    q=[(c,w)]; seen={(c,w)}; lf=set()
    for x,w in q:
        u=[z for z in kid(x) if V[z]<0]
        if not KL[x]: lf.add((x,w)); continue
        if w: nx=[(min(u,key=lambda z:D[z]),0)]
        else: nx=[(z,1) for z in u]
        for k in nx:
            if k not in seen: seen.add(k); q.append(k)
    return lf
own=collections.defaultdict(list); N=[]
for c in C:
    if c>=len(Y) or V[c]>=0: continue
    go(c); w=int(R[c]); pn=W[c] if w else D[c]; l=pset(c,w) if pn<300 else set(); N.append((len(l) or 999,pn,c,S[int(Y[c])]+str(w),int(KL[c])))
    for k in l: own[k].append((c,len(l)))
N.sort(); print('길목',len(N),'묶음 크기별',sorted(collections.Counter(min(a[0],999) for a in N).items())[:30]); print('작은 것',N[:24]); print('펼치지 않은 길목',sum(a[4]==0 for a in N)); print('서로 다른 잎',len(own),'여러 길목에 걸린 잎',sorted((len(v) for v in own.values()),reverse=True)[:12]); print('잎 글자',collections.Counter(S[int(Y[x])]+str(w) for x,w in own).most_common(20))
with open(f'lp/{A}.two.t','w') as f:
    for (x,w),v in own.items(): f.write(json.dumps([int(x),int(Y[x]),int(R[x]),int(w),[int(g) for g in path(x)],v,round(float(TR[x]),2)])+'\n')
os.replace(f'lp/{A}.two.t',f'lp/{A}.two'); print('물은 시간별',sorted(collections.Counter(round(float(TR[x]),2) for x,w in own).items())[:12])
