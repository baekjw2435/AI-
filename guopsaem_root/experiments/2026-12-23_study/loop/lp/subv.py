"""subv.py 이름 바탕 낙면,면긍,... 줄수 : 맨 위에서 그 말들로 내려간 자리 아래만 따로 본다. 산 자리 수, 잎(안 나눈 자리)의 글자·물은 시간, 그리고 산 자식이 적은 길을 따라 내려간 모양"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,W,M=sys.argv[1:5]; M=int(M); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); PG=np.concatenate([o.pg,d['xpg']]); S=e.S
kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); src=[frozenset(q for q in range(len(S)) if S[q] in hl.eng.acc[ws[0]]) for ws in e.g]; to=[e.ix.get(ws[0][-1],-1) for ws in e.g]
def words(x,z): return [e.g[g][0] for g in range(len(e.g)) if int(Y[x]) in src[g] and to[g]==int(Y[z])] or ['?']
def word(x,z): c=words(x,z); w=e.g[int(PG[z])][0] if PG[z]>=0 else ''; return w if w in c else '/'.join(c[:2])
x=int(o.root)
for w in [w for w in W.split(',') if w]:
    q=[z for z in kid(x) if w in words(x,z)]; assert q,(w,[word(x,z) for z in kid(x)]); x=q[0]
def under(x):
    s=[x]; sn={x}
    while s:
        for z in kid(s.pop()):
            if V[z]<0 and L[z] and z not in sn: sn.add(z); s.append(z)
    return sn
r0=int(R[o.root]); q=under(x); lf=[z for z in q if not any(V[k]<0 for k in kid(z))]
print(W,'값',int(V[x]),'산 자리',len(q),'바탕',sum(z<n0 for z in q),'잎',len(lf),'잎 글자(받는 쪽: 우리=뿌리에서 이기는 쪽)',collections.Counter((S[int(Y[z])],'우리' if R[z] else '상대') for z in lf).most_common(12))
print('잎 물은 시간',sorted(collections.Counter(np.round(TR[lf],2).tolist()).items()),'잎 깊이',sorted(collections.Counter(len(path(z)) for z in lf).items())[:14])
c=[M]
def show(x,dp,sn):
    if c[0]<=0: return
    k=kid(x); a=[z for z in k if V[z]<0]; me=bool(R[x]); dn=[word(x,z) for z in k if V[z]>=0]; u=sorted(((len(under(z)),z) for z in a)); c[0]-=1
    print('  '*dp+f"{'우리' if me else '상대'} {S[int(Y[x])]} {'바탕' if x<n0 else '새'} 물은{TR[x]:.1f} 끝난 답 {len(dn)}: {' '.join(dn[:6])} | 남은 답 {len(a)}: "+' '.join(f'{word(x,z)}[{n}]' for n,z in u[:9]))
    for n,z in (sorted(u,reverse=True)[:1] if me else u)[:3]:
        if n>1 and z not in sn: sn.add(z); show(z,dp+1,sn)
show(x,0,{x})
