"""tv.py 이름 바탕 뿌리글자 몇개 : 증명수 나무를 펼쳐 보인다. 우리 차례는 안 풀린 수가 적은 쪽부터, 상대 차례는 안 풀린 답 모두(깊이 제한)"""
import sys,os,random,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,Q=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz'); sx=set(d['sx'].tolist()); PG=np.concatenate([o.pg,d['xpg']]); rt=[x for x in sx if x<n0 and V[x]<0 and L[x] and e.S[Y[x]]==Q[0] and int(R[x])==(Q[1]=='+')]
sz={}
def size(x):
    if x in sz: return sz[x]
    sz[x]=1; k=1+(sum(size(int(z)) for z in KN[KS[x]:KS[x]+KL[x]] if V[z]<0 and int(z)>=n0) if x in sx else 0); sz[x]=k; return k
rt.sort(key=size); rt=rt[len(rt)//3:]; random.Random(3).shuffle(rt); MD=int(os.environ.get('MD','7'))
def show(x,dd,ind):
    ks=[int(z) for z in KN[KS[x]:KS[x]+KL[x]]]
    if x not in sx: return
    un=sorted([z for z in ks if V[z]<0],key=size,reverse=True); ref=[e.g[PG[z]][0] for z in ks if V[z]==1]; w0=[e.g[PG[z]][0] for z in ks if V[z]==0]
    if dd>=MD: return
    if R[x]: print('  '*ind+f'우리 {e.S[Y[x]]}: 진 수 {len(ref)} 남은 수',' '.join(f'{e.g[PG[z]][0]}({size(z)})' for z in un)[:200], '이긴 수 '+' '.join(w0) if w0 else '')
    else: print('  '*ind+f'상대 {e.S[Y[x]]}: 막은 답 {len(ref)} 남은 답',' '.join(f'{e.g[PG[z]][0]}({size(z)})' for z in un)[:200])
    for z in un[:2 if R[x] else 2]:
        if z in sx: print('  '*ind+' └',e.g[PG[z]][0]); show(z,dd+1,ind+1)
for r in rt[:int(sys.argv[4])]: print('■',size(r),' '.join(e.g[g][0] for g in path(r))[-150:]); show(r,0,1)
