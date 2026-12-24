"""climb19.py: climb18 + ROOT=초, ROOTN=일꾼수 : 처음에 일꾼 몇이 처음 자리를 함께 오래 묻는다(상자는 서로 나눠 쓴다). climb17.py 이름 일꾼수 증명서 총초 새증명서 바탕 : 막은 단어 WORD를 되살려 증명을 고친다. climb14(고쳐 올라가기)와 pnt2(막힌 자리 풀기)를 한 몸으로.
일꾼은 갈라 낸(fork) 프로세스라 증명과 묶음을 한 벌만 쓴다. 고쳐 올라가는 물음, 막힌 자리 파고들기, 막힌 자리의 위쪽 묻기를 같은 일꾼이 나눠 한다.
climb16과 다른 점: 본뜬 증명이 걸리면 붙잡지 않고 바로 걸린 자리로 건너뛴다(ev3의 lite). 걸린 자리가 있으면 수를 다 펼치지 않는다.
climb15와 다른 점: 막힌 자리를 글자와 마지막 세 수로 무리 지어 대표를 먼저 풀고, 대표가 풀리면 무리의 나머지를 짧게 본떠 푼다. 묶음이 자라면 막힌 자리를 모두 다시 묻는다.
환경변수 WORD=단어,.. LIB=묶음들 REM=풀이기 메모리 한도(GB)"""
import sys,os,subprocess,time
GRP,NW,CERT,TT_,OUT_,BASE=sys.argv[1:7]; NW=int(NW); os.environ['LIVEW']=os.environ['WORD']; T0=time.time()
os.system(f'rm -f /dev/shm/{GRP}.* /dev/shm/{GRP}w*')
r_=subprocess.run([sys.executable,'lp/libload.py',GRP,'1',CERT,'0','-',BASE],capture_output=True,text=True); print(r_.stdout.strip().split('\n')[-1][:100],r_.stderr[-300:] if r_.returncode else '',flush=True)
sys.argv[1]='zz'+GRP; sys.argv[2]='1'; e_=open('lp/ev3.py').read(); h_=e_[e_.index("import sys"):e_.index("def cands(")]
def rp(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
h_=rp(h_,"C=One();","C=type('X',(),{'m':mo(f'/dev/shm/{big}.lib')})();"); h_=rp(h_,"big=out;","big=GRP;"); h_=rp(h_,"Lib.key={};","Lib.key=KT();")
import array
class KT: # 상자 이름표(해시) → 번호. 처음 것은 정렬한 배열 하나로 두어 일꾼들이 함께 쓴다
    def __init__(s): s.h=array.array('q'); s.d=None
    def freeze(s): a=np.array(s.h,dtype=np.int64); s.o=np.argsort(a,kind='stable').astype(np.int32); s.a=a[s.o]; s.h=None; s.d={}
    def get(s,h):
        v=s.d.get(h)
        if v is not None: return v
        j=int(np.searchsorted(s.a,np.int64(h))); return int(s.o[j]) if j<len(s.a) and s.a[j]==h else None
    def setdefault(s,h,i):
        if s.d is None: assert i==len(s.h); s.h.append(h)
        elif s.get(h) is None: s.d[h]=i
    def __setitem__(s,h,i): s.d[h]=i
exec(h_); Lib.key.freeze(); exec(e_[e_.index("def cands("):e_.index("print('@@'+json.dumps({'ready'")]); exec(e_[e_.index("def fresh():"):e_.index("for l in sys.stdin:")])
import gc,queue,traceback,multiprocessing.connection as mc
P('준비',len(pf.Y),len(Lib.Y))
# ---------- 일꾼
def rootidx(i): # 뿌리 상자의 묶음 번호
    rows,rk=dump(pf,[(0,i)],True,True)
    if rk&7==N: return (rk>>3)-OFF
    y,r,cs,_=rows[rk]; give(pf,[(0,i)]); return Lib.key.get(hash((y,r,cs)))
def work(j,cn):
    global nm,C,LK,NS
    nm=f'{GRP}w{j}'; LK=open(f'/dev/shm/{GRP}.lock','a'); C=One(); C.ask(0,0,pre0,.1); cn.send(dict(ready=j))
    while True:
        try: q=cn.recv()
        except EOFError: break
        t=time.time(); a=dict(id=q['id'])
        try:
            sync()
            if q['k']=='mask':
                ok=[]; o=[]; rt_=None
                for b in q['b']:
                    if time.time()-t>q['cap']: o.append((b,None)); continue
                    x=C.ask(0,pf.Y[b],pre0+list(pf.p[b]),q['sec']); o.append((b,x[0]))
                    if x[0]!='?':
                        ok.append((0,x[1]))
                        if b==0: rt_=x[1]
                give(pf,ok); a['res']=o
                if rt_ is not None: a['root']=rootidx(rt_)
            elif q['k']=='save': a['n']=tailsave(NS,q['name'])
            else:
                ids=pre0+[gi[w] for w in q['path']]; y=B.ix[q['y']]
                if q['k']=='ask':
                    x=C.ask(0,y,ids,q['sec']); a['r']=x[0]
                    if x[0]!='?':
                        give(pf,[(0,x[1])])
                        if q.get('root'): a['root']=rootidx(x[1])
                else:
                    r,c,al=solve(y,ids,q['e']); a['r']=r; a['alts']=al; a['s1']=round(time.time()-t,1)
                    if r=='?' and (q['e'].get('full') or not al):
                        kd=[]; ok=[]
                        for g in moves(y,ids):
                            cy=B.ix[B.g[g][0][-1]]; ci=ids+[g]; x=C.ask(0,cy,ci,q['e'].get('kid',.4)); w=B.g[g][0]
                            if x[0]=='?': cc=cands(cy,ci,q['e'].get('ck',8)); kd.append([w,'?',cost(cc,1),cost(cc,0)])
                            else: ok.append((0,x[1])); kd.append([w,x[0],0,0])
                        give(pf,ok); a['kids']=kd
        except Exception as ex: a['err']=repr(ex)[:300]; a['r']='?'; a.setdefault('kids',[]); traceback.print_exc()
        if C.E[0].p.poll() is not None: # 메모리 지킴이가 끈 풀이기는 새로 띄운다
            P('풀이기가 꺼져 새로 띄움'); C=One(); C.ask(0,0,pre0,.1)
        a['s']=round(time.time()-t,1); a['mem']=round(C.mem(),2); cn.send(a)
        try: fresh()
        except Exception: traceback.print_exc()
gc.collect(); gc.freeze(); CN=[]; PID=[]
for j in range(NW):
    x_,y_=mc.Pipe(); pid=os.fork()
    if pid==0:
        for f in CN: f.close()
        x_.close(); f=os.open(f'lp/{GRP}.w{j}.log',os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o644); os.dup2(f,1); os.dup2(f,2)
        try: work(j,y_)
        finally:
            try: C.E[0].p.kill()
            except Exception: pass
            os._exit(0)
    y_.close(); CN.append(x_); PID.append(pid)
import threading,collections
Q=queue.Queue()
def rd(j):
    try:
        while True: Q.put((j,CN[j].recv()))
    except (EOFError,OSError): Q.put((j,dict(dead=1)))
[threading.Thread(target=rd,args=(j,),daemon=True).start() for j in range(NW)]
# ---------- 저울질 나무(pnt2와 같음)
p_=open('lp/pnt2.py').read(); INF=1e9; SC=20.; E0=dict(ask=1,nk=40,nt=2,pt=15,no=1,cap=40,mx=9000,ck=4,kid=.3); E0.update(json.loads(ev('EFF','{}'))); NN={}; ask=[]
q_=p_[p_.index("class Nd:"):p_.index("def gv():")].replace(' N[k]',' NN[k]').replace('not in N:','not in NN:'); assert 'NN[k]=n' in q_; 
for a_,b_ in (("'alts','re')","'alts','re','lazy','full')"),("n.re=False; NN[k]=n","n.re=False; n.lazy=False; n.full=0; NN[k]=n"),("    if 'L' in r or all(x=='W' for x in r):","    if 'L' in r or not n.lazy and all(x=='W' for x in r):"),("    a=(min(c.dl for c in n.kids),min(INF,sum(c.phi for c in n.kids)))\n","    a=(1e6,1e6) if n.lazy else (min(c.dl for c in n.kids),min(INF,sum(c.phi for c in n.kids)))\n    if n.lazy and not n.alts: n.re=True; a=(3,3)\n")): assert q_.count(a_)==1,a_; q_=q_.replace(a_,b_)
q0_="    for _,k,t in opts(n,g)[:12]:\n"; assert q_.count(q0_)==1
q_=q_.replace(q0_,"    O=opts(n,g)\n    if not O and n.lazy: # 본뜬 증명이 바라는 답과 반대쪽뿐이면 수를 다 펼친다\n        if n.busy: return None\n        n.full=1; return p\n    for _,k,t in O[:12]:\n")
exec(q_); exec(p_[p_.index('def pv('):p_.index('def loop(')])
# ---------- 고쳐 올라가기
te=T0+float(TT_); D=[x for x in map(int,open(ev('FIX')).read().split()) if pf.p[x] is not None] if ev('FIX') else deps(pf,cnt).tolist(); inD=set(D); par=collections.defaultdict(list); need={}; R={}; flip=collections.Counter(); root=[None]
for b in D: k={x for x in pf.KD[b][1::2] if x in inD}; need[b]=len(k); [par[x].append(b) for x in k]
ready=collections.deque(b for b in D if need[b]==0); stuck={}; own=collections.defaultdict(list); seen={}; rate=1.; upq=collections.deque(); upf=[0,0,0]; asked={}
P('되살릴 단어',ev('WORD',''),'기대는 상자',len(D),'/',len(pf.Y),'맨 아래',len(ready)); assert 0 in inD
def done(b,r):
    if b in R: return
    R[b]=r; stuck.pop(b,None)
    if r!='LW'[pf.R[b]]: flip[SL[pf.Y[b]]+'LW'[pf.R[b]]]+=1
    for q in par[b]:
        need[q]-=1
        if need[q]==0 and q not in R and q not in stuck: ready.append(q)
def solved(n):
    z=[b for b in own.get(id(n),[]) if b not in R]
    for b in z: done(b,n.r)
    if z: rally(n)
def stick(b):
    if b in R or b in stuck: return
    n=node(SL[pf.Y[b]],[B.g[g][0] for g in pf.p[b]]); stuck[b]=n; own[id(n)].append(b); mem[ck(n)].add(b)
live=lambda b: b==0 or any(q not in R for q in par[b])
CK={}; ck=lambda n: CK.setdefault(id(n),(n.y,*n.path[-3:])); mem=collections.defaultdict(set); quick=collections.OrderedDict(); E1=dict(ask=.3,nk=24,nt=2,pt=6,no=0,cap=12,mx=5000); asz=[0]; QS=[0,0]; tq={}
def rally(n): # 무리의 하나가 풀렸다: 나머지를 짧게 본떠 푼다
    for b in sorted(mem[ck(n)],key=lambda b:-len(pf.p[b])):
        if b in stuck and stuck[b] is not n and time.time()-tq.get(b,0)>400: quick[b]=1; quick.move_to_end(b,last=False)
free=set(); job={}; nid=0; turn=0; last=sv=ls=time.time(); nev=0; MM={}
def send(j,q,x=None):
    global nid
    nid+=1; q['id']=nid; free.discard(j); job[nid]=(q['k'],x,j); CN[j].send(q)
def eff(n):
    e=dict(E0); b=own.get(id(n)); t=WT.get(id(n))
    if b: e['want']='LW'[pf.R[b[0]]]
    elif t: e['want']=t
    if n.lazy and not n.alts and n.n>=2 or n.n>=6 or n.full: e['full']=1
    return e
WT={}
def choose():
    global turn
    turn+=1; H=[(b,n) for b,n in stuck.items() if n.r=='?' and live(b)]
    best={}; bz=collections.Counter()
    for b,n in H:
        k=ck(n); bz[k]+=n.busy
        if n.kids is not None: best[k]=min(best.get(k,INF),min(n.phi,n.dl))
    # 아직 안 본 자리는, 무리에 이미 파고든 대표가 있으면 대표보다 비싸게 친다
    w=lambda n: (min(n.phi,n.dl) if n.kids is not None else 1.5*best[ck(n)]+2 if ck(n) in best else 1)*(1+2*n.busy+bz[ck(n)])
    H.sort(key=(lambda z:(len(z[1].path)*(1+3*z[1].busy),)) if turn%4==0 else (lambda z:(w(z[1]),-len(z[1].path))))
    for b,n in H[:24]:
        g='W' if n.phi<=n.dl else 'L'; h='LW'[g=='L']; p=(pick(n,h) if turn%5==0 else None) or pick(n,g) or pick(n,h)
        if p: return p
def ups():
    """막힌 상자의 위쪽을 바로 물어 본다(막힌 자리를 돌아가는 길이 있을 수 있다)"""
    u=[b for b in dict.fromkeys(q for b in list(stuck) for q in par[b]) if b not in R and b not in stuck and seen.get(b,1<<30)>need[b]][:int(max(10,200*rate))*NW]
    seen.update((b,need[b]) for b in u); upq.extend(u); upf[1]=len(u); upf[2]=0
LONG=float(ev('LONG','0')); lt=collections.Counter(); LS=[0,0]
DB=[0]
def longpick():
    """막힌 자리를 한 자리씩 길게 푼다: 아직 길게 안 물어본 상자(깊은 것부터) → 나무에서 지금 가장 그럴듯한 길 위의 자리(깊은 것부터) → 다시 상자(더 길게)"""
    run={ck(v[1]) for v in job.values() if v[0]=='long'}; H=list({id(n):n for b,n in stuck.items() if n.r=='?' and live(b) and n.n>=1}.values())
    z=[n for n in H if not n.busy and lt[id(n)]==0 and ck(n) not in run]
    if z: return max(z,key=lambda n:len(n.path))
    H.sort(key=lambda n:min(n.phi,n.dl)*(1+n.busy)); c=[]
    for n in H[:12]:
        for g in 'WL':
            m,h=n,g
            for _ in range(40):
                o=opts(m,h) if m.kids else []
                if not o: break
                m,h=o[0][1],o[0][2]
                if m.r=='?' and not m.busy and m.n>=1 and lt[id(m)]<=lt[id(n)] and ck(m) not in run: c.append(m)
        if c: return min(c,key=lambda m:(lt[id(m)],-len(m.path)))
    z=[n for n in H if not n.busy and ck(n) not in run and n.n>2*lt[id(n)]]
    return min(z,key=lambda n:(lt[id(n)],-len(n.path)),default=None)
sweep=collections.deque(D if ev('SWEEP','0')=='1' else [])
def give_work():
    global nev,ls,sv
    while free:
        j=min(free)
        if rootn[0] and not sweep: rootn[0]-=1; send(j,dict(k='ask',y=pf.y,path=[],sec=float(ev('ROOT')),root=1),0); job[nid]=('root',0,j); continue
        if time.time()-sv>900: sv=time.time(); send(j,dict(k='save',name=GRP)); continue
        if ask: n=ask.pop(0); send(j,dict(k='ask',y=n.y,path=n.path,sec=8),n); continue
        if sweep: # 묶음에 이미 답이 있는 상자를 처음에 한꺼번에 훑는다
            b=[x for x in (sweep.popleft() for _ in range(min(400,len(sweep)))) if x not in R]
            if b: send(j,dict(k='mask',b=b,sec=.02,cap=30),3)
            continue
        if any(v[1]==3 for v in job.values() if v[0]=='mask'): return
        if ready:
            k=max(1,min(200,len(ready)//(2*NW)+1)); b=[x for x in (ready.popleft() for _ in range(k)) if x not in R]
            if b: send(j,dict(k='mask',b=b,sec=.4,cap=6),0)
            continue
        if time.time()-ls>150 and stuck: # 묶음이 자랐으면 막힌 상자를 모두 다시 묻는다
            z_=struct.unpack('<Q',C.m[0:8])[0]
            if z_-asz[0]>500000:
                b=[x for x in stuck if live(x)]; ls=time.time(); asz[0]=z_; send(j,dict(k='mask',b=b,sec=.15,cap=60),2); continue
            ls=time.time()-120
        if quick and sum(v[0]=='quick' for v in job.values())<max(1,NW//2):
            b,_=quick.popitem(last=False); n=stuck.get(b)
            if n is not None and n.r=='?' and live(b): QS[0]+=1; tq[b]=time.time(); n.busy+=1; send(j,dict(k='eval',y=n.y,path=n.path,e=dict(E1,want='LW'[pf.R[b]])),(n,[n])); job[nid]=('quick',(n,[n]),j)
            continue
        if not ev('FIX') and not upq and not upf[0] and not any(v[0]=='mask' for v in job.values()): ups()
        if upq and upf[0]<1: b=[x for x in (upq.popleft() for _ in range(min(12,len(upq)))) if x not in R]; upf[0]+=1; send(j,dict(k='mask',b=b,sec=.3,cap=20),1); continue
        if LONG and sum(v[0]=='long' for v in job.values())<max(1,NW-1):
            n=longpick()
            if n is not None: LS[0]+=1; send(j,dict(k='ask',y=n.y,path=n.path,sec=LONG*2**lt[id(n)]),n); job[nid]=('long',n,j); continue
        p=choose()
        if not p and ev('DBG') and time.time()-DB[0]>20:
            DB[0]=time.time(); P('빈손',[(v[0],x_.y if (x_:=v[1][0] if isinstance(v[1],tuple) else v[1]) and hasattr(x_,'y') else '') for v in job.values()])
            for b,n in stuck.items():
                if live(b) and n.r=='?':
                    def dump_(m,d):
                        print('   '+'  '*d,m.y,m.path[-1:],m.r,'phi',round(m.phi,1),'dl',round(m.dl,1),'busy',m.busy,'re',m.re,'lazy',m.lazy,'n',m.n,'kids',None if m.kids is None else [(k.y,k.r) for k in m.kids][:14],'alts',[(al[0],al[1],[(h.y,h.r,t,h.path[-3:]) for h,t in al[2]]) for al in m.alts])
                        if d<3: [dump_(k,d+1) for k in (m.kids or []) if k.r=='?'][:0]; [dump_(h,d+1) for al in m.alts for h,t in al[2]]
                    dump_(n,0); [dump_(k,1) for k in (n.kids or []) if k.r=='?']
        if p: n=p[-1]; [setattr(x,'busy',x.busy+1) for x in p]; nev+=1; send(j,dict(k='eval',y=n.y,path=n.path,e=eff(n)),(n,p)); continue
        if upq: b=[x for x in (upq.popleft() for _ in range(min(12,len(upq)))) if x not in R]; upf[0]+=1; send(j,dict(k='mask',b=b,sec=.3,cap=20),1); continue
        if not job: # 서로 기다리거나 일이 없다: 끝쪽 것부터 그냥 묻는다
            b=sorted((x for x in D if x not in R and x not in stuck),key=lambda x:-len(pf.p[x]))[:40]
            if not b: return
            send(j,dict(k='mask',b=b,sec=.4,cap=20),0); continue
        return
rootn=[int(ev('ROOTN','2')) if float(ev('ROOT','0')) else 0]
while 0 not in R and time.time()<te:
    give_work()
    if not job and len(free)==NW: P('!! 할 일이 없음 막힘',len(stuck)); break
    try: j,a=Q.get(timeout=5)
    except queue.Empty: continue
    if 'dead' in a: P('!! 일꾼이 꺼짐',j,open(f'lp/{GRP}.w{j}.log').read()[-300:]); break
    free.add(j)
    if 'ready' in a: continue
    kind,x,_=job.pop(a['id']); MM[j]=a['mem']
    if a.get('err'): P('!! 오류',kind,a['err'])
    if kind=='save': P('   중간 저장',a.get('n'))
    elif kind=='root':
        P('  처음 자리',a['r'],a['s'],'초')
        if a['r']!='?': root[0]=a['root']; done(0,a['r'])
        else: rootn[0]+=1
    elif kind=='mask':
        if x==1: upf[0]-=1
        if a.get('root') is not None: root[0]=a['root']
        for b,r in a.get('res',[]):
            if r is None:
                if x!=2: (upq if x==1 else sweep if x==3 else ready).append(b)
            elif r!='?':
                upf[2]+=x==1; n_=stuck.get(b); done(b,r)
                if n_ is not None and n_.r=='?': setr(n_,r); rally(n_)
            elif x==0: stick(b)
        if x==1 and not upq and not upf[0] and upf[1]: rate=.5*rate+.5*min(1,2*upf[2]/upf[1])
    elif kind=='long':
        n=x; n.n+=1; lt[id(n)]+=1; LS[1]+=a['r']!='?'; P('  ~',n.y,a['r'],f"{a.get('s','')}초",'깊이',len(n.path),'←',' '.join(n.path[-5:]))
        if a['r']!='?' and n.r=='?': setr(n,a['r']); solved(n)
        elif a['r']=='?' and n.n>=3 and n.lazy: n.re=True
    elif kind=='ask':
        n=x
        if a['r']==n.r: solved(n)
        else:
            n.n+=1; P('확인 다시',n.y,' '.join(n.path[-6:]),n.r,a['r'])
            if a['r']!='?': P('!! 답이 어긋남'); break
            if n.n<4: ask.append(n)
            else: n.r='?'; n.n=0; n.phi=n.dl=3; n.re=True; P('   확인 못 해 다시 엶',n.y,' '.join(n.path[-6:]))
    else:
        n,p=x; [setattr(z,'busy',z.busy-1) for z in p]; n.n+=1; QS[1]+=kind=='quick' and a['r']!='?'; kind=='eval' and P('  ·',n.y,a['r'],f"{a['s']}초",'깊이',len(p),'←',' '.join(n.path[-5:]),'| 걸린',' / '.join(f"{v}{m}:{len(H)}" for v,m,H in a.get('alts',[])[:4]))
        if a['r']!='?': setr(n,a['r']); solved(n)
        elif a.get('err'):
            if n.n>=3: n.phi=n.dl=1e6; [up(z) for z in list(n.par)]
        else:
            n.re=False; old={k.path[-1]:k for k in n.kids or []}; n.lazy='kids' not in a and not old; n.kids=n.kids or []
            if 'kids' in a: n.kids=[]
            for w,r,cw,cl in a.get('kids',[]):
                c=old.get(w) or node(w[-1],n.path+[w],1+cw/SC,1+cl/SC); n not in c.par and c.par.append(n); n.kids.append(c)
                if r!='?' and c.r=='?': c.r=r; c.phi,c.dl=(0,INF) if r=='W' else (INF,0); solved(c)
            n.alts=[]
            for v,m,H in a.get('alts',[]):
                hs=[]
                for y,w,t in H: h=node(y,n.path+w); WT.setdefault(id(h),t); n not in h.par and h.par.append(n); hs.append((h,t))
                if not any(h.r not in ('?',t) for h,t in hs) and any(h.r=='?' for h,t in hs): n.alts.append([v,m,hs])
            up(n)
        if len(p)>1 and p[0].r=='?' and a['r']!='?': up(p[-2])
    if time.time()-last>60:
        last=time.time(); L=[n for b,n in stuck.items() if live(b)]; c=collections.Counter(n.y for n in L)
        P(f"남은 상자 {len(D)-len(R)} 막힘 {len(L)}",' '.join(f'{a}{b}' for a,b in c.most_common(8)),f'뒤집힘 {sum(flip.values())} 저울질 {nev} 무리 {len({ck(n) for n in L})} 본뜸 {QS[1]}/{QS[0]} 길게 {LS[1]}/{LS[0]} 자리 {len(NN)} 묶음 {(struct.unpack("<Q",C.m[0:8])[0]*4)>>20}MB 메모리 {sum(MM.values()):.1f}G')
        for n in sorted(L,key=lambda n:len(n.path))[:2]: P('     ',n.y,' '.join(n.path[-14:]),f'W {n.phi:.0f} L {n.dl:.0f}',pv(n,'W' if n.phi<=n.dl else 'L')[:160])
        open(f'lp/{GRP}.stuck','w').write('\n'.join(f"{n.y}{'LW'[pf.R[b]]} {','.join(n.path)}" for b,n in stuck.items() if live(b))+'\n')
for x in CN: x.close()
time.sleep(1); os.system(f'pkill -f "[c]limb19.py {GRP} " -P {os.getpid()}'); sync(); P('푼 상자',len(R),'/',len(D),'더해진 상자',len(Lib.Y)-NS,'저장',tailsave(NS,GRP))
if 0 in R:
    assert root[0] is not None; rows={}; st=[root[0]]
    for i in st:
        if i in rows: continue
        k=Lib.KD[i]; rows[i]=(Lib.Y[i],Lib.R[i],bytes(Lib.CS[i]),[(k[z],k[z+1]) for z in range(0,len(k),2)]); st+=k[1::2]
    ws=[w for g in cnt for w in pf.ws[g]]; U=[w for w in pf.U if w not in ws]; nw=build((rows,root[0]),pf.y,U,R[0],True); cn=OUT_; P(f'  되살림 {" ".join(ws)} → {cn} 답 {R[0]} (앞 {pf.r}) 상자 {len(nw.Y)} 막은 단어 {nw.nblk}')
    write(nw,cn,False); n0=len(nw.Y); ev('FIX') or ev('NOSHR') or (globals().__setitem__('pf',shrink(cn)),P(f'  줄이기 {n0} → {len(pf.Y)}')); a=subprocess.run(['bash','-c',f'../r5_chk/{ev("VCHK","vchk3")} dict.txt lp/{cn}.grp lp/{cn}.syl <(xz -dc lp/{cn}.cert.xz) < lp/{cn}.q | tail -n 1'],capture_output=True,text=True).stdout; open(f'lp/{cn}.chk','w').write(a); P('  검사',a.strip())
os.system(f'rm -f /dev/shm/{GRP}.* /dev/shm/{GRP}w*'); P('끝',R.get(0,'?'))
