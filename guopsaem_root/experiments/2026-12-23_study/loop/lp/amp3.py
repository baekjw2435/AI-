"""amp3.py 이름 바탕 개수 초 : 못 푼 면L 자리에서 정해진 답(들어오는 단어와 되돌리는 단어의 짝)을 모두 쓴 판을 만들고, 그 판과 원래 판을 같은 시간 묻는다"""
import sys,os,time,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
from scipy.optimize import milp,LinearConstraint,Bounds; from scipy.sparse import coo_matrix
A,BN,NM,LM=sys.argv[1:5]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); N=len(e.g); cap=[len(g) for g in e.g]; ix=e.ix; pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
Sy=list(e.S); to=[ix.get(g[0][-1],-1) for g in e.g]; src=[[ix[y] for y in eng.acc[g[0]] if y in ix] for g in e.g]; nm=lambda g:e.g[g][0]
def canon(u,y0,tl=6,ban=()):
    """돌려줌: 모자란 수, S, 짝 [(들어오는 g, 되돌리는 g)], 남은 들어오는 단어"""
    al=np.array(cap); np.subtract.at(al,u,1); G=[g for g in range(N) if al[g]>0]; out=collections.defaultdict(list); [out[m].append(g) for g in G for m in src[g]]; v={}; ch=True
    while ch:
        ch=False
        for y in range(len(Sy)):
            if y in v: continue
            if any(to[g]<0 or v.get(to[g])==0 for g in out[y]): v[y]=1; ch=True
            elif all(v.get(to[g])==1 for g in out[y]): v[y]=0; ch=True
    if y0 in v: return None
    re={y0}; fr=[y0]
    while fr: q=list({to[g] for y in fr for g in out[y] if to[g] not in v and to[g] not in re}); re|=set(q); fr=q
    U=sorted(re); k={y:i for i,y in enumerate(U)}; GG=[g for g in G if to[g] in k and any(m in k for m in src[g])]; nU=len(U); nG=len(GG); Z_=nU; R_=nU+nG; K_=nU+2*nG; nv=K_+nU; I=[];J=[];D=[];lo=[];hi=[]
    def add(d,a,b):
        r=len(lo); lo.append(a); hi.append(b)
        for c,z in d.items(): I.append(r); J.append(c); D.append(z)
    ent=collections.defaultdict(list); rep=collections.defaultdict(list)
    for i,g in enumerate(GG):
        ms=[k[m] for m in src[g] if m in k]; t=k[to[g]]
        for m in ms: add({Z_+i:1,m:-1},0,np.inf); add({R_+i:1,m:1},-np.inf,1); rep[m].append(i)
        add({R_+i:1,t:-1},-np.inf,0)
        if not(len(src[g])==1 and ms==[t] and sum(al[h] for h in GG if to[h]==to[g] and src[h]==src[g])%2==0): ent[t].append(i)
    for x in range(nU):
        En=ent[x]; M=int(sum(al[GG[i]] for i in En))
        if not M: continue
        d={Z_+i:int(al[GG[i]]) for i in En}; d1=dict(d)
        for i in rep[x]: d1[R_+i]=d1.get(R_+i,0)-int(al[GG[i]])/len([m for m in src[GG[i]] if m in k])
        d1[x]=-M; d1[K_+x]=-1; add(d1,-np.inf,0); d2=dict(d); d2[x]=M; d2[K_+x]=-1; add(d2,-np.inf,M)
    c=np.zeros(nv); c[K_:]=1; c[:nU]=0.001; lb=np.zeros(nv); ub=np.ones(nv); ub[K_:]=np.inf; lb[k[y0]]=1; it=np.zeros(nv); it[:nU]=1; r=milp(c,constraints=LinearConstraint(coo_matrix((D,(I,J)),shape=(len(lo),nv)).tocsr(),lo,hi),bounds=Bounds(lb,ub),integrality=it,options=dict(time_limit=tl))
    if r.x is None: return None
    S={U[i] for i in range(nU) if r.x[i]>.5}; left=collections.Counter({g:int(al[g]) for g in G}); P=[]; rest=[]
    for x in U:
        if x in S: rest+=[g for g in out_in(G,x,S,left)]; continue
        En=[g for g in G if to[g]==x and any(m in S for m in src[g]) for _ in range(left[g])]
        for g in En:
            q=[h for h in out[x] if to[h] in S and left[h]>0 and not any(m in S for m in src[h])]
            if q: h=min(q,key=lambda h:(len(src[h]),to[h]!=y0)); left[h]-=1; P.append((g,h))
            else: rest.append(g)
    return r.fun,S,P,rest
def out_in(G,x,S,left): return [g for g in G if to[g]==x and any(m in S for m in src[g]) for _ in range(left[g])]
if __name__=='__main__':
    D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); rng=np.random.default_rng(int(os.environ.get('SEED','1')))
    for q in 'PNS 0;DN 100000000;NDN 100000000;MOB 2;EPS 1.6'.split(';'): w.write('-20 '+q+'\n')
    Z=[x for x in range(n0) if Y[x]==ix['면'] and R[x]==0 and L[x] and V[x]<0]; Z=rng.choice(Z,int(NM),replace=False).tolist() if NM.isdigit() and int(NM)<5000 else [int(t) for t in NM.split(',')]
    for x in Z:
        u=pre+[int(t) for t in path(x)]; c=canon(u,ix['면']); s=''
        if c is None: print(x,'없음'); continue
        us=[g for p in c[2] for g in p]
        for v in (u+us,u):
            t=time.time(); w.write(f"-60 {Y[x]} {len(v)} {' '.join(map(str,v))} 0 {LM} 20000\n"); w.flush(); q=r.readline().split(); s+=f' {q[0] if q else "!"}{time.time()-t:.1f}'
        print(x,'깊이',len(path(x)),'짝',len(c[2]),'S',''.join(Sy[y] for y in c[1]),'남은 갈림',' '.join(map(nm,c[3])),'| 짝 쓴 판, 원래 판:',s,flush=True)
        if x==Z[0]: print('    짝:',' '.join(nm(g)+'→'+nm(h) for g,h in c[2]),flush=True)
    w.close()
