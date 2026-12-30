"""rawb.py 이름 바탕 글자 : 버티는 뿌리의 앞 증명 상자를 날것으로 본다(조건과 자식 모두)"""
import sys,os,struct,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
A,BN,G=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist())
xs=sorted(x for x in spl if x<n0 and V[x]<0 and L[x] and e.S[Y[x]] in G)[:int(os.environ.get('N','2'))]
m=np.memmap(f'lp/{BN}.ck',np.int32,'r'); k=int(m[0]); p=1+2*k; n=int(m[p]); p+=1; want=set(xs); mx=max(want)
for i in range(mx+1):
    c=int(m[p+3]); a=p+4; p=a+c; q=int(m[p]); b=p+1; p=b+2*q
    if i in want:
        print('■',e.S[Y[i]],'LW'[R[i]],i,'길',' '.join(e.g[g][0] for g in path(i))[-120:]); C=[int(v)&0xffffffff for v in m[a:a+c]]
        print('  조건',' '.join(f"{e.g[v&0xffff][0]}[{v>>16&255}~{'∞' if v>>24==255 else v>>24}/{len(e.g[v&0xffff])}]" for v in C)[:int(os.environ.get("W","700"))]); print('  자식',[(e.g[int(m[b+2*j])][0] if m[b+2*j]>=0 else int(m[b+2*j]),int(m[b+2*j+1])) for j in range(q)])
        u=collections.Counter(path(i)); y=e.S[Y[i]]; print('  지금 낼 수 있는 단어',[(g[0],len(g)-u[j]) for j,g in enumerate(e.g) if y in eng.acc[g[0]]])
