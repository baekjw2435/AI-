"""topv.py 이름 바탕 깊이 : 맨 위 몇 수에서 무엇이 끝났고 무엇이 남았나(우리 = 뿌리에서 이기는 쪽). 남은 자리 아래에 달린 버티는 자리 수도 센다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; D=int(sys.argv[3]); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); PG=np.concatenate([o.pg,d['xpg']]); S=e.S; cap=[len(g) for g in e.g]
kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); src=[frozenset(q for q in range(len(S)) if S[q] in hl.eng.acc[ws[0]]) for ws in e.g]; to=[e.ix.get(ws[0][-1],-1) for ws in e.g]
def word(x,z):      # x 에서 z 로 가는 말: 새로 만든 자리는 PG, 바탕 자리는 글자로 찾는다
    c=[g for g in range(len(e.g)) if int(Y[x]) in src[g] and to[g]==int(Y[z])]; return e.g[int(PG[z])][0] if int(PG[z]) in c else '/'.join(e.g[g][0] for g in c[:2]) or S[int(Y[z])]
def under(x):
    s={x}; q=[x]
    while q:
        for z in kid(q.pop()):
            if V[z]<0 and z not in s: s.add(z); q.append(z)
    return len(s)
def show(x,k,ind):
    a=kid(x); us=R[x]==1; dn=[z for z in a if V[z]>=0]; un=[z for z in a if V[z]<0]
    print(ind+('우리' if us else '상대'),S[int(Y[x])],f'| 펼친 수 {len(a)}, 끝난 것 {len(dn)}:',' '.join(word(x,z)+('' if V[z]==(0 if us else 1) else '(짐)') for z in dn)[:200],'| 남은 것',len(un),':',' '.join(f'{word(x,z)}[{under(z)}]' for z in un)[:300])
    if k>1:
        for z in un[:7 if not us else 3]: print(ind+'  ▶',word(x,z)); show(z,k-1,ind+'    ')
show(o.root,D,'')
