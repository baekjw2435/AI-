"""jaeng.py 이름 바탕 : 쟁볕 말고 다른 답으로 쟁 자리가 이기는지, 몇 자리를 골라 답마다 물어 본다(도는 계산기를 하나 갈라 쓴다)"""
import sys,os,time,random,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); random.seed(int(os.environ.get('SEED','1'))); cap=[len(g) for g in e.g]
F=[x for x in spl if x<n0 and e.S[Y[x]]=='뉘' and R[x]==1 and L[x] and V[x]<0]; Z=[]
for x in F:
    p=[int(t) for t in path(x)]; i=max(j for j in range(len(p)) if e.g[p[j]][0]=='쟁볕'); Z.append(tuple(p[:i]))
Z=list(set(Z)); random.shuffle(Z); pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]; J=[i for i,g in enumerate(e.g) if '쟁' in eng.acc[g[0]]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); T0=time.time(); LM=float(os.environ.get('LIM','0.5')); c=collections.defaultdict(lambda:[0,0,0,0.]); n=0; ok=0; print('쟁 자리',len(Z))
def ask(y,u,l,c_):
    w.write(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+c_}\n"); w.flush(); a=r.readline().split()[0]; return {'W':1,'L':0}.get(a,-1)
for p in Z:
    if time.time()-T0>float(os.environ.get('TT','85')): break
    u=pre+list(p); cu=collections.Counter(u); n+=1; good=0
    for g in J:
        if cu[g]>=cap[g]: continue
        t=time.time(); y=e.ix[e.g[g][0][-1]]; v=ask(y,u+[g],LM,0); a=c[e.g[g][0]]; a[0]+=1; a[1]+=v==0; a[2]+=v==1; a[3]+=time.time()-t; good|=v==0
    ok+=good
w.close(); print('본 자리',n,'이기는 답을 찾은 자리',ok,'초',round(time.time()-T0)); [print('  ',k,'물음',a[0],'이김',a[1],'짐',a[2],'초',round(a[3],1)) for k,a in c.items()]
