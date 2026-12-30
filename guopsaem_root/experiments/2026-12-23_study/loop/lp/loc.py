"""loc.py 이름 바탕 : 같은 갈래를 같은 시간 안에 (가) 한 번에 길게 묻기 (나) X1 초씩 묻고 나누기로 풀어 어느 쪽이 많이 푸는지 견준다. MODE=d 또는 X1 초"""
import sys,os,time,random,math; import numpy as np; sys.path[:0]=['.','lp','cross']; sys.setrecursionlimit(20000); exec(open('lp/longask.py').read().split("pre=[e.gi")[0].replace('"""longask','"""x'))
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]; OUT={}
import eng
for i,g in enumerate(e.g):
    for y_ in eng.acc[g[0]]: OUT.setdefault(y_,[]).append(i)
CV=getattr(e,'conv',None); ZE=np.load('lp/gr1.ze.npy').tolist(); ZT=np.load('lp/gr1.zt.npy').tolist(); src=open('lp/hub5.py').read(); i=src.index('def eff_('); j=src.index('def leaf2('); FAR=.6; ZM=12.; KT=1.
i2=src.index("ZM=float(E.get('ZM'"); exec('\n'.join(l for l in src[i:j].split('\n') if not l.startswith('ZM=') and not l.startswith('FAR=')).split('\nZM=')[0])
def attach():
    D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{random.random()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o')
    while os.path.exists(f'lp/{A}.dbg'): time.sleep(.2)
    open(f'lp/{A}.dbg.t{os.getpid()}','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t{os.getpid()}',f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); return w,r
W_,R_=attach(); tot=[0,0.]
def ask(y,r,u,l):
    t=time.time(); W_.write(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+r}\n"); W_.flush(); a=R_.readline().split(); tot[0]+=1; dt=time.time()-t; tot[1]+=dt; v={'W':1,'L':0}.get(a[0],-1); h=None
    if v<0 and 'N' in a:
        q=a[a.index('N')+1:]
        if len(q)>3 and q[1]=='-1': h=(min(float(q[0]),1e3),float(q[2]),float(q[3]))
    return v,h,dt
class N: __slots__=('y','r','u','v','k','c','tr','p')
def mk(y,r,u,p):
    n=N(); n.y=y; n.r=r; n.u=u; n.v=-1; n.k=None; n.tr=0; n.p=p; n.c=(3.1,1.4) if r else (1.4,3.1); return n
def st(n,v,h):
    if v>=0: n.v=v; n.c=(99.,0.) if v else (0.,99.)
    elif h: a,b=cost_(n.r,h[0],h[1],h[2],n.y); n.c=(a+.5*(n.tr>=.05),b+.5*(n.tr>=.05))
def up(n):
    while n:
        if n.k is not None:
            if any(z.v==0 for z in n.k): n.v=1; n.c=(99.,0.)
            elif all(z.v==1 for z in n.k): n.v=0; n.c=(0.,99.)
            else: q=[z for z in n.k if z.v<0]; n.c=(sum(z.c[1] for z in q),min(z.c[0] for z in q))
        n=n.p
def local(x,X1,B):
    global spent; o_=mk(int(Y[x]),int(R[x]),pre+[int(t) for t in path(x)],None); t=0.; ns=0; v,h,dt=ask(o_.y,o_.r,o_.u,X1); t+=dt; o_.tr=X1; st(o_,v,h)
    while o_.v<0 and t<B:
        n=o_; g=int(o_.c[1]<o_.c[0]) if o_.k else o_.r
        while n.k is not None: q=[z for z in n.k if z.v<0]; n=min(q,key=lambda z:z.c[0]) if g else min(q,key=lambda z:z.c[1]); g=1-g
        if n.tr<X1*.9:
            v,h,dt=ask(n.y,n.r,n.u,X1); t+=dt; n.tr=X1; st(n,v,h); up(n.p)
            if v>=0 or n is not o_ and n.c[1-n.r]>0 and False: continue
            continue
        c={}
        for q in n.u: c[q]=c.get(q,0)+1
        n.k=[mk(e.ix[e.g[q][0][-1]],1-n.r,n.u+[q],n) for q in OUT.get(e.S[n.y],()) if c.get(q,0)<len(e.g[q])]; ns+=1
        if not n.k: n.v=0; n.c=(0.,99.); up(n.p); continue
        for l in (.003,.012):
            for z in n.k:
                if z.v<0: v,h,dt=ask(z.y,z.r,z.u,l); t+=dt; z.tr=l; st(z,v,h)
                if z.v==0: break
            if any(z.v==0 for z in n.k): break
        up(n)
    return o_.v,t,ns
MODE=os.environ['MODE']; B=float(os.environ.get('B','4')); T0=time.time(); out=[]
for x,g in S:
    if time.time()-T0>float(os.environ.get('TT','80')): break
    if MODE=='d': v,h,dt=ask(int(Y[x]),int(R[x]),pre+[int(t) for t in path(x)],B); ns=0
    else: v,dt,ns=local(x,float(MODE),B)
    out.append((x,g,v,dt,ns))
a=np.array(out); np.save(f'lp/loc_{MODE}_{B:g}_{os.environ.get("SEED","1")}.npy',a); W_.close()
print('방식',MODE,'갈래마다 최대',B,'초 | 갈래',len(a),'바라는 답',int((a[:,2]==a[:,1]).sum()),'반대',int(((a[:,2]>=0)&(a[:,2]!=a[:,1])).sum()),'쓴 초',a[:,3].sum().round(1),'나눔',int(a[:,4].sum()))
