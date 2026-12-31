"""amp2.py 이름 바탕 글자 개수 초 : 그 글자를 상대가 받아 지는 자리에서, 넉넉함 정리(들어올 횟수 ≤ 답 수)가 몇 번이나 모자라는지를 정수 계획으로 재서(가장 적게 모자라는 S를 고름) 푼 자리와 못 푼 자리를 견준다"""
import sys,os,time,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
from scipy.optimize import milp,LinearConstraint,Bounds; from scipy.sparse import lil_matrix
A,BN,G_,NM,LM=sys.argv[1:6]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); N=len(e.g); cap=[len(g) for g in e.g]; pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
Sy=list(e.S); ix=e.ix; to=[ix.get(g[0][-1],-1) for g in e.g]; src=[[ix[y] for y in eng.acc[g[0]] if y in ix] for g in e.g]; rng=np.random.default_rng(int(os.environ.get('SEED','1')))
def solve(u,y0):
    al=np.array(cap); np.subtract.at(al,u,1); G=[g for g in range(N) if al[g]>0]; out=collections.defaultdict(list); [out[m].append(g) for g in G for m in src[g]]; v={}; ch=True
    while ch:
        ch=False
        for y in range(len(Sy)):
            if y in v: continue
            if any(to[g]<0 or v.get(to[g])==0 for g in out[y]): v[y]=1; ch=True
            elif all(v.get(to[g])==1 for g in out[y]): v[y]=0; ch=True
    if y0 in v: return 'C',v[y0],0,[],[]
    re={y0}; fr=[y0]
    while fr:
        q=[to[g] for y in fr for g in out[y] if to[g] not in v and to[g] not in re]; q=list(set(q)); re|=set(q); fr=q
    U=sorted(re); k={y:i for i,y in enumerate(U)}; GG=[g for g in G if to[g] in k and any(m in k for m in src[g])]; nU=len(U); nG=len(GG); nv=nU+2*nG+nU; S_=0; Z_=nU; R_=nU+nG; K_=nU+2*nG; rows=[]; lo=[]; hi=[]
    def add(d,a,b): rows.append(d); lo.append(a); hi.append(b)
    ent=collections.defaultdict(list); rep=collections.defaultdict(list)
    for i,g in enumerate(GG):
        ms=[k[m] for m in src[g] if m in k]; t=k[to[g]]
        for m in ms: add({Z_+i:1,S_+m:-1},0,np.inf); add({R_+i:1,S_+m:1},-np.inf,1); rep[m].append(i)
        add({R_+i:1,S_+t:-1},-np.inf,0)
        if not(len(src[g])==1 and ms==[t] and sum(al[h] for h in GG if to[h]==to[g] and src[h]==src[g])%2==0): ent[t].append(i)
    for x in range(nU):
        E=ent[x]; M=sum(al[GG[i]] for i in E)
        if not M: continue
        d={Z_+i:int(al[GG[i]]) for i in E}; d1=dict(d)
        for i in rep[x]:
            d1[R_+i]=d1.get(R_+i,0)-int(al[GG[i]])
        d1[S_+x]=-M; d1[K_+x]=-1; add(d1,-np.inf,0); d2=dict(d); d2[S_+x]=M; d2[K_+x]=-1; add(d2,-np.inf,M)
    m=lil_matrix((len(rows),nv)); 
    for r,d in enumerate(rows):
        for c,z in d.items(): m[r,c]=z
    c=np.zeros(nv); c[K_:]=1; lb=np.zeros(nv); ub=np.ones(nv); ub[K_:]=np.inf; lb[k[y0]]=1; it=np.zeros(nv); it[:nU]=1; r=milp(c,constraints=LinearConstraint(m.tocsr(),lo,hi),bounds=Bounds(lb,ub),integrality=it,options=dict(time_limit=float(LM)))
    if r.x is None: return '?',None,nU,[],[]
    x=r.x; return '=' if r.status==0 else '~',round(r.fun),nU,[Sy[U[i]] for i in range(nU) if x[i]>.5],[Sy[U[i]]+str(round(x[K_+i])) for i in range(nU) if x[K_+i]>.5]
y0=ix[G_]; X=np.load(f'lp/{A}.hs.npz',allow_pickle=True)['xs']; sol=[int(x) for x in X if x<n0 and Y[x]==y0 and R[x]==0 and V[x]==0]; un=[x for x in range(n0) if Y[x]==y0 and R[x]==0 and L[x] and V[x]<0]; print('푼',len(sol),'못 푼',len(un))
for nm,Q in (('푼',sol),('못 푼',un)):
    for x in rng.choice(Q,min(int(NM),len(Q)),replace=False).tolist():
        t=time.time(); r=solve(pre+[int(q) for q in path(x)],y0); print(nm,x,'깊이',len(path(x)),f'들인 {TR[x]:g}',r[0],'모자람',r[1],'글자',r[2],'S',''.join(r[3])[:60],'| 모자란 곳',' '.join(r[4])[:120],f'{time.time()-t:.0f}초',flush=True)
