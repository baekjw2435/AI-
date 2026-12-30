"""pv.py 이름 바탕 출력 [글자마다 표본] : 이미 푼 자리로 '이 글자를 받으면 이길 확률'을 글자마다 배운다(쓴 묶음의 수를 넣은 로지스틱). 출력: 글자 절편 개수 (묶음 무게).."""
import sys,os,time; import numpy as np, scipy.sparse as sp; from scipy.optimize import minimize
sys.path[:0]=['.','lp','cross']; import hl
A,BN,OUT=sys.argv[1:4]; NS=int(sys.argv[4]) if len(sys.argv)>4 else 20000; t0=time.time(); 
if os.path.exists(f'lp/{A}.hs.npz'): e,o,n0,Y,R,KS,KL,KN,TR,V,LL,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True)
else:      # 아직 저장본이 없으면 바탕 증명의 답만으로 배운다
    import eng,nbase; eng.subprocess.Popen=hl.P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); o=nbase.load(f'lp/{BN}.ck'); av=[len(g) for g in e.g]
    for w_ in os.environ['PRE'].split(','): av[e.gi[w_]]-=1
    for w_ in os.environ['BLK'].split(','):
        if w_: av[e.gi[w_]]=0
    nbase.legal(o,av); Y,R=o.y,o.r; V=np.full(o.n,-1,np.int8); d=dict(xpar=np.zeros(0,o.par.dtype),xpg=np.zeros(0,o.pg.dtype))
PAR=np.concatenate([o.par,d['xpar']]); PG=np.concatenate([o.pg,d['xpg']]); n=len(PAR); lab=np.where(V>=0,V,R).astype(np.int8); W0=np.where(V>=0,1.0,0.5); xs_=np.zeros(n,bool); xs_[d['xs'] if 'xs' in d else []]=True; W0[xs_]=3.0; rng=np.random.default_rng(1); G=len(e.g)
ok=np.ones(n,bool); ok[(PAR<0)&(np.arange(n)!=o.root)]=False; f=open(OUT+'.t','w'); av=[len(g) for g in e.g]
for w_ in os.environ['PRE'].split(','): av[e.gi[w_]]-=1
for w_ in os.environ['BLK'].split(','):
    if w_: av[e.gi[w_]]=0
f.write(' '.join(map(str,av))+'\n'); nl=0; acc=[]; tot=0
order=np.argsort(Y,kind='stable'); st=np.searchsorted(Y[order],np.arange(len(e.S)+1)); fl=xs_
for y in range(len(e.S)):
    s=order[st[y]:st[y+1]]; s=s[ok[s]]
    if len(s)<40: continue
    w=s[lab[s]==1]; l=s[lab[s]==0]
    if len(w)<10 or len(l)<10: f.write(f"{y} {np.log((len(w)+1)/(len(l)+1))*0.5:.3f} 0\n"); nl+=1; continue
    w=rng.permutation(w); l=rng.permutation(l); w=w[np.argsort(~xs_[w],kind='stable')][:NS]; l=l[np.argsort(~xs_[l],kind='stable')][:NS]; s=rng.permutation(np.concatenate([w,l])); m=len(s); cur=s.copy(); rows=np.arange(m); I=[]; J=[]
    while len(cur):
        k=PAR[cur]>=0; cur=cur[k]; rows=rows[k]; I.append(rows); J.append(PG[cur]); cur=PAR[cur]
    I=np.concatenate(I); J=np.concatenate(J).astype(np.int64); X=sp.csr_matrix((np.ones(len(I)),(I,J)),shape=(m,G)); c=np.asarray((X>0).sum(0)).ravel(); use=np.nonzero((c>=5)&(c<=m-5))[0]; X=X[:,use].tocsr(); t=lab[s].astype(float)*2-1; q=W0[s]; r=(q[t>0].sum()/q[t<0].sum())**0.5; q=np.where(t>0,q/r,q); tr=np.arange(m)<m*0.85; XT=X[tr].T.tocsr(); Xa=X[tr]; ta=t[tr]; qa=q[tr]/q[tr].sum(); lam=0.3/tr.sum()
    def F(v):
        z=(Xa@v[1:]+v[0])*ta; p=1/(1+np.exp(np.clip(z,-30,30))); g=-(qa*p*ta); return (qa*np.logaddexp(0,-z)).sum()+lam*(v[1:]@v[1:]), np.concatenate([[g.sum()],XT@g+2*lam*v[1:]])
    v=minimize(F,np.zeros(len(use)+1),jac=True,method='L-BFGS-B',options=dict(maxiter=60)).x; z=(X[~tr]@v[1:]+v[0]); te=t[~tr]; a=((z>0)==(te>0)).mean(); b=max((te>0).mean(),(te<0).mean()); g_=fl[s[~tr]]; a2=((z>0)==(te>0))[g_].mean() if g_.sum()>4 else float('nan'); acc.append((m,a,b,y,a2,int(g_.sum()))); k=np.nonzero(np.abs(v[1:])>0.02)[0]; f.write(f"{y} {v[0]:.3f} {len(k)} "+' '.join(f"{use[i]} {v[1+i]:.3f}" for i in k)+'\n'); nl+=1
f.close(); u=open(OUT+'.ur.t','w'); u.write(' '.join(map(str,av))+'\n'); gl=np.zeros(G); rows_=[]      # 글자마다 묶음이 쓰여 있는 비율(계산기의 색인이 드문 열쇠를 고르는 데 쓴다)
for y in range(len(e.S)):
    s=order[st[y]:st[y+1]]; s=s[ok[s]]
    if len(s)==0: continue
    s=rng.permutation(s)[:2000]; cur=s.copy(); c=np.zeros(G)
    while len(cur): k=PAR[cur]>=0; cur=cur[k]; np.add.at(c,PG[cur],1); cur=PAR[cur]
    gl+=c/len(s)*min(len(s),500); rows_.append((y,min(len(s),500),c/len(s)))
gl/=sum(r[1] for r in rows_); u.write(' '.join(f'{g} {gl[g]:.5f}' for g in np.nonzero(gl)[0])+'\n')
for y,_,c in rows_: u.write(f'{y} '+' '.join(f'{g} {min(1,c[g]):.4f}' for g in np.nonzero(c)[0])+'\n')
u.close(); os.rename(OUT+'.ur.t',OUT+'.ur'); os.rename(OUT+'.t',OUT); M=sum(a[0] for a in acc); print(f"글자 {nl} 배운 {len(acc)} 맞힘 {sum(a[0]*a[1] for a in acc)/M:.3f} 찍기 {sum(a[0]*a[2] for a in acc)/M:.3f} {time.time()-t0:.0f}초")
for a in sorted(acc,key=lambda a:-a[0])[:40]: print(f"{e.S[a[3]]} {a[0]} {a[1]:.3f}/{a[2]:.2f} 뒤집힌 {a[4]:.2f}({a[5]})",end=' | ')
print()
