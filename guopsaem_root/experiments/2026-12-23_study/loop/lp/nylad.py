"""nylad.py 이름 바탕 초 끝시각 번호 잎번호 말,말 : 시험. 가까운 증명과 다른 말을 쓴 것으로 치고 먼저 풀고 하나씩 되돌린다. 아래는 nylite.py 의 앞부분 : nyleaf.py 를 가볍게 다시 쓴 것. 본 계산기의 기록을 통째로 읽지 않고(600MB, 40초 절약) 글자와 앞수만 lp/nylite.json 에서 읽는다.
갈래의 제 메모리가 차거나 끊기면 프로그램은 그대로 두고 갈래만 새로 받는다. 한 번 묻는 시간은 많아야 80초. 뉘 밑의 '마지막 한 곳' 잎(nyone.py 의 lp/이름.one)을 예상 몫·거리 비·길 성적 순서로 묻는다.
바라던 답이면 주인 뉘를 곧바로 묻고 상자를 본 계산기에 넘긴다(impk.sh). 반대 답은 작은 상자만 모아 넘긴다. 번호 1 이 25분마다 잎 목록을 새로 뽑는다"""
import sys,os,time,json,random,signal,subprocess,collections,glob
A,BN=sys.argv[1:3]; SEC=float(sys.argv[3]); END=float(sys.argv[4]); ID_=sys.argv[5]; J=json.load(open('lp/nylite.json')); Sy,pre=J['Sy'],J['pre']; rd_=random.Random(int(time.time())); CAP=80.; M_='/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/'
for f in 'try no st pn ch'.split(): open('lp/nyleaf.'+f,'a').close()
now=lambda: time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)); out=lambda *q:print(now(),*q,flush=True); w=r=None; pid=gen=base=0; BF=[]; bt=time.time()
class Cut(Exception): pass
def boom(*_): raise Cut('너무 오래')
signal.signal(signal.SIGALRM,boom)
avail=lambda: next(int(l.split()[1])//1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
def shut():
    global w,r
    for f in (w,r):
        try: f and f.close()
        except OSError: pass
    w=r=None
def opn():
    """본 계산기에게 갈래를 하나 받는다. 본 계산기가 정리 중이면 될 때까지 기다린다"""
    global w,r,pid,gen,base,BF
    shut(); BF=[]
    while time.time()<END and not os.path.exists('lp/nyleaf.stop'):
        if avail()<4000 or os.path.exists(f'lp/{A}.dbg') or not subprocess.run(['pgrep','-f','^python3 lp/[h]ub6.py '+A],capture_output=True).stdout: time.sleep(3); continue
        D=f'{M_}dbg_{os.getpid()}'
        for c in 'io':
            if os.path.exists(D+c): os.unlink(D+c)
            os.mkfifo(D+c)
        try:
            signal.alarm(1200); t_=f'lp/{A}.dbg.{os.getpid()}'; open(t_,'w').write(f'{D}i {D}o\n'); os.replace(t_,f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); k=r.readline().split(); signal.alarm(0)
            if len(k)<3: raise Cut('빈 갈래')
            pid=int(k[1]); base=int(k[2]); gen=int(open(f'/proc/{pid}/stat').read().rsplit(')',1)[1].split()[1]); out('갈래',pid,'본',gen,'상자',base); return True
        except (Cut,OSError,ValueError) as e: signal.alarm(0); out('갈래 못 받음',repr(e)[:60]); shut(); time.sleep(5)
        finally:
            for c in 'io':
                if os.path.exists(D+c): os.unlink(D+c)
    return False
def say(m,lim=300):
    signal.alarm(int(lim))
    try: w.write(m+'\n'); w.flush(); q=r.readline().split()
    except OSError: q=[]
    finally: signal.alarm(0)
    if not q: raise Cut('끊김')
    return q
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{pid}/smaps_rollup') if l.startswith('Private_Dirty'))
ask=lambda y,want,p,t: say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t} 20000 100 300 0 1 0 2 0",t*2+60)
def wadd(n=40):
    for _ in range(n):
        if not os.path.exists(f'lp/{A}.add'): return True
        time.sleep(2)
    return False
def flush(force=False):
    global BF,bt
    if not BF or not (force or len(BF)>=12 or time.time()-bt>240) or not wadd(15): return
    l=[]
    for x,key,g in BF:
        f=f'{M_}{A}.nybox/kpnbox{x}'; say(f'-71 {f} {base} 1 {key}')
        if g>0 or os.path.getsize(f)<1000000: l.append(f'{f} {base}')
    BF=[]; bt=time.time()
    if l and os.path.exists(f'/proc/{gen}') and wadd(5): t_=f'lp/{A}.add.{os.getpid()}'; open(t_,'w').write('\n'.join(l)+'\n'); os.replace(t_,f'lp/{A}.add'); out('잎 넘김',len(l))
def give(x,key):
    f=f'{M_}{A}.kpnbox{x}'; z=say(f'-71 {f} {base} 1 {key}'); open(f'lp/wkx.{x}','w').write(f'상자 내보내기 {f} {base} {gen} {z} {os.path.getsize(f)//1024} KB\n'); wadd()
    return subprocess.run(['bash','lp/impk.sh',str(x),f'lp/wkx.{x}'],capture_output=True,text=True).stdout.strip()[:12]
def pick():
    tr=collections.Counter(open('lp/nyleaf.try').read().split()); no=set(open('lp/nyleaf.no').read().split()); ok_=set(open('lp/n2.ok').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; LF=[json.loads(l) for l in open(f'lp/{A}.one')]
    PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}; CW=collections.Counter(); CF=collections.Counter(); PR={}; bs=set().union(*[open(f).read().split() for f in glob.glob('lp/nyleaf.busy*') if not f.endswith('busy'+ID_)])
    for l in open('lp/nyleaf.ch'): q=l.split(); CW[q[0]]+=q[1]=='1'; CF[q[0]]+=float(q[2]) if q[1]!='1' else 0
    for l in open(f'lp/{A}.nypr'): q=l.split(); PR[int(q[0])]=(int(q[1]),dict((z.split(':')[0],float(z.split(':')[1])) for z in q[2:]))
    cn=collections.Counter((q[0],q[2]) for d in LF for q in d[5] if str(d[0]) not in no); Z=[]
    for d in LF:
        x=str(d[0]); o_=[q for q in d[5] if str(q[0]) in cr and str(q[0]) not in ok_]
        if x in no or x in bs or not o_: continue
        p=0
        for q in o_: m,v=PR.get(q[0],(30,{})); p+=(v.get(q[2],0.004)+0.004)/cn[q[0],q[2]]*2**(-(m-8)/5)
        k=PN.get(x)
        if k: nr,fr=int(k[1])+1,int(k[2])+1; p*=max(0.03,min(8,fr/nr))*max(0.3,min(3,(2500/nr)**0.5))
        cw=max((CW[q[3]],q[3]) for q in o_); p*=(1+10*cw[0])/(1+CF[cw[1]]/300/(1+cw[0])); n=tr[x]; t=SEC*(1,4,8,16)[min(3,n)]; Z.append((t*(1 if n<4 else 3**(n-3))/p,rd_.random(),min(CAP,t),d,o_))
    return min(Z,key=lambda q:q[:2])[2:] if Z else None
def fresh():
    if ID_!='1' or time.time()-os.path.getmtime(f'lp/{A}.one')<1500: return
    for s in ('nyone','nyknn'): subprocess.run(f'timeout 300 bash lp/lim.sh python3 lp/{s}.py {A} {BN} > lp/{s}.out 2>&1',shell=True)
    os.utime(f'lp/{A}.one'); out('잎 목록 새로 뽑음')

x=int(sys.argv[6]); d=next(d for d in map(json.loads,open(f'lp/{A}.one')) if d[0]==x); W=[int(t) for t in sys.argv[7].split(',')]; T0=time.time(); opn()
def go(ex,t):
    u=time.time(); q=ask(d[1],d[3],pre+d[4]+list(ex),t); i=q.index('P') if 'P' in q else -1; print([NMS[g] for g in ex],q[1],f'{time.time()-u:.1f}초',q[i+1:i+3] if i>0 else '',flush=True); return q[1]
NMS=json.load(open('lp/gnames.json')); go(W,10)
for g in W: go([g],SEC)
go([],SEC); print('모두',round(time.time()-T0))
