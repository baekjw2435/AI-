"""nyone.py 이름 바탕 : 뉘 길목마다 '이 자리 하나만 이 답이면 끝나는' 자리 모두(T_W: 받은 쪽이 이기면 됨, T_L: 지면 됨). lp/gr2.one 에 적는다. 1월 2일 08:20 부터 뉘만이 아니라 모든 길목"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if int(c[0])<len(Y) and V[int(c[0])]<0]; own=collections.defaultdict(set); num=[]; ex=[]; cls={}
for c in C:
    r_=int(R[c]); seen={(c,r_):0}; q=[(c,r_)]; lf=[]; cl={(c,r_):''}; ch={(c,r_):S[int(Y[c])]}
    for x,w in q:
        u=[z for z in kid(x) if V[z]<0]
        if not KL[x]: lf.append((x,w)); own[x,w].add(c); cls[x,w,c]=(cl[x,w],ch[x,w]); continue
        if w==1: nx=[(z,0) for z in u]
        else: nx=[(u[0],1)] if len(u)==1 else []
        for k in nx:
            if k not in seen: seen[k]=seen[x,w]+1; q.append(k); ch[k]=ch[x,w]+S[int(Y[k[0]])]; cl[k]=cl[x,w] or (S[int(Y[k[0]])] if S[int(Y[x])]=='락' and R[x]==1 else '춤상대' if S[int(Y[x])]=='춤' and R[x]==1 else '')
    num.append((len(lf),len(seen))); ex.append((c,lf,seen))
print('뉘마다 혼자 끝내는 잎 수(가운데값·작은·큰)',sorted(a[0] for a in num)[len(num)//2],min(num),max(num)); print('모든 (잎,원하는 답)',len(own)); k=collections.Counter((S[Y[x]],int(R[x]),w) for x,w in own); print('글자·우리·원하는 답',k.most_common(25)); print('여러 뉘에 걸린 잎',sorted((len(v) for v in own.values()),reverse=True)[:20]); print('물어 본 시간',collections.Counter(round(float(TR[x]),2) for x,w in own).most_common(10))
import json; pth=lambda x:[int(g) for g in path(x)]
with open(f'lp/{A}.one.t','w') as f:
    for (x,w),v in own.items(): f.write(json.dumps([x,int(Y[x]),int(R[x]),w,pth(x),[[c,pth(c),*cls[x,w,c],int(Y[c]),int(R[c])] for c in sorted(v)],round(float(TR[x]),2)])+'\n')
import os; os.replace(f'lp/{A}.one.t',f'lp/{A}.one')
PAR=o
for c,lf,seen in ex[:4]:
    p=len(path(c)); print(c,len(lf)); [print('    ',w,int(R[x]),round(float(TR[x]),2),' '.join(e.g[g][0] for g in path(x)[p:])[:120] if path(x)[:p]==path(c) else '다른 길로 처음 온 자리 '+S[Y[x]]) for x,w in lf[:14]]
