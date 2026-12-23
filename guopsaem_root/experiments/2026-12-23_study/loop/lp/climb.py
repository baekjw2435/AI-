"""증명 고치기로 막은 단어를 하나씩 되살리며 오르기.
climb.py 서버 일꾼수 증명서 총초 단어당초 기록이름 [바탕파일=lp/toM.txt] [LIVE=150000] [tt=12]
증명서의 물음은 하나. 하나 되살릴 때마다 저장(기록이름_번호) → vchk2 → 서버를 새로 켜고 불러온다."""
import sys,time,re,json,lzma,collections,subprocess,os,glob
sys.path[:0]=['.','lp','cross']; from naive import W as WW,acc; from hub6 import FW
sv,N,cert,T,Tw,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; bfile=sys.argv[7] if len(sys.argv)>7 else 'lp/toM.txt'; LIVE=sys.argv[8] if len(sys.argv)>8 else '150000'; tt=sys.argv[9] if len(sys.argv)>9 else '12'
base=open(bfile).read().strip(); base=base if base[0]=='%' else '%,'+base; keep={'면'+x for x in base[1:].split(',')[0].split('.') if x}; inbase={w for w in FW if w not in keep}|set(base.split(',')[1:])
t0=time.time(); sys.setrecursionlimit(1000000); LOG=[None]; PR=[None]; cnt=[0]; qn=[0]
def P(*z): print('%5.0f'%(time.time()-t0),*z,flush=True)
def stop():
    if PR[0]:
        ch=subprocess.run(['pgrep','-P',str(PR[0].pid)],capture_output=True,text=True).stdout.split(); PR[0].kill(); [subprocess.run(['kill',c]) for c in ch]; PR[0].wait(); PR[0]=None
    for f in glob.glob(f'/dev/shm/{sv}.*'): os.remove(f)
def start(certs):
    stop(); time.sleep(.5)
    if os.path.exists(f'lp/{sv}.cmd'): os.remove(f'lp/{sv}.cmd')
    PR[0]=subprocess.Popen(['python3','lp/psrv4.py',sv,str(N),LIVE,tt,base],stdout=open(f'lp/{sv}.log','w'),stderr=subprocess.STDOUT,env=dict(os.environ,EXEP='./lp/coreP3n',XMIN='20')); LOG[0]=open(f'lp/{sv}.log','rb'); cnt[0]=0
    for c in certs: l=send(f'load {c}',f'불러옴 {c} '); P('  ',l.strip()[-60:])
buf=[b'']
def send(cmd,key):
    open(f'lp/{sv}.cmd','a').write(cmd+'\n')
    while True:
        d=LOG[0].read()
        if not d:
            if PR[0].poll() is not None: raise RuntimeError('서버가 죽음')
            time.sleep(.03); continue
        buf[0]+=d; L=buf[0].split(b'\n'); buf[0]=L[-1]
        for l in L[:-1]:
            l=l.decode('utf-8','replace')
            if '>>' in l[:12]: continue
            if 'Error' in l: raise RuntimeError(l)
            if key in l: return l
def mem():
    t=0
    for p in subprocess.run(['pgrep','-P',str(PR[0].pid)],capture_output=True,text=True).stdout.split()+[str(PR[0].pid)]:
        try: t+=int([l for l in open(f'/proc/{p}/status') if l.startswith('RssAnon')][0].split()[1])
        except Exception: pass
    return t/2**20
class Pf:
    def __init__(s,nm):
        s.nm=nm; s.G=[l.split() for l in open(f'lp/{nm}.grp')]; S=open(f'lp/{nm}.syl').read().split(); s.gi={w:i for i,ws in enumerate(s.G) for w in ws}; q=open(f'lp/{nm}.q').read().strip().split('\n'); assert len(q)==1; q=q[0].split(); s.y,s.r,s.U=q[0],q[1],q[2:]; su=set(s.U); s.cand=[w for w in dict.fromkeys(s.U) if w in CAND and w not in inbase]
        gw={}; [gw.setdefault(s.gi[w],w) for w in s.cand]; s.cand=list(gw.values()); s.nblk=len([w for w in dict.fromkeys(s.U) if w in CAND and w not in inbase]); s.av0=[sum(x not in su for x in ws) for ws in s.G]; s.B={}; s.first=None
        for l in lzma.open(f'lp/{nm}.cert.xz','rt'):
            h,k=l.rstrip('\n').split('|',1); f=h.split(); b=int(f[0]); s.first=b if s.first is None else s.first; dep=frozenset(gw[g] for g,lo,ub in (map(int,c.split(',')) for c in f[4:]) if g in gw and 0<=ub<=s.av0[g]); s.B[b]=(S[int(f[1])],int(f[2]),dep,[tuple(map(int,t.split(','))) for t in k.split()])
        assert s.B[s.first][0]==s.y; s.st={s.first:(None,None)}; s.o=[s.first]
        for b in s.o:
            c=s.path(b) if s.B[b][3] else None
            for g,k in s.B[b][3]:
                if k not in s.st and s.av0[g]-c[g]>0: s.st[k]=(b,g); s.o.append(k)
        s.dc=collections.Counter(w for b in s.o for w in s.B[b][2]); s.single=set(gw.values())
    def path(s,b):
        L=[]
        while s.st[b][0] is not None: L.append(s.st[b][1]); b=s.st[b][0]
        return collections.Counter(L)
    def used(s,b):
        su=set(s.U); R=[]
        for g,k in s.path(b).items(): R+=[x for x in s.G[g] if x not in su][:k]
        return R
def fix(pf,w,TT):
    te=time.time()+TT; B=pf.B; D=[b for b in pf.o if w in B[b][2]]; H={}
    def ht(b):
        if b not in H: H[b]=1+max([ht(k) for g,k in B[b][3] if k in pf.st and w in B[k][2]],default=-1)
        return H[b]
    for b in D: ht(b)
    D.sort(key=lambda b:H[b]); sb=[x for x in pf.U if x!=w and x not in inbase]; R={}; flip=collections.Counter(); sec,tm=1.0,float(os.environ.get('TM','15'))
    def got(b,r):
        R[b]=r; cnt[0]+=1
        if r!='LW'[B[b][1]]: flip[B[b][0]+'LW'[B[b][1]]]+=1
    def ask(L,t):
        for i in range(0,len(L),60):
            if time.time()>te: return
            c=L[i:i+60]; qn[0]+=1; k0=f'q{qn[0]}_'; l=send(f's {t} '+' '.join(f'{k0}{b}={",".join(sb+pf.used(b))}>{B[b][0]}' for b in c),f' {k0}{c[0]}')
            for m in re.finditer(r' '+re.escape(k0)+r'(\d+)([WL?])(?= )',l):
                if m.group(2)!='?': got(int(m.group(1)),m.group(2))
    def one(b,t):
        U=",".join(sb+(pf.used(b) if b is not None else [])); y=B[b][0] if b is not None else pf.y; l=send(f'q {t} {U}>{y}',f'>{y} 받는 쪽'); r='W' if '받는 쪽 승' in l else 'L' if '받는 쪽 패' in l else '?'
        if r!='?' and b is not None: got(b,r)
        if r!='?' and b is None: cnt[0]+=1
        return r
    P(f' {w}: 기대는 상자 {len(D)} 맨 아래 {sum(H[b]==0 for b in D)} 높이 {max(H.values(),default=0)}'); lp=time.time()
    while time.time()<te:
        todo=[b for b in D if b not in R]
        if not todo: break
        s=set(todo); ready=[b for b in todo if not any(k in s for g,k in B[b][3])]; n0=len(R); ask(ready,sec)
        if time.time()-lp>40: lp=time.time(); P(f'   {w}: 남은 상자 {len(D)-len(R)} 뒤집힘 {sum(flip.values())}')
        if len(R)>n0: continue
        left=[b for b in ready if b not in R]; s=set(left); up=[b for b in todo if b not in s and any(k in s for g,k in B[b][3])][:120]; ask(up,sec) # 막힌 자리의 바로 위: 다른 길이 있는지
        P(f'   {w}: 막힘 {len(left)}자리',' '.join(f'{a}{c}' for a,c in collections.Counter(B[b][0]+'LW'[B[b][1]] for b in left).most_common(8)),f'남은 상자 {len(D)-len(R)} 뒤집힘 {sum(flip.values())} ({sec:.0f}초, 집중 {tm:.0f}초) 메모리 {mem():.1f}G'); lp=time.time()
        if len(R)>n0: continue
        for b in left[:12]:
            if time.time()>te: break
            one(b,tm)
        if len(R)>n0: continue
        if mem()>MEM: P('   메모리 한도'); break
        r=one(None,min(tm*3,60))
        if r!='?': break
        sec*=2; tm*=2
    r=one(None,30); P(f' {w}: 처음 자리 {r} (기대 {pf.r}) 남은 상자 {len([b for b in D if b not in R])}/{len(D)} 뒤집힘 {sum(flip.values())} {dict(flip.most_common(4))}'); return r
MEM=float(os.environ.get('MEM','6')); CAND=set(open('lp/rh5.txt').read().strip().split(',')); k=int(os.environ.get('K0','0')); parts=[x for x in os.environ.get('PARTS','').split(',') if x]
def check(nm):
    r=subprocess.run(['bash','-c',f'../r5_chk/vchk2 dict.txt lp/{nm}.grp lp/{nm}.syl <(xz -dc lp/{nm}.cert.xz) < lp/{nm}.q'],capture_output=True,text=True).stdout; return 'ALL PROVED' in r,r.split('\n')[0][:60] if r else ''
start([cert]+parts); pf=Pf(cert); tried={}
while time.time()-t0<T:
    c=sorted((w for w in pf.cand),key=lambda w:(tried.get(w,0),pf.dc[w]))
    if not c: P('*** 막은 단어 0개 ***'); break
    P(f'== {cert}: 막은 단어 {pf.nblk}',' '.join(f'{w}{pf.dc[w]}' for w in c)[:300]); w=c[0]
    try: r=fix(pf,w,Tw*2**tried.get(w,0))
    except RuntimeError as e: P('서버 오류',str(e)[:100],'→ 다시 켬'); tried[w]=tried.get(w,0)+1; start([cert]+parts); continue
    if r==pf.r:
        k+=1; nm=f'{out}_{k}'; l=send(f'save {nm} 1',f'저장 {nm}'); ok,t=check(nm); P('  저장',nm,t,'검사 통과' if ok else '!! 검사 실패')
        if not ok: break
        [os.remove(f) for x in parts for f in glob.glob(f'lp/{x}.*')]; parts=[]; old=cert; cert=nm; pf=Pf(cert); start([cert]); tried={}
        if k>1 and old.startswith(out+'_') : [os.remove(f) for f in glob.glob(f'lp/{old}.*')]
    elif r!='?': P('!! 반대로 나옴:',w,'를 되살리면 뒤집힌다'); send(f'save {out}_flip 1',f'저장 {out}_flip'); P(check(f'{out}_flip')); break
    else:
        tried[w]=tried.get(w,0)+1; nm=next(x for x in (f'{out}_p{i}' for i in range(99)) if x not in parts)
        if cnt[0]>300 and len(parts)<4: send(f'save {nm} {cnt[0]}',f'저장 {nm}'); os.remove(f'lp/{nm}.q'); parts.append(nm); start([cert]+parts)
        elif mem()>MEM: start([cert]+parts)
P('끝',cert); stop()
