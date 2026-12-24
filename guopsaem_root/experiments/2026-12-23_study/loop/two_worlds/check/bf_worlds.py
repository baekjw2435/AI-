# 두 세계 명제, 세계1/세계2 보조정리, 경계 사례를 내 방식(임의 출처집합)으로 전수 시험
import random,time,sys
import numpy as np
from collections import Counter
rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); C=Counter()
pc={}
def lay(n):
    if n not in pc:
        a=np.arange(1<<n); p=np.array([bin(x).count('1') for x in range(1<<n)]); pc[n]=[a[p==i] for i in range(n+1)]
    return pc[n]
def solve(W,NS,al):
    n=len(W); V=np.zeros((NS,1<<n),bool)
    for L in lay(n)[1:]:
        for y in range(NS):
            r=np.zeros(len(L),bool)
            for i in al:
                if y in W[i][0]: r|=((L>>i)&1==1)&~V[W[i][1]][L&~(1<<i)]
            V[y][L]=r
    return V
while time.time()-t0<T:
    NS=rnd.randint(4,7); n=rnd.randint(9,12); W=[(frozenset([0]),0),(frozenset([0]),1)]   # 0=꽝 1=쇄
    nk=rnd.randint(1,4); other=list(range(1,NS)); zk=rnd.random()<.2
    for _ in range(nk):
        s=frozenset(rnd.sample(other,rnd.choice([1,1,2])))
        if not zk: s=s-{1} or frozenset([2])
        W.append((s,0))
    while len(W)<n: W.append((frozenset(rnd.sample(other,rnd.choice([1,1,1,2]))),rnd.choice(other)))
    C['사전']+=1; al=list(range(n)); Ks=[i for i in al if W[i][1]==0 and i]; D1=[i for i in al if i not in Ks]
    V=solve(W,NS,al); V1=solve(W,NS,D1); M=np.arange(1<<n); a=(M&1)>0; b=(M&2)>0
    p1=a&~b; p2=~a&~b; p0=a&b
    for y in range(1,NS): C['세계1 상태']+=int(p1.sum()); C['세계1 불일치']+=int((V[y][p1]!=V1[y][p1]).sum())
    km=sum(1<<i for i in Ks); v2=np.zeros(1<<n,bool); v2n=np.zeros(1<<n,bool)
    for r in range(1<<len(Ks)):
        R=[Ks[j] for j in range(len(Ks)) if r>>j&1]; rb=sum(1<<i for i in R); SK=set().union(*[W[i][0] for i in R]) if R else set()
        V2=solve(W,NS,[i for i in D1 if W[i][1] not in SK]); q=(M&km)==rb; s=p2&q
        for y in range(1,NS):
            C['세계2 상태']+=int(s.sum()); C['세계2 불일치']+=int((V[y][s]!=(True if y in SK else V2[y][s])).sum())
        s=p0&q; v2n[s]=V2[1][s]; v2[s]=True if 1 in SK else V2[1][s]
    real1=V[1][M&~2]; real2=V[1][M&~3]        # 명제 그대로: 실제 v1, v2
    w=V[0][p0]; C['꽝 상태']+=int(p0.sum()); C['꽝=L']+=int((~w).sum())
    C['명제(실제 v1,v2) 불일치']+=int((w!=(~real1|real2)[p0]).sum())
    C['명제(D1,D2 값) 불일치, 쇄가 S_K면 W']+=int((w!=(~V1[1]|v2)[p0]).sum())
    if zk: C['쇄가 ~꽝을 낼 수 있을 때 D2값 그대로 불일치']+=int((w!=(~V1[1]|v2n)[p0]).sum())
for k,v in C.items(): print(k,v)
