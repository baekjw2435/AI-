"""pvab.py 이름 바탕 pv1 pv2 : (1) 두 짐작이 이미 풀린 새 갈래의 답을 얼마나 맞히나 (2) 같은 미해결 갈래들을 두 짐작으로 LIM 초씩 물어 푸는 수를 견준다(도는 계산기를 둘 갈라 쓴다)"""
import sys,os,time,random; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,P1,P2=sys.argv[1:5]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); PNV=dict(zip(d['pvk'].tolist(),map(tuple,d['pvv'].tolist()))); random.seed(int(os.environ.get('SEED','1')))
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
def rdpv(f):
    q=open(f).read().split('\n'); m={}
    for l in q[1:]:
        t=l.split()
        if len(t)<3: continue
        m[int(t[0])]=(float(t[1]),{int(t[3+2*i]):float(t[4+2*i]) for i in range(int(t[2]))})
    return m
xs=[int(x) for x in d['xs'] if x>=n0]; random.shuffle(xs); xs=xs[:6000]
for f in (P1,P2):
    m=rdpv(f); a=b=0; ll=0.
    for x in xs:
        q=m.get(int(Y[x])); s=0. if q is None else q[0]+sum(q[1].get(g,0.) for g in path(x)); s=max(-8,min(8,s)); p=1/(1+np.exp(-s)); t=V[x]==1; b+=1; a+=(p>.5)==t; ll-=np.log(p if t else 1-p)
    print(f,'풀린 새 갈래',b,'맞힘',round(a/b,3),'로그손실',round(ll/b,3),flush=True)
lf=[x for x in range(n0,len(Y)) if L[x] and V[x]<0 and x not in spl and x in PNV]; lf.sort(key=lambda x:min(PNV[x])); lf=lf[:int(len(lf)*.35)]; random.shuffle(lf); S=lf[:int(os.environ.get('NS','400'))]; LM=float(os.environ.get('LIM','0.06'))
def attach(pv):
    D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{random.random()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o')
    while os.path.exists(f'lp/{A}.dbg'): time.sleep(.2)
    open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); w.write(f'-75 {pv}\n'); w.flush(); print('짐작 읽음',r.readline().strip()[:60],flush=True); return w,r
E_=[attach(P1),attach(P2)]; res=[]; tm=[0.,0.]; T0=time.time()
for i,x in enumerate(S):
    if time.time()-T0>float(os.environ.get('TT','60')): break
    u=pre+[int(t) for t in path(x)]; row=[]
    for k in ((0,1) if i&1 else (1,0)):
        w,r=E_[k]; t=time.time(); w.write(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {LM} {20000+R[x]}\n"); w.flush(); a=r.readline().split()[0]; tm[k]+=time.time()-t; row.append((k,{'W':1,'L':0}.get(a,-1)))
    res.append(dict(row))
[w.close() for w,r in E_]; a=np.array([[q[0],q[1]] for q in res]); print('같은 갈래',len(a),LM,'초씩 | 옛 짐작 푼 수',int((a[:,0]>=0).sum()),f'{tm[0]:.1f}초','새 짐작 푼 수',int((a[:,1]>=0).sum()),f'{tm[1]:.1f}초','둘 다',int(((a>=0).all(1)).sum()),'서로 다른 답',int(((a>=0).all(1)&(a[:,0]!=a[:,1])).sum()))
