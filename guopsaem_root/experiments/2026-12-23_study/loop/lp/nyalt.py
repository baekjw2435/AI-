"""nyalt.py 이름 바탕 : 뉘 길목마다 바로 위의 우리 자리(쟁볕을 고른 쟁 등)에서, 다른 수들이 어떤 상태인지(반대로 풀림/아직/자리가 아예 없음) 센다"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,os
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); N=len(e.g); cap=[len(g) for g in e.g]
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
src=[set() for _ in S]; to=[0]*N
for g in range(N): 
    try: to[g]=int(e.to[g])
    except AttributeError: pass
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if c[1]=='뉘']; Cs=set(C)
own=np.repeat(np.arange(len(Y)),KL); idx=np.concatenate([np.arange(a,a+b) for a,b in zip(KS[KL>0],KL[KL>0])]); PA=collections.defaultdict(list)
m=np.isin(KN[idx],np.array(C)); [PA[int(c)].append(int(p)) for p,c in zip(own[m],KN[idx][m])]
P2=sorted({p for v in PA.values() for p in v}); m=np.isin(KN[idx],np.array(P2)); G=collections.defaultdict(set); [G[int(c)].add(int(p)) for p,c in zip(own[m],KN[idx][m])]
print('뉘 길목',len(C),'부모',len(P2),collections.Counter(S[int(Y[p])]+str(int(R[p])) for p in P2).most_common(4)); gp={q for p in P2 for q in G[p] if V[q]<0 and L[q]>0}; print('조부모(우리, 아직)',len(gp),collections.Counter(S[int(Y[p])]+str(int(R[p])) for p in gp).most_common(6))
h=collections.Counter(); nk=collections.Counter(); al=collections.defaultdict(collections.Counter)
for q in gp:
    k=kid(q); nk[len(k),q<n0]+=1
    for z in k: al[S[int(Y[z])]][{-1:'아직',0:'이김(상대 짐)',1:'안 됨(상대 이김)'}[int(V[z])]]+=1
print('조부모의 자식 수(바탕 자리인가)',nk.most_common(12)); [print('  ',a,dict(c)) for a,c in sorted(al.items(),key=lambda q:-sum(q[1].values()))[:16]]
q=[x for x in gp if len(kid(x))<=1][:3]; print('자식이 하나뿐인 조부모 보기',[(x,S[int(Y[x])],[S[int(Y[z])] for z in kid(x)],round(float(TR[x]),2)) for x in q])
