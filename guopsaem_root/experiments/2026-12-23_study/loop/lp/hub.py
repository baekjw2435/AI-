"""hub.py 이름 초 [빌릴 상자,..] : 자리 단위 풀기의 새 틀(비동기). 환경 BASE PRE CLS W(일꾼 4) BLK(없으면 cls.py) RS(일꾼 새로 낳는 간격 초)
- 증명은 큰 계산기 M 하나만 읽고, 일꾼은 M 에서 갈라 낳는다(-70). 상자 메모리를 같이 쓰므로 일꾼이 늘어도 메모리가 거의 안 는다.
- 일꾼은 제가 새로 만든 상자만 적어 내고(-71), M 이 받아들인 뒤(-72) 새 일꾼을 낳는다. 바퀴가 없으므로 느린 자리 하나를 모두가 기다리지 않는다.
- 바탕 증명의 자리마다 아래(자식)가 다 풀리면 차례가 온다. 못 풀면 한도를 늘려 다시 묻는다.
lp/이름.hstop 이 있으면 저장하고 멈춤. 뿌리가 풀리면 lp/이름.hdone, 증명은 lp/이름R.ck"""
import faulthandler; faulthandler.register(10,all_threads=False)
import sys,os,time,subprocess,heapq,select,json,signal; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf
A=sys.argv[1]; T=float(sys.argv[2]); LENT=[b for b in (sys.argv[3].split(',') if len(sys.argv)>3 else []) if b]; E=os.environ; W=int(E.get('W','4')); RS=float(E.get('RS','25')); BN=E['BASE']; t0=time.time(); L='lp/'; FD=f'/dev/shm/hub_{A}_{os.getpid()}'; os.makedirs(FD,exist_ok=True)
CLS=E['CLS']; BLK=[w for w in (E['BLK'] if 'BLK' in E else subprocess.run(['python3','lp/cls.py',CLS,BN],capture_output=True,text=True,env=E).stdout.strip()).split(',') if w]
def log(*a): s=time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600))+' '+' '.join(map(str,a)); open(f'{L}{A}.hlog','a').write(s+'\n')
o=nbase.load(f'{L}{BN}.ck'); Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')
opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;"+E.get('OP','')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); mk=lambda: eng.Eng([],E.get('CZ','./lp/coreZ49'),secs=100000,tt=6,opts=opt); e=mk(); M=e.p
SF=f'{L}{A}.hs.npz'; old=np.load(SF,allow_pickle=True) if os.path.exists(SF) else None; ld=[str(x) for x in old['lent']] if old is not None else [BN]+LENT; ld2=[b for b in [BN]+LENT if b not in ld]
allw={e.gi[w] for w in BLK}
for b in ld+ld2: allw|={e.gi[w.split('/')[0]] for l in open(f'{L}{b}.all') for w in l.split()}
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}"); NB=0
def lend(b):
    global NB
    t,big=bxf.share(b); say(f'-61 {t}'); r=M.stdout.readline().split(); big or os.remove(t); assert r[0]=='R'; NB=int(r[2])
for b in ld: lend(b)
N0=NB; n=o.n; VAL=np.full(n,-1,np.int8); ID=np.full(n,-1,np.int64); TR=np.zeros(n,np.float32); FL=0
PRE=E['PRE'].split(','); pre=[e.gi[w] for w in PRE]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]
live=[e.gi[w] for w in E.get('REV','').split(',') if w] or [g for g in sorted({e.gi[w.split('/')[0]] for l in open(f'{L}{BN}.all') for w in l.split()}) if g not in pre]
free=nbase.free(f'{L}{BN}.ck',n,live,[len(e.g[g]) for g in range(len(e.g))]); VAL[free==1]=o.r[free==1]
if old is not None:
    TR[:]=old['tr']; f=f'{L}{A}.hd'; say(f'-72 {f} {N0}'); r=M.stdout.readline().split(); assert r[0]=='R' and r[1]=='1',r[:3]; NB=int(r[2]); xs=old['xs']; ids=np.array(r[4:],dtype=np.int64); assert len(xs)==len(ids); VAL[xs]=old['vs']; ID[xs]=ids
for b in ld2: lend(b)      # 새로 빌린 상자는 저장 때 함께 적힌다
STAMP=np.zeros(n,np.int32); OWN=np.full(n,-1,np.int32); gen=0
# 부모 쪽 이음(CSR)
src=np.repeat(np.arange(n,dtype=np.int32),np.diff(o.ptr)); od=np.argsort(o.kn,kind='stable'); pp=src[od]; pq=np.zeros(n+1,np.int64); np.add.at(pq,o.kn+1,1); pq=np.cumsum(pq)
LV=np.zeros(n,np.int8)
def relive():
    LV[:]=0; r=o.root
    if VAL[r]>=0: return
    fr=np.array([r]); LV[r]=1
    while len(fr):
        k=np.concatenate([o.kn[o.ptr[x]:o.ptr[x+1]] for x in fr]) if len(fr)<2000 else o.kn[np.repeat(o.ptr[fr],np.diff(o.ptr)[fr])+np.concatenate([np.arange(c) for c in np.diff(o.ptr)[fr]])]
        k=np.unique(k); k=k[(LV[k]==0)&(VAL[k]<0)]; LV[k]=1; fr=k
relive(); NEED=np.zeros(n,np.int32); np.add.at(NEED,src,(VAL[o.kn]<0).astype(np.int32))
TP=np.empty(n,np.int32); TP[o.topo[o.topo>=0]]=np.arange((o.topo>=0).sum(),dtype=np.int32)
def mv_(a): return memoryview(a).cast('B').cast({'i1':'b','i4':'i','i8':'q','f4':'f'}[a.dtype.str[1:]])
val,ident,tr,stamp,own,need,lv,ptr,kn,pq_,pp_,tp,par,pg,oy,orr=map(mv_,(VAL,ID,TR,STAMP,OWN,NEED,LV,o.ptr,o.kn,pq,pp,TP,o.par,o.pg,o.y,o.r))
TI=[float(x) for x in E.get('TI','0.004,0.02,0.1,0.5,2.5,12,60,300').split(',')]; nt=len(TI)
def tier(x):
    t=tr[x]*1.01; i=0
    while i<nt and TI[i]<=t: i+=1
    return i
Q=[]      # (층, 차례, 자리) 아래가 다 풀린 자리
def push(x):
    i=tier(x)
    if i<nt: heapq.heappush(Q,(i,tp[x],x))
rd=np.nonzero((LV==1)&(NEED==0))[0]
for x in rd: Q.append((tier(int(x)),tp[int(x)],int(x)))
Q=[q for q in Q if q[0]<nt]; heapq.heapify(Q)
log('시작 바탕',BN,'살림',CLS,'막음',len(BLK),'빌림',','.join(ld+ld2)[:150],f'상자 {NB} 자리 {n} 그대로 쓰는 것 {int(free.sum())} 남은 것 {int(LV.sum())} 바로 할 것 {len(Q)} 읽기 {time.time()-t0:.0f}초')
def path(x):
    r=[]
    while par[x]>=0: r.append(pg[x]); x=par[x]
    return r
class Kid: pass
kids=[]; ser=0
def spawn():
    global ser
    ser+=1; k=Kid(); a,b=f'{FD}/{ser}i',f'{FD}/{ser}o'; os.mkfifo(a); os.mkfifo(b); say(f'-70 {a} {b}'); r=M.stdout.readline().split(); assert r[0]=='K',r; k.pid=int(r[1]); k.w=open(a,'w'); k.r=open(b,'rb',buffering=0); os.unlink(a); os.unlink(b); k.buf=b''; k.out=[]; k.new=[]; k.gen=gen; k.base=int(r[2]); k.t=time.time(); k.H=[]; k.n=ser; k.wait=None; k.hi=False
    while b'\n' not in k.buf: k.buf+=os.read(k.r.fileno(),4096)
    k.buf=k.buf.split(b'\n',1)[1]; kids.append(k); return k
def kill(k):
    try: os.kill(k.pid,9)
    except OSError: pass
    k.w.close(); k.r.close(); kids.remove(k)
def vis(k,x):      # 자식의 증명을 이 일꾼이 볼 수 있는가
    for j in range(ptr[x],ptr[x+1]):
        z=kn[j]
        if val[z]<0 or not (own[z]==k.n or (own[z]<0 and stamp[z]<=k.gen)): return False
    return True
cnt=[0]*(nt+1); ncov=0; flips=0; busy=0.0; deferred=[]
def cover(k,x,v,i):
    global ncov,flips
    val[x]=v; ident[x]=i; own[x]=k.n; k.new.append(x); ncov+=1; flips+=v!=orr[x]
    for j in range(pq_[x],pq_[x+1]):
        p=pp_[j]; need[p]-=1
        if need[p]==0 and val[p]<0 and lv[p]:
            (heapq.heappush(k.H,(tier(p),tp[p],p)) if vis(k,p) else deferred.append(p))
def ask(k,x,l):
    u=pre+path(x); k.w.write(f"-60 {oy[x]} {len(u)} {' '.join(map(str,u))} 0 {l} 20000\n"); k.out.append((x,l,time.time()))
def feed(k):
    s=0
    while k.wait is None:
        c=len(k.out); ex=sum(q[1] for q in k.out)
        if c>=60 or ex>0.25: break
        q=None
        while k.H and (val[k.H[0][2]]>=0 or not lv[k.H[0][2]]): heapq.heappop(k.H)
        while Q and (val[Q[0][2]]>=0 or not lv[Q[0][2]]): heapq.heappop(Q)
        if k.H and (not Q or k.H[0][0]<=Q[0][0]): q=heapq.heappop(k.H)
        elif Q:
            if Q[0][0]==0:      # 처음 훑기: 이어진 자리를 한 덩어리로 맡아야 아래위가 한 일꾼 안에서 이어진다
                for _ in range(400):
                    if not Q or Q[0][0]: break
                    z=heapq.heappop(Q); (heapq.heappush(k.H,z) if val[z[2]]<0 and vis(k,z[2]) else deferred.append(z[2]) if val[z[2]]<0 else None)
                if not k.H: break
                continue
            q=heapq.heappop(Q)
            if q[0]==int(q[0]) and not vis(k,q[2]): deferred.append(q[2]); continue
        if q is None: break
        l=TI[q[0]] if q[0]==int(q[0]) else TI[int(q[0]-0.5)]/8
        if l<=tr[q[2]]*1.001: continue
        if c and l>0.25: heapq.heappush(k.H,q); break
        if l>=2.4 and k.new or l>0.09 and deferred and time.time()-k.t>2 and (k.new or k.gen<gen): heapq.heappush(Q,q); k.hi=True; break
        ask(k,q[2],l); s=1
    if s: k.w.flush()
def reply(k,ln):
    global gen
    r=ln.split()
    if k.wait=='D': k.wait='R'; return
    x,l,t=k.out.pop(0)
    if r[0] in (b'W',b'L'): val[x]<0 and cover(k,x,int(r[0]==b'W'),int(r[2])); cnt[min(nt,tier(x))]+=1
    elif val[x]<0:
        tr[x]=max(tr[x],l); i=tier(x)
        if i<nt and need[x]==0: heapq.heappush(Q if i>=2 else k.H,(i,tp[x],x))
        if l>=0.4:      # 위 자리는 다른 수로 풀릴 수도 있다
            for j in range(pq_[x],pq_[x+1]):
                p=pp_[j]
                if val[p]<0 and lv[p] and tr[p]<l/8*0.97: heapq.heappush(Q,(i-0.5,tp[p],p))
def recycle(k):
    """제가 만든 상자를 M 에 넘기고 새 일꾼으로 바꾼다"""
    global gen,NB
    if k.new:
        f=f'{FD}/d{k.n}'; k.w.write(f"-71 {f} {k.base} {len(k.new)} {' '.join(str(ident[x]) for x in k.new)}\n"); k.w.flush(); b=b''
        while b'\n' not in b:
            c=os.read(k.r.fileno(),4096)
            if not c: raise RuntimeError('일꾼이 죽음')
            b+=c
        say(f'-72 {f} {k.base}'); r=M.stdout.readline().split(); os.remove(f); ok=r[0]=='R' and r[1]=='1' and int(r[3])==len(k.new); assert ok,r[:4]; NB=int(r[2]); gen+=1
        for x,i in zip(k.new,r[4:]): ident[x]=int(i); own[x]=-1; stamp[x]=gen
    for q in k.H: heapq.heappush(Q,q)
    kill(k)
def drop(k):      # 죽은 일꾼: 그 일꾼만 알던 결과를 물린다
    for x in k.new:
        val[x]=-1; ident[x]=-1; own[x]=-1
        for j in range(pq_[x],pq_[x+1]): need[pp_[j]]+=1
    for x in k.new+[q[0] for q in k.out]+[q[2] for q in k.H]:
        if val[x]<0 and need[x]==0: push(x)
    kill(k); log('일꾼이 죽어서 결과',len(k.new),'개를 물림')
def undefer():
    global deferred
    d=deferred; deferred=[]
    for x in d: val[x]<0 and lv[x] and need[x]==0 and push(x)
def avail(): return int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])/1e6
def rebirth():
    """쓸모없는 상자가 쌓이면 저장한 것만 가지고 M 을 새로 낳는다"""
    global M,NB,gen,ld2
    r=save(); M.kill(); M.wait(); M=mk().p; say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}"); [lend(b) for b in ld]; assert NB==N0,(NB,N0); say(f'-72 {L}{A}.hd {N0}'); q=M.stdout.readline().split(); assert q[1]=='1'; NB=int(q[2]); xs=np.load(SF)['xs']; ID[:]=-1; ID[xs]=np.array(q[4:],dtype=np.int64); log('M 새로 낳음',r,f'상자 {NB} 남은 메모리 {avail():.1f}GB')
def save(fin=False):
    global LV
    relive(); kk=np.nonzero(LV)[0]; fr=np.unique(o.kn[np.isin(src,kk)]) if len(kk) else np.array([o.root]); fr=fr[(VAL[fr]>=0)&(ID[fr]>=0)&(OWN[fr]<0)]; f=f'{L}{A}.hd'
    say(f"-71 {f}.t {N0} {len(fr)} {' '.join(map(str,ID[fr]))}"); M.stdout.readline(); np.savez(f'{L}{A}.hs.t.npz',tr=TR,xs=fr,vs=VAL[fr],lent=np.array(ld)); os.replace(f+'.t',f); os.replace(f'{L}{A}.hs.t.npz',SF); return len(kk),len(fr),os.path.getsize(f)/1e6
def stat(tag=''):
    c={}; 
    for x in np.nonzero((LV==1)&(VAL<0)&(NEED==0))[0]: k=round(float(TR[x]),3); c[k]=c.get(k,0)+1
    nl=int(((LV==1)&(VAL<0)).sum()); log(tag,f'{time.time()-t0:.0f}초 남은 {nl} 새로 {ncov} 뒤집힘 {flips} 아래가 풀린 것 {sum(c.values())} 한도별 {sorted(c.items())} 상자 {NB} 일꾼 쓰임 {busy/max(1e-9,W*(time.time()-t1)):.2f}'); return nl
t1=time.time(); ls=t1; lsv=t1; lt=t1; SV=float(E.get('SV','600')); bg=0; lrb=t1
try:
    while VAL[o.root]<0 and time.time()-t0<T and not os.path.exists(f'{L}{A}.hstop'):
        nw=time.time(); busy+=(nw-lt)*sum(bool(k.out) for k in kids); lt=nw
        while len(kids)<W: undefer(); spawn()
        for k in list(kids):
            if not k.out and not k.H and not Q and (k.new or k.gen<gen) : recycle(k); continue
            if not k.out and nw-k.t>RS and (k.new or k.gen<gen or deferred): recycle(k); continue
            if k.hi:
                if not k.out: recycle(k)
            elif nw-k.t<=RS or not (k.new or k.gen<gen): feed(k)
        if not Q and not any(k.out or k.H or k.new for k in kids) and not deferred: log('더 할 것이 없음'); break
        R=[k.r for k in kids if k.out]
        if R:
            for r in select.select(R,[],[],0.2)[0]:
                k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
                if not c: drop(k); continue
                k.buf+=c; *z,k.buf=k.buf.split(b'\n')
                for l_ in z: reply(k,l_)
        else: time.sleep(0.02)
        if nw-ls>float(E.get('ST','30')): relive(); stat(); ls=time.time()
        if nw-lsv>SV: log('저장',*save()); lsv=time.time()
        if NB-N0>1500000 and avail()<float(E.get('MB','4.5')) and nw-lrb>240: bg=1
        if bg:      # 모두 넘긴 다음 새로 낳는다
            for k in list(kids):
                if not k.out: recycle(k)
            if not kids: rebirth(); bg=0; lrb=lsv=time.time()
            else:
                for r in select.select([k.r for k in kids],[],[],0.5)[0]:
                    k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
                    if not c: drop(k); continue
                    k.buf+=c; *z,k.buf=k.buf.split(b'\n')
                    for l_ in z: reply(k,l_)
            continue
    for k in list(kids): (recycle(k) if not k.out else kill(k) if not k.new else None)
    te=time.time()
    while kids and time.time()-te<320:      # 하던 것을 마치고 넘긴다
        for r in select.select([k.r for k in kids],[],[],0.5)[0]:
            k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
            if not c: drop(k); continue
            k.buf+=c; *z,k.buf=k.buf.split(b'\n')
            for l_ in z: reply(k,l_)
        for k in list(kids):
            if not k.out: recycle(k)
            elif max(q[1] for q in k.out)>5 and not k.new: kill(k)
    if VAL[o.root]>=0:
        say(f'-64 {L}{A}R.ck 1 {ID[o.root]}'); M.stdout.readline(); open(f'{L}{A}R.all','w').write('\n'.join('/'.join(e.g[g]) for g in sorted(allw))); open(f'{L}{A}.hdone','w').write('WL'[1-VAL[o.root]] if 0 else 'LW'[VAL[o.root]]); log('!!! 뿌리가 풀림','LW'[VAL[o.root]],f'{time.time()-t0:.0f}초',f'{os.path.getsize(f"{L}{A}R.ck")/1e6:.0f}MB')
    else: stat('끝'); log('저장',*save())
finally:
    for k in list(kids): kill(k)
    M.kill(); subprocess.run(['rm','-rf',FD])
