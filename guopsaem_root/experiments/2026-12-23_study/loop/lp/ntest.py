"""ntest.py 이름 바탕 글자 단어 초 "설정;.." : 버티는 자리(글자, 이겨야 하는 쪽)에서 그 단어를 낸 뒤를 정한 초 동안 묻는다. 설정마다 같은 자리를 물어 방법을 견준다(도는 계산기를 하나 갈라 쓴다)"""
import sys,os,time,random,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
A,BN,G_,WD,LM,OPT=sys.argv[1:7]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); random.seed(int(os.environ.get('SEED','1'))); cap=[len(g) for g in e.g]; yy=e.ix[G_] if G_!='*' else -1; rr=int(os.environ.get('RR','1')); d_=np.load(f'lp/{A}.hs.npz',allow_pickle=True); sp_=set(d_['sx'].tolist())
Z=[x for x in range(n0) if (G_=='*' and x in sp_ or Y[x]==yy and R[x]==rr) and L[x] and V[x]<0]; 
if os.environ.get('NB'):      # 이웃(쓴 단어 모음의 차이가 NB 이하)이 이번에 풀린 자리만
    G9=len(e.g); xs_=[int(x) for x in d_['xs'] if x<n0 and TR[x]>=0.3]; F=collections.defaultdict(list); [F[(int(Y[x]),int(R[x]))].append(x) for x in xs_ if V[x]==R[x]]
    def vec(x):
        a=np.zeros(G9,np.int8)
        for g in path(x): a[g]+=1
        return a
    C={k:np.array([vec(x) for x in q[:3000]]) for k,q in F.items()}; Z2=[]; far=[]
    for x in Z:
        k=(int(Y[x]),int(R[x]))
        if k not in C: continue
        m=int(np.abs(C[k]-vec(x)).sum(1).min()); far.append(m)
        if m<=int(os.environ['NB']): Z2.append(x)
    print('버티는 자리',len(Z),'풀린 이웃까지 거리',np.percentile(far,[10,25,50,75,90]) if far else '','고른 것',len(Z2),flush=True); Z=Z2
random.shuffle(Z); pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
T9=time.time(); w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); T0=time.time(); print(f'기다림 {T0-T9:.0f}초',end=' ',flush=True); res=''; ts=[]
for s in OPT.split(';'):
    if s.strip(): w.write('-20 '+s.strip()+'\n')
w.flush()
for x in Z[:int(os.environ.get('NM','12'))]:
    if time.time()-T0>float(os.environ.get('TT','90')): break
    u=pre+[int(t) for t in path(x)]; y=int(Y[x]); rr=int(R[x])
    if WD!='-':
        for w_ in WD.split(','): g=e.gi[w_]; u=u+[g]; y=e.ix[e.g[g][0][-1]]
        rr=0
    cu=collections.Counter(u)
    if any(c>cap[g] for g,c in cu.items()): res+='x'; continue
    t=time.time(); w.write(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {LM} {20000+(1 if WD=='-' and rr else 0)}\n"); w.flush(); q_=r.readline().split(); a=q_[0] if q_ else '!'; res+=a[0]; ts.append(time.time()-t); print(e.S[Y[x]]+'LW'[rr],a[0],f'{ts[-1]:.1f}',end=' ',flush=True)
w.close(); print(OPT or '지금 방식',f'{LM:g}초','답',res,'초',' '.join(f'{t:.1f}' for t in ts),flush=True)
