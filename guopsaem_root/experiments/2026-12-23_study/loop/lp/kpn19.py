"""kpn5.py 이름 바탕 길목 초 : 열쇠 말 사다리(여러 일꾼). kpn4 를 새로 쓴 것.
마디 = '이 자리의 답이 want 인가'. 펼치기: 빼면 바로 풀리는 말(묶음) G 를 찾고, G 를 뺀 판의 증명을 온전한 판에서 걸어 G 가 쓰인 뒤의 자리만 숙제로 단다.
굳히기(settle): 한 갈래의 숙제가 다 풀리면, 그 증명을 개수 한도 없이 처음부터 다시 걸으며 아래 자리부터 하나씩 계산기에 물어 진짜 상자로 남긴다. 빠진 답이 있으면 새 숙제로 붙는다. 굳히기를 마친 마디만 풀린 것으로 친다.
일꾼끼리는 상자 파일로 주고받는다(-71/-72). TT 에는 계산기가 직접 답한 것만, PLAN 에는 마디마다 통한 열쇠를 적어 이어 하기에 쓴다. 환경 LN PT W KM DC ORD LG SH TT"""
import sys,threading,pickle,random,tempfile; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; src_=open('lp/amp3.py').read(); exec(src_[:src_.index("if __name__=='__main__':")])
E_=os.environ.get; LM=float(LM); PT=float(E_('PT','50')); NW=int(E_('W','3')); KM=int(E_('KM','9')); RA=float(E_('RA','1')); LV=int(E_('LV','6')); LG=float(E_('LG','60')); ORD=E_('ORD','max'); DC=float(E_('DC','5')); SH=int(E_('SH','4')); LP=len(pre); sys.setrecursionlimit(10**5); threading.stack_size(64<<20); INF=10**9
NRO='PNS 0;NEAR 1'; hub={ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤뻑웅형팡' if c in ix}; GL=[e.gi[t] for t in '뻑하면,첩첩,첩혈쌍웅,늠균,겅겅,쟁첩,면쟁,면긍,휼방지쟁,틀기름,형성면'.split(',')]; P2=[g for g in range(N) if to[g] in hub and any(m in hub for m in src[g])]
st=collections.Counter(); tm_=collections.Counter(); KC=collections.Counter(); TT={}; PLAN={}; ND={}; box=[]; fno=[0]; live={}; lk=threading.RLock(); lkS=threading.Lock(); B0=float(E_('B0','45')); BR=float(E_('BR','2')); done=[0]; T0=time.time(); SHM=tempfile.mkdtemp(prefix='kpn_',dir='/dev/shm'); TF=E_('TT',f'lp/{A}.k5tt')
key=lambda y,b:np.array([y]+sorted(b),np.int16).tobytes(); over=lambda: time.time()-T0>PT or done[0]; CM=E_('CM','deep'); LM=float(E_('LMW',LM)); WB=int(E_('WB','3')); TM=float(E_('TM','5'))      # 걸을 때 한 번 묻는 초 / 우리 차례에서 걸어 볼 답의 수 / 걷기 한 번의 한도 초
def lc(b,y=None,hard=False):
    """잎 값. deep: 깊을수록 싸다(kpn5) / flat: 모두 1 / mob: 남은 답의 수로 매기고, 1초 물어도 모르면 갑절"""
    if CM=='deep': return max(.15,2.**((66-(len(b)-LP))/DC))
    if CM=='flat' or y is None: return 1.
    return (.5+.25*len(kids(y,b)))*(2. if hard else 1.)
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
EP=[0]
def pipe2(D,ask):
    """이름 붙은 두 관을 만들고 상대가 열 때까지 기다린다. ask() 는 열어 달라는 부탁(덮였을 수 있어 40초마다 다시)"""
    os.mkfifo(D+'i'); os.mkfifo(D+'o'); t=time.time(); fd=-1
    while fd<0:
        ask(D+'i',D+'o'); u=time.time()
        while fd<0 and time.time()-u<40:
            try: fd=os.open(D+'i',os.O_WRONLY|os.O_NONBLOCK)
            except OSError: time.sleep(.1)
        if time.time()-t>900: raise SystemExit('본 계산기가 답하지 않음')
    os.set_blocking(fd,True); w=os.fdopen(fd,'w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); return w,r,r.readline().split()
def joinall():
    """일꾼 모두를 같은 순간의 본 계산기에서 갈라져 나오게 한다(0번을 얻고, 0번에서 나머지를 바로 가른다).
    그래야 갈라질 때의 상자 수(base)가 모두 같아, 일꾼끼리 주고받는 상자 파일 속 번호가 어긋나지 않는다. lkS 를 쥔 채로 부른다"""
    EP[0]+=1; D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{EP[0]}_'
    w,r,q=pipe2(D+'0',hubask); base=int(q[2]); gen=int(open(f'/proc/{q[1]}/stat').read().rsplit(')',1)[1].split()[1]); new=[(w,r)]; one=[0]; pids=[int(q[1])]
    for i in range(1,len(S_)):
        def ask(a,b): one[0]==i or (one.__setitem__(0,i),w.write(f'-70 {a} {b}\n'),w.flush())
        w2,r2,q2=pipe2(D+str(i),ask); p=r.readline().split(); assert p[0]=='K' and int(q2[2])==base,(p,q2,base); new.append((w2,r2)); pids.append(int(q2[1]))
    for s,(w2,r2) in zip(S_,new): w2.write('-20 PNS 0\n-20 NEAR 1\n'); w2.flush(); s.new=(w2,r2,base,gen,EP[0]); s.pid=pids[s.i]
def mem(): return next(int(l.split()[1])//1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
def dirty(p):
    try: return next(int(l.split()[1])//1024 for l in open(f'/proc/{p}/smaps_rollup') if l.startswith('Private_Dirty'))
    except (OSError,StopIteration): return 0
def rejoin(s):
    """메모리가 모자라면 이 일꾼만 본 계산기에서 새로 갈라져 나온다. 예전 것이 저만 쓰던 메모리를 돌려준다. 푼 숙제의 상자는 파일에 있어 다시 읽을 수 있다"""
    if time.time()-s.t0<60 or mem()>MLOW: return
    z=[(dirty(q.pid),q.i) for q in S_]
    if max(z)[1]!=s.i or max(z)[0]<400: return
    if not lkS.acquire(False): return
    try:
        if s.new is not None: return
        EP[0]+=1; t=time.time(); D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{EP[0]}_'; w,r_,q=pipe2(D+'r',hubask); gen=int(open(f'/proc/{q[1]}/stat').read().rsplit(')',1)[1].split()[1]); w.write('-20 PNS 0\n-20 NEAR 1\n'); w.flush(); s.w.close(); s.new=(w,r_,int(q[2]),gen,EP[0]); s.pid=int(q[1]); s.adopt(); st['일꾼 갈이']+=1; tm_['일꾼 갈이']+=time.time()-t; print(f'일꾼 {s.i} 갈이 {max(z)[0]}MB 돌려줌, 남은 메모리 {mem()}MB {time.time()-T0:.0f}초',flush=True)
    finally: lkS.release()
def hubask(a,b): open(f'lp/{A}.dbg.{os.getpid()}','w').write(f'{a} {b}\n'); os.replace(f'lp/{A}.dbg.{os.getpid()}',f'lp/{A}.dbg')
MLOW=int(E_('MLOW','3800'))
class Ses:
    def __init__(s,i): s.i=i; s.got=set(); s.id={}; s.last=[]; s.w=s.r=s.new=None; s.ep=0; s.base=s.gen=-1; s.pid=0; s.t0=time.time()
    def adopt(s): s.w,s.r,s.base,s.gen,s.ep=s.new; s.new=None; s.id.clear(); s.got.clear(); s.t0=time.time()
    def say1(s,m):
        """한 줄 묻고 한 줄 받기. 그사이 다시 이었으면(또는 끊겨서 다시 이으면) 예전 번호가 든 말은 보내지 않고 None"""
        if s.new is not None:
            with lkS: s.adopt()
            return None
        try: s.w.write(m); s.w.flush(); q=s.r.readline()
        except (BrokenPipeError,OSError): q=''
        if q: return q.split()
        st['다시 이음']+=1; print('끊겨서 다시 잇기',s.i,f'{time.time()-T0:.0f}초',flush=True)
        with lkS:
            if s.new is None: joinall()
            s.adopt()
        return None
    def raw(s,y,v,sec):
        for _ in range(8):
            q=s.say1(f"-60 {y} {len(v)} {' '.join(map(str,v))} 0 {sec} 20000\n"); st['물음']+=1
            if q: s.last=q; return q[0]
        return '!'
    def ak(s,y,b,l=None):
        k=key(y,b); v=TT.get(k)
        if v: return v
        q=s.raw(y,b,l or LM)
        if q in 'LW': TT[k]=q; s.id[k]=s.last[2]
        return q
    def give(s,n):
        """풀린 마디의 증명 상자를 파일로 적어 둔다. 다른 일꾼은 필요할 때만 읽는다"""
        i_=s.id.get(key(n.y,n.b)); t=time.time()
        if i_ is None or NW<2: return
        with lk: fno[0]+=1; f=f'{SHM}/{fno[0]}'
        if s.say1(f"-71 {f} {s.base} 1 {i_}\n") is None or not os.path.exists(f): return
        z=os.path.getsize(f)//1024; st['적은 KB']+=z
        with lk: n.file=(s.i,f,s.ep,s.base,s.gen); live[f]=z
        tm_['주고받기']+=time.time()-t
    def load(s,n):
        w=n.file
        if w is None or w[0]==s.i and w[2]==s.ep or w[4]!=s.gen or w[1] in s.got: return False
        t=time.time(); s.got.add(w[1])
        with lk:
            if not os.path.exists(w[1]): return False
            g=SHM+f'/r{s.i}'; os.link(w[1],g+'n'); os.replace(g+'n',g)
        q=s.say1(f'-72 {g} {w[3]}\n') or []; ok=q[:2]==['R','1']; st['받은 묶음' if ok else '받기 실패!!']+=1; ok or print('받기 실패',q[:5],os.path.getsize(g),flush=True); tm_['주고받기']+=time.time()-t; return ok
    def walk(s,y,b,want,G,bx=False,lim=12,tm=None,tb=150,wb=0):
        """돌려줌: 숙제 {열쇠:(글자,쓴 말,바라는 답)} / {} 다 풀림 / None 이 길로는 안 됨. bx: 굳히기"""
        memo={}; t0=time.time(); nb_=any(g>=N for g in G); a=np.array(cap); np.subtract.at(a,b,1); GG=[]; b0_=list(b); L0_=len(b)
        for g in G:
            if g<N or g>=3*N: GG+=[g%N]*int(a[g%N])
            elif g<2*N: GG.append(g-N)
            else: b0_.remove(g-2*N)
        ga=np.array(cap); np.subtract.at(ga,b0_+GG,1); ga=ga.tolist(); gl=lambda b2:b0_+b2[L0_:]+GG; ng=lambda h,b2:ga[h]-b2[L0_:].count(h)<=0      # gl: 길잡이 판에서 쓴 말, ng: 길잡이 판에는 없는 말인가
        tm=tm or TM
        if bx: lim=INF; tm=tb
        def harden(y,b,k,want):
            for l in (.1,.5,2.,8.):
                q=s.raw(y,b,l)
                if q in 'LW': break
            st['상자 됨' if q==want else '상자 반대!!' if q in 'LW' else '상자 안 됨']+=1
            if q==want: TT[k]=q; s.id[k]=s.last[2]
        def f(y,b,want):
            k=key(y,b)
            if k in memo: return memo[k]
            v=TT.get(k)
            if bx and time.time()-t0>tm: memo[k]={} if k in s.id and v==want else {k:(y,b,want)}; return memo[k]
            if bx:
                if v and v!=want: memo[k]=None; return None
                if k in s.id: memo[k]={}; return {}
                n=ND.get((k,want)); n is not None and n.v==1 and s.load(n); q=s.raw(y,b,.1)
                if q not in 'LW' and (v or n is not None and n.v==1): q=s.raw(y,b,1.5)
                if q in 'LW': TT[k]=q; s.id[k]=s.last[2]
            else: q=v or s.ak(y,b)
            if q in 'LW': memo[k]={} if q==want else None; return memo[k]
            if time.time()-t0>tm: return {k:(y,b,want)}
            K=kids(y,b); r=None
            if want=='W':
                kn=[h for h in K if TT.get(key(to[h],b+[h]))=='L']; c=[h for h in K if h not in kn and not ng(h,b) and s.ak(to[h],gl(b+[h]))=='L']; c.sort(key=lambda h:len(kids(to[h],b+[h])))
                for h in kn+c[:wb or (3 if bx else WB)]:
                    z=f(to[h],b+[h],'L')
                    if z is not None and (r is None or len(z)<len(r)): r=z
                    if r is not None and not r: break
                if r is None or r:
                    for h in K:
                        if h not in kn and ng(h,b):
                            q=s.ak(to[h],b+[h])
                            if q=='L': r=f(to[h],b+[h],'L') if bx else {}; r={} if r is None else r; break
                            if q!='W' and (r is None or len(r)>1): r={key(to[h],b+[h]):(to[h],b+[h],'L')}
                if r is None and (nb_ and len(K)>len(set(kn+c[:wb or (3 if bx else WB)])) or not c and not kn): r={k:(y,b,want)}      # 길잡이가 고른 답은 졌지만 다른 답이 남아 있다: 이 자리를 숙제로
            else:
                r={}
                for h in K:
                    if ng(h,b):
                        q=s.ak(to[h],b+[h])
                        if q=='L': r=None; break
                        if q!='W' or bx:
                            n=ND.get((key(to[h],b+[h]),'W'))
                            if bx and (q=='W' or n is not None and n.v==1): z=f(to[h],b+[h],'W')
                            else: z={key(to[h],b+[h]):(to[h],b+[h],'W')}
                            if z is None: r=None; break
                            r.update(z)
                        continue
                    z=f(to[h],b+[h],'W')
                    if z is None: r=None; break
                    r.update(z)
                    if len(r)>lim: r={k:(y,b,want)}; st['너무 많음']+=1; break      # 다 세지 못했으면 이 자리 자체를 숙제로 남긴다
            if nb_ and want=='W' and r and len(b)>L0_ and k not in r and not all((q_,z_[2]) in SEED for q_,z_ in r.items()):
                tr=set(kn+c[:wb or (3 if bx else WB)]); H_=[h for h in K if h not in tr and TT.get(key(to[h],b+[h]))!='W' and s.ak(to[h],b+[h])!='W'][:6]
                if H_: SEED[k,want]=[(G,r)]+[((h+3*N,),{} if TT.get(key(to[h],b+[h]))=='L' else {key(to[h],b+[h]):(to[h],b+[h],'L')}) for h in H_]; st['갈래째 올림']+=1; r={k:(y,b,want)}
            memo[k]=r
            if bx and r=={}: harden(y,b,k,want)
            return r
        return f(y,b,want)
    def keysets(s,y,b,want,hint):
        a=np.array(cap); np.subtract.at(a,b,1); full=lambda G:b+[g for g in G for _ in range(int(a[g]))]; P=[h for h in dict.fromkeys(hint+GL) if a[h]>0]; r=[(h,) for h in P if s.ak(y,full([h]),.06)==want]; r.sort(key=lambda G:-KC[y,want,G[0]])
        if r: return r
        for pool in (P,[g for g in P2 if a[g]>0]):
            if not pool or s.ak(y,full(pool),.4)!=want: continue
            for rev in (0,1):
                G=list(pool)
                for h in (list(G) if rev else list(reversed(G))):
                    if over(): break
                    q=[z for z in G if z!=h]
                    if q and s.ak(y,full(q),.06)==want: G=q
                if len(G)<len(pool) or len(G)<=4: r.append(tuple(sorted(G)))
            if r: return list(dict.fromkeys(r))
        return r
SEED={}; READY=[]
class Nd: __slots__=('y','b','want','alt','par','v','dep','busy','c','nm','hint','ff','st','file','foc','sp','sub','wd')
def nd(y,b,want,dep,par,nmz,hint):
    k=(key(y,b),want); n=ND.get(k)
    if n is None:
        n=Nd(); n.y=y; n.b=b; n.want=want; n.alt=None; n.par=[]; n.v=None; n.dep=dep; n.busy=False; n.c=lc(b,y); n.nm=nmz; n.hint=hint; n.ff=False; n.st=False; n.file=None; n.foc=-1; n.sp=0.; n.sub=0.; n.wd=0; ND[k]=n; q=TT.get(k[0]); q and setv(n,q==want)
    if par is not None and par not in n.par: n.par.append(par)
    z=SEED.pop((k[0],want),None)
    if z and n.v is None:
        have={G for G,_ in n.alt or ()}; n.alt=(n.alt or [])+[(G,[nd(y2,b2,w2,dep+1,n,' '.join(nm(h) for h in b2[len(b):]),hint) for y2,b2,w2 in o.values()]) for G,o in z if G not in have]; n.c=min(sum(c.c for c in ch)+.05*max(0,len(ch)-1)+.02*len(G) for G,ch in n.alt); any(all(c.v==1 for c in ch) for G,ch in n.alt) and READY.append(n)
    return n
def setv(n,ok): n.v=1 if ok else 0; n.c=0. if ok else INF
def ready(n): return next((G for G,ch in n.alt or () if all(c.v==1 for c in ch)),None) if n.v is None else None
def settle(s,n):
    """n 의 값을 다시 셈하고 위로 올린다. 숙제가 다 풀린 갈래가 있으면 굳힌다"""
    q=[n]
    while q:
        n=q.pop()
        with lk:
            if n.v is not None: q.extend(n.par) if n.v in (0,1) and any(p.v is None for p in n.par) and not n.st else None; n.st=n.v is not None; continue
            if n.alt is None: continue
            n.alt=[(G,ch) for G,ch in n.alt if all(c.v!=0 for c in ch)]; G=ready(n)
            if G is not None:
                if n.st: continue
                n.st=True
        if G is None:
            with lk:
                o_=n.c
                if n.alt: n.c=min(sum(c.c for c in ch)+.05*(len(ch)-1)+.02*len(G) for G,ch in n.alt)
                elif not n.ff: n.alt=None; n.ff=True; n.c=3.*lc(n.b,n.y,True)
                else: setv(n,False); st['반대로 정해진 마디']+=1
                if n.c!=o_: q.extend(n.par)
            continue
        t=time.time(); r=s.walk(n.y,n.b,n.want,G,bx=True); k=key(n.y,n.b)
        for _ in range(5):      # 시간이 다 되어 멈췄지만 남은 숙제가 모두 이미 풀린 것이면, 상자 없이 끝내지 않고 이어서 굳힌다(만든 상자는 남아 있어 갈수록 빨라진다)
            if k in s.id or not r and r is not None and _>0 or r is None or k in r or any((c:=ND.get((k2,w2))) is None or c.v!=1 for k2,(_y,_b,w2) in r.items()) or time.time()-T0>PT+120: break
            st['이어 굳히기']+=1; r=s.walk(n.y,n.b,n.want,G,bx=True)
        tm_['굳히기']+=time.time()-t
        with lk:
            if r is None: n.alt=[(g_,ch) for g_,ch in n.alt if g_!=G]; st['굳히다 뒤집힘!!']+=1; n.st=False; q.append(n); continue
            z=[nd(y2,b2,w2,n.dep+1,n,' '.join(nm(h) for h in b2[len(n.b):]),n.hint) for y2,b2,w2 in r.values() if key(y2,b2)!=k]
            if r and any(c.v!=1 for c in z) or k in r:
                if k in r: n.alt=[(g_,ch) for g_,ch in n.alt if g_!=G]; st['굳히기 시간 넘김']+=1
                else: n.alt=[(g_,list(dict.fromkeys(ch+z)) if g_==G else ch) for g_,ch in n.alt]; st['굳히다 찾은 빠진 숙제']+=len(z)
                n.st=False; q.append(n); continue
            setv(n,True); PLAN[k]=G; KC[n.y,n.want,G[0] if G else -1]+=1; st['풀린 마디']+=1; q.extend(n.par); n.dep<=SH+2 and print('  '*n.dep+'!!',n.nm,Sy[n.y],'=',n.want,'상자' if k in s.id else '상자 없음',f'{time.time()-T0:.0f}초',flush=True)
        s.give(n); clean([c for G_,ch in n.alt for c in ch])
def clean(ch):      # 윗자리가 모두 정해진 마디의 상자 파일은 더 쓸 일이 없다(내가 만든 임시 파일)
    with lk:
        for c in ch:
            if c.file and c.par and all(p.v is not None for p in c.par): live.pop(c.file[1],None); os.path.exists(c.file[1]) and os.remove(c.file[1]); c.file=None
def pick(root,me=-1):
    """root 아래에서 다음에 펼칠 잎. 다른 일꾼이 붙어 있는 마디 아래로는 가지 않는다"""
    n=root
    while True:
        if n.alt is None: return None if n.busy or n.v is not None else n
        best=None
        for G,ch in n.alt:
            o_=[c for c in ch if c.v is None]; v=sum(c.c for c in ch)*(1+.5*sum(bool(c.busy or c.foc>=0 and c.foc!=me) for c in o_))
            if o_ and (best is None or v<best[0]): best=(v,o_)
        if best is None: return None
        o_=[c for c in best[1] if not (c.alt is None and c.busy) and not (c.foc>=0 and c.foc!=me)]
        if not o_: return None
        n=(max if ORD=='max' else min)(o_,key=lambda c:c.c*(1+random.random()*.2))
def helpleaf(root):
    """붙을 숙제가 없어 노는 일꾼이 도울 잎: 누가 붙어 있든 상관없이, 싼 갈래부터 차례로 뒤져 아무도 안 만지는 첫 잎. 싼 갈래가 다 바쁘면 다음 갈래(다른 열쇠)를 미리 파 본다"""
    seen=set(); q=[root]; cnt=0
    while q and cnt<4000:
        n=q.pop(); cnt+=1
        if id(n) in seen or n.v is not None: continue
        seen.add(id(n))
        if n.alt is None:
            if not n.busy: return n
            continue
        A_=sorted(((sum(c.c*(1+(c.sp+c.sub)/(1.5*B0)) for c in ch if c.v is None),i) for i,(G,ch) in enumerate(n.alt)),reverse=True)      # 맨 뒤에 넣은 것이 먼저 나온다
        for v,i in A_: q.extend(sorted((c for c in n.alt[i][1] if c.v is None),key=lambda c:c.c))
    return None
def focus(root,me):
    """다음에 붙을 숙제와 시간. 뿌리에서 가장 싼 갈래로 내려가며 (가) 아직 B0 초를 받지 못했거나 (나) 아래 숙제들에 쓴 시간이 내가 받은 시간의 BR 배를 넘은 첫 숙제에 붙는다.
    (나) 덕분에 아래가 풀리고 나면 위 숙제가 갑절씩 늘어난 시간으로 다시 차례를 받는다. 깊은 데로만 빠지는 것을 막는다"""
    n=root; pth=[]; seen=set()
    while True:
        if n.alt is None: return (n,B0,pth) if n.foc<0 and not n.busy and n.v is None else None
        A_=sorted((sum(c.c*(1+(c.sp+c.sub)/(1.5*B0)) for c in ch if c.v is None)*(1+.3*sum(c.foc>=0 for c in ch)),i) for i,(G,ch) in enumerate(n.alt) if any(c.v is None for c in ch)); nx=None
        for v,i in A_:
            o_=[c for c in n.alt[i][1] if c.v is None and c.foc<0 and id(c) not in seen]
            if o_: nx=min(o_,key=lambda c:(c.sp+c.sub,random.random())); break
        if nx is None: return None
        seen.add(id(nx)); n=nx
        if n.sp<B0: return n,B0,pth
        if n.sub>BR*n.sp: return n,max(B0,n.sp),pth
        pth.append(n)
nmg=lambda g:nm(g) if g<N else '내기 '+nm(g-3*N) if g>=3*N else '+'+nm(g-N) if g<2*N else '-'+nm(g-2*N); NBK=int(E_('NBK','3')); NBD=int(E_('NBD','16')); NBT=float(E_('NBT','60')); RNB=[]
def gb(b,G):
    b=list(b)
    for g in G:
        if g>=2*N: b.remove(g-2*N)
    return b+[g-N for g in G if N<=g<2*N]
def gof(b,z):
    """쓴 말이 b 인 자리에서 쓴 말이 z 인 풀린 자리를 길잡이로 삼는 표시"""
    ca,cb=collections.Counter(b),collections.Counter(z); return tuple([g+N for g in (cb-ca).elements()]+[g+2*N for g in (ca-cb).elements()])
LIB={}; PCT=np.array([bin(i).count('1') for i in range(256)],np.uint8)
def mklib(x):
    """여태 계산기가 답한 자리(TT) 가운데 진짜로 갈 수 있는 자리만 모아 글자·답마다 비트로 적는다. 진짜인지는 쓴 말들의 첫 글자와 끝 글자가 맞물리는지(오일러 길 조건)로 가린다"""
    t=time.time(); nl=len(e.S); p=list(range(nl))
    def f(i):
        while p[i]!=i: i=p[i]
        return i
    for g in range(N):
        z=list(src[g])
        for q in z[1:]: p[f(q)]=f(z[0])
    h=np.random.default_rng(1).integers(1,1<<62,nl); H=np.array([h[f(i)] for i in range(nl)],np.int64); W_=np.array([H[next(iter(src[g]))]-H[to[g]] if len(src[g]) else 7 for g in range(N)],np.int64); base=int(W_[np.array(pre+[int(q) for q in path(x)])].sum()+H[int(Y[x])]); K=list(TT); A_={}
    for i in range(0,len(K),20000):
        k=K[i:i+20000]; l=np.array([len(q)//2 for q in k]); a=np.frombuffer(b''.join(k),np.int16).astype(np.int64); o_=np.concatenate([[0],np.cumsum(l)]); y=a[o_[:-1]]; w=W_[np.where(a<N,a,0)]; w[o_[:-1]]=0; cs=np.concatenate([[0],np.cumsum(w)])
        for q in np.nonzero(cs[o_[1:]]-cs[o_[:-1]]+H[y]==base)[0].tolist(): A_.setdefault((int(y[q]),TT[k[q]]),[]).append(k[q])
    for (y,v),l in A_.items():
        M_=np.zeros((len(l),N//8+1),np.uint8)
        for i,q in enumerate(l): a=np.frombuffer(q,np.int16)[1:]; np.bitwise_or.at(M_[i],a>>3,(1<<(a&7)).astype(np.uint8))
        LIB[y,v]=(M_,l)
    print('도서관',sum(len(l) for _,l in LIB.values()),f'{time.time()-t:.0f}초',flush=True)
def libn(y,want,b,k):
    """도서관에서 쓴 말이 가장 덜 다른 자리 k개"""
    z=LIB.get((y,want))
    if z is None: return []
    m=np.zeros(z[0].shape[1],np.uint8); a=np.array(b); np.bitwise_or.at(m,a>>3,(1<<(a&7)).astype(np.uint8)); d=PCT[z[0]&~m].sum(1)+1.25*PCT[m&~z[0]].sum(1); o_=np.argsort(d,kind='stable')[:k*3]; r=[gof(b,np.frombuffer(z[1][i],np.int16)[1:].tolist()) for i in o_.tolist() if d[i]<=NBI]; return [G for G in dict.fromkeys(r) if G and not (len(G)==1 and G[0]<2*N and to[G[0]-N] in src[G[0]-N])][:k]
def nbs(s,n,k0=0,k1=1):
    """길잡이로 쓸 이웃: 뿌리는 본 계산기에서 풀린 같은 글자 자리, 그 아래는 이번에 풀린 같은 글자 숙제. 가까운 것부터"""
    if n.dep==0: return []
    with lk: M_=[m for m in list(ND.values()) if m.v==1 and m.y==n.y and m.want==n.want and m is not n]
    c=[]
    for m in M_:
        G=gof(n.b,m.b)
        if len(G)<=NBI: c.append((len(G)+.5*sum(g>=2*N for g in G),len(c),G,m))
    if len(c)<k1+2:
        for G in libn(n.y,n.want,n.b,6): c.append((len(G)+.5*sum(g>=2*N for g in G)+.1,len(c),G,None))
    c.sort(key=lambda t:t[:2]); c=[t for t in c if t[3] is not None or s.raw(n.y,gb(n.b,t[2]),.5)==n.want][k0:k1]; [s.load(m) for _,_,_,m in c if m is not None]; return [G for _,_,G,_ in c]
NBI=int(E_('NBI','8'))
def expand(s,n):
    b,y,want=n.b,n.y,n.want; k=key(y,b); t=time.time(); q=s.ak(y,b,RA); tm_['직접']+=time.time()-t
    if q in 'LW':
        with lk: setv(n,q==want); st['바로 풀린 숙제' if q==want else '반대인 숙제']+=1
        if q==want: s.give(n)
        return
    al=[]; h_=n.hint
    if not n.ff and NBK:
        for G in nbs(s,n):
            if over(): return
            t=time.time(); o_=s.walk(y,b,want,G,bx=True,tb=NBT if n.dep==0 else NBT/4,wb=2); t=time.time()-t; ok_=o_ is not None and k not in o_ and len(o_)<=40; st['이웃 됨' if ok_ else '이웃 안 됨']+=1; tm_['이웃 걷기']+=t
            if n.dep<=SH+1: print('  '*n.dep+'이웃',n.nm,Sy[y],want,' '.join(nmg(g) for g in G),'안 됨' if not ok_ else f'숙제 {len(o_)}',f'{t:.0f}초',flush=True)
            if ok_: al.append((G,o_))
            if ok_ and len(o_)<=2: break
    if not n.ff and not (al and min(len(o) for G,o in al)<=2):
        t=time.time(); K=[PLAN[k]] if k in PLAN else s.keysets(y,b,want,n.hint); tm_['열쇠 찾기']+=time.time()-t; h_=list(dict.fromkeys([g for G in K for g in G if g<N]+n.hint))[:16]; bad=0
        for G in K[:KM]:
            if over(): return
            t=time.time(); o_=s.walk(y,b,want,G); t=time.time()-t; g0=G[0] if G else -1
            if o_ is None: st['안 되는 열쇠']+=1; tm_['걷기 헛됨']+=t; KC[y,want,g0]-=.5; bad+=1; continue
            if k in o_: st['제자리 열쇠']+=1; tm_['걷기 헛됨']+=t; bad+=1; continue
            tm_['걷기 됨']+=t; al.append((G,o_))
            if len(o_)<=2 or len(al)>=(4 if n.dep==0 else 2): break
        st['숙제 수']+=sum(len(o) for G,o in al); st['열쇠로 펼침' if al else '열쇠 없음']+=1
    if not al:
        o_={h:s.ak(to[h],b+[h],.3) for h in kids(y,b)}; st['답으로 펼침']+=1
        if want=='W': al=[((h+3*N,),{} if q=='L' else {key(to[h],b+[h]):(to[h],b+[h],'L')}) for h,q in o_.items() if q!='W']
        else: al=[] if any(q=='L' for q in o_.values()) else [((),{key(to[h],b+[h]):(to[h],b+[h],'W') for h,q in o_.items() if q!='W'})]
        n.ff=True
    with lk:
        n.alt=[(G,[nd(y2,b2,w2,n.dep+1,n,' '.join(nm(h) for h in b2[len(b):]),h_) for y2,b2,w2 in o_.values()]) for G,o_ in al]
        if n.dep<=SH: print('  '*n.dep+f"{n.nm} {Sy[y]} {want}?",'| 갈래',[(' '.join(nmg(g) for g in G) or '모든 답',len(ch)) for G,ch in n.alt][:6],f'{time.time()-T0:.0f}초',flush=True)
RQ=[]
def rootnb(s):
    """뿌리의 이웃 하나를 맡아 걷고 갈래로 단다"""
    with lk:
        if not RQ: return
        G=RQ.pop(0); n=root; busyq[0]+=1
    t=time.time(); o_=s.walk(n.y,n.b,n.want,G,bx=True,tb=NBT,wb=2); t=time.time()-t; ok_=o_ is not None and key(n.y,n.b) not in o_ and len(o_)<=40; st['이웃 됨' if ok_ else '이웃 안 됨']+=1; tm_['이웃 걷기']+=t; print('이웃',' '.join(nmg(g) for g in G),'안 됨' if not ok_ else [' '.join(nm(h) for h in v[1][len(n.b):])+' '+Sy[v[0]]+v[2] for v in o_.values()][:6],f'{t:.0f}초',flush=True)
    with lk:
        busyq[0]-=1
        if ok_ and n.v is None: n.alt=(n.alt or [])+[(G,[nd(y2,b2,w2,1,n,' '.join(nm(h) for h in b2[len(n.b):]),n.hint) for y2,b2,w2 in o_.values()])]
    ok_ and settle(s,n)
busyq=[0]
def widen(s,n):
    """오래 붙어도 안 풀린 숙제에 다른 갈래를 더 단다. 첫 번째: 다른 이웃과 다른 열쇠, 두 번째: 답마다"""
    with lk:
        if n.v is not None or n.alt is None or n.busy or n.wd>=2: return
        n.wd+=1; w=n.wd; n.busy=True; have={G for G,_ in n.alt}
    try:
        y,b,want=n.y,n.b,n.want; k=key(y,b); al=[]; t0=time.time()
        if w==1:
            for G in nbs(s,n) + nbs(s,n,1,3):
                if G in have or over(): continue
                have.add(G); o_=s.walk(y,b,want,G,bx=True,tb=NBT/2 if n.dep==0 else NBT/4,wb=2)
                if o_ is not None and k not in o_ and len(o_)<=40: al.append((G,o_))
            if not n.ff:
                for G in s.keysets(y,b,want,n.hint)[:KM]:
                    if G in have or over() or len(al)>=5: continue
                    have.add(G); o_=s.walk(y,b,want,G)
                    if o_ is not None and k not in o_: al.append((G,o_))
        elif not n.ff:
            o_={h:s.ak(to[h],b+[h],.3) for h in kids(y,b)}
            if want=='W': al=[((h+3*N,),{} if q=='L' else {key(to[h],b+[h]):(to[h],b+[h],'L')}) for h,q in o_.items() if q!='W']
            elif not any(q=='L' for q in o_.values()): al=[((),{key(to[h],b+[h]):(to[h],b+[h],'W') for h,q in o_.items() if q!='W'})]
        with lk:
            if n.v is None and n.alt is not None: n.alt=n.alt+[(G,[nd(y2,b2,w2,n.dep+1,n,' '.join(nm(h) for h in b2[len(b):]),n.hint) for y2,b2,w2 in o.values()]) for G,o in al]
            if w==2 and n.alt is not None: n.ff=True
        st['갈래 더함']+=len(al); tm_['갈래 더하기']+=time.time()-t0; n.dep<=2 and print('  '*n.dep+'갈래 더함',w,n.nm,Sy[y],[(' '.join(nmg(g) for g in G) or '모든 답',len(o)) for G,o in al],f'{time.time()-T0:.0f}초',flush=True)
    finally: n.busy=False
    settle(s,n)
def chain():
    """뿌리에서 가장 싼 갈래의 남은 숙제를 따라 내려간 길"""
    n=root; o=[]
    while n is not None and n.alt and len(o)<9:
        c=[(sum(c.c for c in ch),i) for i,(G,ch) in enumerate(n.alt) if any(c.v is None for c in ch)]
        if not c: break
        i=min(c)[1]; u=[c for c in n.alt[i][1] if c.v is None]; m=max(u,key=lambda c:c.sp+c.sub); o.append(f'[{len(n.alt)}갈래 {len(u)}/{len(n.alt[i][1])}] {m.nm} {Sy[m.y]}{m.want} {m.sp:.0f}+{m.sub:.0f}초'); n=m
    return ' > '.join(o)
def work(i):
    s=S_[i]; f=None; tf=ts=0.; pth=[]; lm_=0
    def drop(f):
        with lk:
            f.foc=-1; f.sp+=time.time()-ts
            for p in pth: p.sub+=time.time()-ts
        st['집중 풂' if f.v==1 else '집중 반대' if f.v==0 else '집중 못 풂']+=1
    try:
        while not over() and root.v is None:
            if f is not None and (f.v is not None or time.time()>tf and (f is not root or f.alt is not None)):
                g_=f; drop(f); f=None
                if g_.v is None and g_.sp>=B0: widen(s,g_); continue
            t_=time.time()-T0
            if f is None or t_-lm_>20: lm_=t_; rejoin(s)
            if READY:
                try: settle(s,READY.pop()); continue
                except IndexError: pass
            if f is None and RQ and root.v is None and (root.alt is None or t_>60 or focus(root,i) is None): rootnb(s); continue
            if f is None and root.alt is None and busyq[0]: time.sleep(.1); tm_['쉼']+=.1; continue
            if f is None and root.alt is not None and root.v is None and not root.busy and root.wd<(t_>60)+(t_>240): widen(s,root); continue
            with lk:
                if f is None:
                    z=(root,B0,[]) if NW==1 and B0>1e5 or root.alt is None and not root.busy else focus(root,i)
                    if z is not None: f,tf,pth=z; f.foc=i; ts=time.time(); tf=ts+(tf if f is not root or NW==1 else 0)
                n=pick(f,i) if f is not None else helpleaf(root)
                if n is not None and f is None: st['도움']+=1
                if n is not None: n.busy=True
            if n is None:
                if f is not None and f.alt is not None: tf=min(tf,time.time()+2)
                time.sleep(.05); tm_['쉼']+=.05; continue
            expand(s,n)
            with lk: n.busy=False
            settle(s,n)
            if root.v is not None: done[0]=1
    except Exception:
        import traceback; traceback.print_exc(file=sys.stdout); sys.stdout.flush(); done[0]=1
def save():
    with lk: d=dict(TT); p=dict(PLAN)      # 열쇠가 짧은 바이트라 메모리가 예전의 1/4
    with open(f'{TF}.{os.getpid()}','wb') as f_: q=pickle.Pickler(f_,4); q.fast=True; q.dump((d,p))
    del d; os.replace(f'{TF}.{os.getpid()}',TF)
def tops():
    """뿌리에서 깊이 3까지의 숙제가 얼마나 풀렸는지"""
    c=collections.Counter()
    for n in list(ND.values()): n.dep<=6 and c.update([(n.dep,{1:'풂',0:'반대',None:'남음'}[n.v])])
    return ' '.join(f'{d}:{c[d,"풂"]}/{c[d,"반대"]}/{c[d,"남음"]}' for d in range(1,7))
def rep(): return f"{time.time()-T0:.0f}초 깊이별 풂/반대/남음 {tops()} 뿌리 값 {root.c:.1f} 마디 {len(ND)} 산 잎 {sum(n.alt is None and n.v is None for n in list(ND.values()))} 깊은 {max(n.dep for n in list(ND.values()))} {dict(st)} 파일 {sum(live.values())//1024}MB 초 { {k:round(v) for k,v in tm_.items()} }"
if __name__=='__main__':
    x=int(NM); L_=[e.gi[t] for t in E_('LN','').split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); want='W' if (bool(R[x])==(len(L_)%2==0))!=bool(E_('FLIP')) else 'L'; S_=[]
    for i in range(NW): S_.append(Ses(i))
    with lkS: joinall()
    for s in S_: s.adopt()
    print('같은 판에서 갈라짐',S_[0].base,'본 계산기',S_[0].gen,flush=True)
    if os.path.exists(TF): TT,PLAN=pickle.load(open(TF,'rb')); [TT.pop(k,None) for k in PLAN]; print('이어 쓰는 답',len(TT),'통한 열쇠',len(PLAN),flush=True)
    if NBK:
        mklib(x)
        J=[int(z) for z in np.nonzero((np.asarray(Y)==y)&(np.asarray(R)==R[x])&(np.asarray(V)==(1 if want=='W' else 0)))[0]]; J+=[int(t) for t in open('lp/n2.ok').read().split() if not E_('FLIP') and int(t) not in J and int(Y[int(t)])==y and R[int(t)]==R[x]]; J=[z for z in J if z!=x]
        z_=sorted((len(G)+.25*sum(g>=2*N for g in G),i,G) for i,G in enumerate(gof(b,pre+[int(t) for t in path(z)]) for z in J)); RNB[:]=list(dict.fromkeys(G for d,_,G in z_[:NBK*6] if 0<len(G)<=NBD))[:NBK*2]; print('풀린 같은 자리',len(J),'이웃',[' '.join(nmg(g) for g in G) for G in RNB],flush=True)
    x_R=bool(R[x]); KS=KL=KN=TR=V=L=rd=o=path=None; import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0); print('메모리',mem(),'나',next(l.split()[1] for l in open('/proc/self/status') if l.startswith('VmRSS')),flush=True)
    RQ[:]=RNB; T0=time.time(); TT.pop(key(y,b),None); root=nd(y,b,want,0,None,'',[]); print(x,'깊이',len(b)-len(pre),'일꾼',NW,flush=True); th=[threading.Thread(target=work,args=(i,),daemon=True) for i in range(NW)]; [t.start() for t in th]; nx=LG; sv=time.time()
    while any(t.is_alive() for t in th):
        time.sleep(.5)
        if time.time()-T0>nx: nx+=LG; time.time()-sv>300 and (save(),globals().__setitem__('sv',time.time())); print('---',rep(),flush=True); print('   길',chain(),flush=True)
        if time.time()-T0>PT+170: break
    save(); print(x,'답',{1:want,0:'반대',None:'모름'}[root.v],rep(),flush=True); pickle.dump([(n.y,n.b,n.want,n.dep,n.nm) for n in ND.values() if n.alt is None and n.v is None],open(f'{TF}.leaf','wb'),4)
    if root.v==0:
        for n in sorted(ND.values(),key=lambda n:len(n.b)):
            if n.v==0 and n.dep<=7: print('   반대',Sy[n.y],n.want,'아님:',' '.join(nm(h) for h in n.b[len(b):]),'계산기가 직접' if TT.get(key(n.y,n.b)) else '답마다 따져서',flush=True)
    if root.v==1:
        for s in S_:
            s.load(root); q=s.raw(y,b,20); print('  다시 물어 상자로:',q,s.last[:4],flush=True)
            if q in 'LW': f=os.path.abspath(f'lp/{A}.kpnbox{x}'); q=s.say1(f'-71 {f} {s.base} 1 {s.last[2]}\n'); print('  상자 내보내기',f,s.base,s.gen,q,os.path.getsize(f)//1024,'KB',flush=True); break
    for s in S_: s.w.close()
    import shutil; shutil.rmtree(SHM,ignore_errors=True)
