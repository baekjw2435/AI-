"""front3.py : 실행기의 자식 목록과 바탕의 자식 목록이 어디서 갈라지는지 본다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; nm=lambda g:e.g[g][0]
kid0=lambda x:o.kn[o.ptr[x]:o.ptr[x+1]].tolist(); kid1=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist()
print('뿌리',o.root,S[int(Y[o.root])],'승패',R[o.root],'V',V[o.root]); C=collections.Counter(); ex=collections.defaultdict(list)
for x in np.nonzero(L[:n0]>0)[0].tolist():
    a,b=kid0(x),kid1(x); t=(int(R[x]),'같음' if a==b else '바탕 답 포함해 늘림' if set(a)<=set(b) else '바탕 답이 목록에서 빠짐'); C[t]+=1
    if t[1][:4]=='바탕 답' and '빠짐' in t[1]: ex[t].append(x)
print(dict(C))
for t,v in ex.items():
    v.sort(key=lambda x:len(path(x))); print(t,len(v))
    for x in v[:6]:
        a,b=kid0(x),kid1(x); miss=[z for z in a if z not in b]; print('  깊이',len(path(x)),S[int(Y[x])],' '.join(map(nm,path(x)))[-60:],'| 빠진 것',[(nm(path(z)[-1]),int(V[z])) for z in miss][:4],'| 지금 목록',[(nm(path(z)[-1]) if z<n0 else S[int(Y[z])],int(V[z])) for z in b][:8])
