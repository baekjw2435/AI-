"""critls.py 이름 바탕 : 길목(뉘우춤이 살아 있고 볕뉘로 들어온 '우리 뉘' 바탕 자리)이 모두 몇 개이고, 풀린 것은 어떤 답으로 풀렸나. 남은 것은 맨 위 상대 답마다 몇 개가 걸려 있나"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); nyu=e.ix['뉘']; jeng=e.ix['쟁']; g=e.gi['뉘우춤']
w=collections.Counter(); 
for x in np.nonzero((Y==nyu)&(R==1)&(V==1))[0].tolist():
    if x<n0 and KL[x]==0: continue
    k=[z for z in kid(x) if V[z]==0]
    if k: w[('바탕' if x<n0 else '새',' '.join(sorted({S[int(Y[z])] for z in k})))]+=1
print('풀린 우리 뉘: 이긴 답이 간 글자',w.most_common(8))
c=[x for x in np.nonzero((Y==nyu)&(R==1)&(V<0)&(L>0))[0].tolist()]; cb=[x for x in c if x<n0]; print('남은 우리 뉘',len(c),'바탕',len(cb))
j=[x for x in np.nonzero((Y==jeng)&(R==1)&(V<0)&(L>0))[0].tolist() if x<n0]; print('남은 우리 쟁(바탕)',len(j),'물은 시간',collections.Counter(np.round(TR[j],1).tolist()).most_common(6))
def under(x):
    s=[x]; sn={x}
    while s:
        for z in kid(s.pop()):
            if V[z]<0 and z not in sn: sn.add(z); s.append(z)
    return sn
r=int(o.root); cs=set(cb); js=set(j); m=[z for z in kid(r) if V[z]<0 and len(under(z))>50]
for z in m:
    for y in sorted((y for y in kid(z) if V[y]<0),key=lambda y:len(under(y))):
        u=under(y); print('  맨 위 답 →',S[int(Y[y])],'산 자리',len(u),'바탕',sum(q<n0 for q in u),'우리 뉘(바탕)',len(u&cs),'우리 쟁(바탕)',len(u&js))
# 가장 싼 증명 하나에 꼭 필요한 바탕 길목 수: 우리 차례는 바탕의 답 하나만(가장 적게 걸리는 것), 상대 차례는 모두
import functools; sys.setrecursionlimit(10**6)
memo={}
def need(x):
    if V[x]>=0: return frozenset()
    if x in memo: return memo[x]
    if x in cs or x>=n0: memo[x]=frozenset([x]); return memo[x]
    k=[z for z in kid(x) if V[z]<0 and z<n0]
    if not k: r_=frozenset([x])
    elif R[x]: r_=min((need(z) for z in k),key=len)
    else: r_=frozenset().union(*(need(z) for z in k))
    memo[x]=r_; return r_
q=need(r); print('바탕의 답만 따라갈 때 뿌리에 꼭 필요한 길목',len(q),collections.Counter((S[int(Y[x])],int(R[x])) for x in q).most_common(8))
# critls: 길목마다 번호, 글자, 우리 차례인지, 깊이를 깊은 것부터 파일로 적는다
D_=sorted(((len(path(x)),int(x)) for x in q),reverse=True); print('깊이별',sorted(collections.Counter(d for d,x in D_).items()))
open(f'lp/{A}.crits','w').write(''.join(f'{x} {S[int(Y[x])]} {int(R[x])} {d}\n' for d,x in D_))
