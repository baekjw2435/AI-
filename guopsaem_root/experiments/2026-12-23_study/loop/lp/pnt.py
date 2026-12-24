"""pnt.py 이름 일꾼수 증명서 총초 새묶음 바탕 : 표준입력 "글자 쓴단어,.." 자리마다, 여러 수를 저울질하며(증명 수 탐색) 쉬운 쪽부터 파고들어 푼다.
잎마다 일꾼(ev.py)이 '비슷한 증명 본떠 풀기'를 짧게 하고, 안 되면 한 수씩 펼친다. 어려움의 어림은 고칠 상자 수. 환경변수 LIVEW LIB"""
import sys,subprocess,threading,queue,json,time,os,shutil
nm,NW,cert,T,out,base=sys.argv[1:7]; NW=int(NW); T=float(T); t0=time.time()
def P(*a): print(f'{time.time()-t0:6.0f}',*a,flush=True)
E0=dict(ask=2,nk=24,nt=3,pt=12,cap=30,mx=250); E0.update(json.loads(os.environ.get('EFF','{}'))); INF=1e9; SC=float(os.environ.get('SC','20'))
Q=queue.Queue(); W=[]
def rd(j,p):
    lg=open(f'lp/{nm}.w{j}.log','w')
    for l in p.stdout:
        if l.startswith('@@'): Q.put((j,json.loads(l[2:])))
        else: lg.write(l); lg.flush()
    Q.put((j,{'dead':1}))
os.system(f'rm -f /dev/shm/{nm}.*'); ev_=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1'); r=subprocess.run([sys.executable,'lp/libload.py',nm,'1',cert,'0','-',base],capture_output=True,text=True,env=ev_); P(r.stdout.strip().split('\n')[-1][:100])
for j in range(NW):
    p=subprocess.Popen([sys.executable,'lp/ev.py',f'{nm}w{j}','1',cert,str(T+600),nm,base],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(f'lp/{nm}.e{j}','w'),text=True,env=dict(os.environ,PYTHONHASHSEED='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')); W.append(p); threading.Thread(target=rd,args=(j,p),daemon=True).start(); time.sleep(float(os.environ.get('GAP','6')))
free=set(); N={}; job={}; nid=0; ask=[]
class Nd:
    __slots__=('y','path','r','phi','dl','kids','par','busy','n')
def node(y,path,phi=1,dl=1):
    k=(y,tuple(sorted(path)))
    if k not in N: n=Nd(); n.y=y; n.path=path; n.r='?'; n.phi=phi; n.dl=dl; n.kids=None; n.par=[]; n.busy=0; n.n=0; N[k]=n
    return N[k]
def setr(n,r):
    if n.r!='?': return
    n.r=r; n.phi,n.dl=(0,INF) if r=='W' else (INF,0); [up(p) for p in list(n.par)]
def up(n):
    if n.r!='?' or n.kids is None: return
    r=[c.r for c in n.kids]
    if 'L' in r or all(x=='W' for x in r):
        ask.append(n); n.r='W' if 'L' in r else 'L'; n.phi,n.dl=(0,INF) if n.r=='W' else (INF,0); [up(p) for p in list(n.par)]; return
    a=(min(c.dl for c in n.kids),min(INF,sum(c.phi for c in n.kids)))
    if a!=(n.phi,n.dl): n.phi,n.dl=a; [up(p) for p in list(n.par)]
def pick(n):
    p=[n]
    while n.kids is not None:
        c=[k for k in n.kids if k.r=='?' and not (k.kids is None and k.busy)]
        if not c: return None
        c.sort(key=lambda k:k.dl*(1+k.busy)); n=c[0]; p.append(n)
        if len(p)>80: return None
    return None if n.busy else p
def send(j,q):
    global nid; nid+=1; q['id']=nid; free.discard(j); W[j].stdin.write(json.dumps(q)+'\n'); W[j].stdin.flush(); return nid
def pv(n):
    o=[]
    while n.kids:
        c=[k for k in n.kids if k.r=='?'] or n.kids; c.sort(key=lambda k:k.dl); n=c[0]; o.append(n.path[-1]); 
        if len(o)>40: break
    return ' '.join(o)
def loop(root,te):
    last=sv=time.time()
    while True:
        if out!='-' and time.time()-sv>1200 and free and not ask: sv=time.time(); j=min(free); job[send(j,dict(k='save',name=out))]=('save',None,None)
        while free and ask: n=ask.pop(0); j=min(free); job[send(j,dict(k='ask',y=n.y,path=n.path,sec=8))]=('ask',n,None)
        if root.r!='?' and not ask and not any(v[0]=='ask' for v in job.values()): return
        if time.time()>te and root.r=='?': return
        while free and root.r=='?':
            p=pick(root)
            if not p: break
            n=p[-1]; [setattr(x,'busy',x.busy+1) for x in p]; j=min(free); job[send(j,dict(k='eval',y=n.y,path=n.path,e=E0))]=('eval',n,p)
        try: j,a=Q.get(timeout=5)
        except queue.Empty: continue
        if 'dead' in a: P('!! 일꾼이 꺼짐',j,open(f'lp/{nm}.e{j}').read()[-300:]); free.discard(j); W[j]=None; 
        if 'dead' in a: 
            if not any(W): return
            continue
        free.add(j)
        if 'ready' in a: P('일꾼 준비',j); continue
        kind,n,p=job.pop(a['id'])
        if a.get('err'): P('!! 오류',a['err'])
        if kind=='save': P('   중간 저장',a['n']); continue
        if kind=='ask':
            if a['r']!=n.r:
                n.n+=1; P('확인 다시',n.y,' '.join(n.path[-6:]),n.r,a['r'])
                if a['r']!='?': P('!! 답이 어긋남'); return
                if n.n<4: ask.append(n)
                else: P('!! 확인 못 함',n.y,' '.join(n.path))
            continue
        [setattr(x,'busy',x.busy-1) for x in p]; n.n+=1; d=n.path[len(root.path):]
        if a['r']!='?': P(f"{n.y} {a['r']}  {a['s']}초 ←",' '.join(d)); setr(n,a['r'])
        elif a.get('err'):
            if n.n>=3: n.phi=n.dl=1e6; [up(p) for p in list(n.par)]
        elif n.kids is None:
            n.kids=[]
            for w,r,cw,cl in a['kids']:
                c=node(w[-1],n.path+[w],1+cw/SC,1+cl/SC); c.par.append(n); n.kids.append(c)
                if r!='?' and c.r=='?': c.r=r; c.phi,c.dl=(0,INF) if r=='W' else (INF,0)
            P(f"{n.y} ? {a['s']}초 ←",' '.join(d),'| 모름',' '.join(k.path[-1] for k in n.kids if k.r=='?')); up(n)
        if time.time()-last>60: last=time.time(); P(f'== W까지 {root.phi:.1f} L까지 {root.dl:.1f} 자리 {len(N)} 푼 것 {sum(x.r!="?" for x in N.values())} 메모리 {a["mem"]}G 줄기: {pv(root)[:200]}')
for l in sys.stdin:
    if not l.strip(): continue
    a=l.split(); n=node(a[0],a[1].split(',') if len(a)>1 else []); t=time.time(); loop(n,t0+T); P('######',a[0],'←',' '.join(n.path),'→',n.r,f'{time.time()-t:.0f}초')
while job:
    try: j,a=Q.get(timeout=120)
    except queue.Empty: break
    if 'id' in a: job.pop(a['id'],None); free.add(j)
if free and out!='-':
    j=min(free); send(j,dict(k='save',name=out))
    while True:
        jj,a=Q.get(timeout=300)
        if a.get('k')=='save': P('저장',out,a['n']); break
[p.kill() for p in W if p]; os.system(f'pkill -f "[e]v.py {nm}w"; rm -f /dev/shm/{nm}w* /dev/shm/{nm}.*')
