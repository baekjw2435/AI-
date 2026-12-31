"""kpn5.py 이름 바탕 길목 초 : 열쇠 말 사다리(여러 일꾼). kpn4 를 새로 쓴 것.
마디 = '이 자리의 답이 want 인가'. 펼치기: 빼면 바로 풀리는 말(묶음) G 를 찾고, G 를 뺀 판의 증명을 온전한 판에서 걸어 G 가 쓰인 뒤의 자리만 숙제로 단다.
굳히기(settle): 한 갈래의 숙제가 다 풀리면, 그 증명을 개수 한도 없이 처음부터 다시 걸으며 아래 자리부터 하나씩 계산기에 물어 진짜 상자로 남긴다. 빠진 답이 있으면 새 숙제로 붙는다. 굳히기를 마친 마디만 풀린 것으로 친다.
일꾼끼리는 상자 파일로 주고받는다(-71/-72). TT 에는 계산기가 직접 답한 것만, PLAN 에는 마디마다 통한 열쇠를 적어 이어 하기에 쓴다. 환경 LN PT W KM DC ORD LG SH TT"""
import sys,threading,pickle,random,tempfile; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; src_=open('lp/amp3.py').read(); exec(src_[:src_.index("if __name__=='__main__':")])
E_=os.environ.get; LM=float(LM); PT=float(E_('PT','50')); NW=int(E_('W','3')); KM=int(E_('KM','9')); RA=float(E_('RA','1')); LG=float(E_('LG','60')); ORD=E_('ORD','max'); DC=float(E_('DC','5')); SH=int(E_('SH','4')); LP=len(pre); sys.setrecursionlimit(10**5); threading.stack_size(64<<20); INF=10**9
NRO='PNS 0;NEAR 1'; hub={ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤뻑웅형팡' if c in ix}; GL=[e.gi[t] for t in '뻑하면,첩첩,첩혈쌍웅,늠균,겅겅,쟁첩,면쟁,면긍,휼방지쟁,틀기름,형성면'.split(',')]; P2=[g for g in range(N) if to[g] in hub and any(m in hub for m in src[g])]
st=collections.Counter(); tm_=collections.Counter(); KC=collections.Counter(); TT={}; PLAN={}; ND={}; box=[]; fno=[0]; live={}; lk=threading.RLock(); done=[0]; T0=time.time(); SHM=tempfile.mkdtemp(prefix='kpn_',dir='/dev/shm'); TF=E_('TT',f'lp/{A}.k5tt')
key=lambda y,b:(y,tuple(sorted(b))); over=lambda: time.time()-T0>PT or done[0]; CM=E_('CM','deep')
def lc(b,y=None,hard=False):
    """잎 값. deep: 깊을수록 싸다(kpn5) / flat: 모두 1 / mob: 남은 답의 수로 매기고, 1초 물어도 모르면 갑절"""
    if CM=='deep': return max(.15,2.**((66-(len(b)-LP))/DC))
    if CM=='flat' or y is None: return 1.
    return (.5+.25*len(kids(y,b)))*(2. if hard else 1.)
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
class Ses:
    def __init__(s,i):
        s.i=i; s.got=set(); s.id={}; s.last=[]; D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}_{i}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); s.w=open(D+'i','w'); s.r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); s.r.readline(); time.sleep(.5); s.base=int([l.split()[-1] for l in open(f'lp/{A}.hlog').read()[-200000:].split('\n') if '살펴보기 K' in l][-1]); s.w.write('-20 PNS 0\n-20 NEAR 1\n')
    def raw(s,y,v,sec):
        s.w.write(f"-60 {y} {len(v)} {' '.join(map(str,v))} 0 {sec} 20000\n"); s.w.flush(); q=s.r.readline().split(); s.last=q; st['물음']+=1; return q[0] if q else '!'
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
        s.w.write(f"-71 {f} {s.base} 1 {i_}\n"); s.w.flush(); s.r.readline(); z=os.path.getsize(f)//1024; st['적은 KB']+=z
        with lk: n.file=(s.i,f); live[f]=z
        tm_['주고받기']+=time.time()-t
    def load(s,n):
        w=n.file
        if w is None or w[0]==s.i or w[1] in s.got: return False
        t=time.time(); s.got.add(w[1])
        with lk:
            if not os.path.exists(w[1]): return False
            g=SHM+f'/r{s.i}'; os.link(w[1],g+'n'); os.replace(g+'n',g)
        s.w.write(f'-72 {g} {s.base}\n'); s.w.flush(); q=s.r.readline().split(); ok=q[:2]==['R','1']; st['받은 묶음' if ok else '받기 실패!!']+=1; ok or print('받기 실패',q[:5],os.path.getsize(g),flush=True); tm_['주고받기']+=time.time()-t; return ok
    def walk(s,y,b,want,G,bx=False,lim=12,tm=5):
        """돌려줌: 숙제 {열쇠:(글자,쓴 말,바라는 답)} / {} 다 풀림 / None 이 길로는 안 됨. bx: 굳히기"""
        memo={}; t0=time.time(); a=np.array(cap); np.subtract.at(a,b,1); GG=[g for g in G for _ in range(int(a[g]))]; GS=set(G)
        if bx: lim=INF; tm=150
        def harden(y,b,k,want):
            for l in (.1,.5,2.):
                q=s.raw(y,b,l)
                if q in 'LW': break
            st['상자 됨' if q==want else '상자 반대!!' if q in 'LW' else '상자 안 됨']+=1
            if q==want: TT[k]=q; s.id[k]=s.last[2]
        def f(y,b,want):
            k=key(y,b)
            if k in memo: return memo[k]
            v=TT.get(k)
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
                kn=[h for h in K if TT.get(key(to[h],b+[h]))=='L']; c=[h for h in K if h not in GS and h not in kn and s.ak(to[h],b+[h]+GG)=='L']; c.sort(key=lambda h:len(kids(to[h],b+[h])))
                for h in kn+c[:3]:
                    z=f(to[h],b+[h],'L')
                    if z is not None and (r is None or len(z)<len(r)): r=z
                    if r is not None and not r: break
                if r is None or r:
                    for h in K:
                        if h in GS and h not in kn:
                            q=s.ak(to[h],b+[h])
                            if q=='L': r=f(to[h],b+[h],'L') if bx else {}; r={} if r is None else r; break
                            if q!='W' and (r is None or len(r)>1): r={key(to[h],b+[h]):(to[h],b+[h],'L')}
                if r is None and not c and not kn: r={k:(y,b,want)}
            else:
                r={}
                for h in K:
                    if h in GS:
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
class Nd: __slots__=('y','b','want','alt','par','v','dep','busy','c','nm','hint','ff','st','file')
def nd(y,b,want,dep,par,nmz,hint):
    k=(key(y,b),want); n=ND.get(k)
    if n is None:
        n=Nd(); n.y=y; n.b=b; n.want=want; n.alt=None; n.par=[]; n.v=None; n.dep=dep; n.busy=False; n.c=lc(b,y); n.nm=nmz; n.hint=hint; n.ff=False; n.st=False; n.file=None; ND[k]=n; q=TT.get(k[0]); q and setv(n,q==want)
    if par is not None and par not in n.par: n.par.append(par)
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
        t=time.time(); r=s.walk(n.y,n.b,n.want,G,bx=True); tm_['굳히기']+=time.time()-t; k=key(n.y,n.b)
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
def pick(root):
    n=root
    while True:
        if n.alt is None: return None if n.busy or n.v is not None else n
        best=None
        for G,ch in n.alt:
            o_=[c for c in ch if c.v is None]; v=sum(c.c for c in ch)*(1+.5*sum(bool(c.busy) for c in o_))
            if o_ and (best is None or v<best[0]): best=(v,o_)
        if best is None: return None
        o_=[c for c in best[1] if not (c.alt is None and c.busy)]
        if not o_: return None
        n=(max if ORD=='max' else min)(o_,key=lambda c:c.c*(1+random.random()*.2))
def expand(s,n):
    b,y,want=n.b,n.y,n.want; k=key(y,b); t=time.time(); q=s.ak(y,b,RA); tm_['직접']+=time.time()-t
    if q in 'LW':
        with lk: setv(n,q==want); st['바로 풀린 숙제' if q==want else '반대인 숙제']+=1
        if q==want: s.give(n)
        return
    al=[]; h_=n.hint
    if not n.ff:
        t=time.time(); K=[PLAN[k]] if k in PLAN else s.keysets(y,b,want,n.hint); tm_['열쇠 찾기']+=time.time()-t; h_=list(dict.fromkeys([g for G in K for g in G]+n.hint))[:16]; bad=0
        for G in K[:KM]:
            if over(): return
            t=time.time(); o_=s.walk(y,b,want,G); t=time.time()-t; g0=G[0] if G else -1
            if o_ is None: st['안 되는 열쇠']+=1; tm_['걷기 헛됨']+=t; KC[y,want,g0]-=.5; bad+=1; continue
            if k in o_: st['제자리 열쇠']+=1; tm_['걷기 헛됨']+=t; bad+=1; continue
            tm_['걷기 됨']+=t; al.append((G,o_))
            if len(o_)<=2 or len(al)>=2: break
        st['열쇠로 펼침' if al else '열쇠 없음']+=1
    if not al:
        o_={h:s.ak(to[h],b+[h],.3) for h in kids(y,b)}; st['답으로 펼침']+=1
        if want=='W': al=[((h,),{} if q=='L' else {key(to[h],b+[h]):(to[h],b+[h],'L')}) for h,q in o_.items() if q!='W']
        else: al=[] if any(q=='L' for q in o_.values()) else [((),{key(to[h],b+[h]):(to[h],b+[h],'W') for h,q in o_.items() if q!='W'})]
        n.ff=True
    with lk:
        n.alt=[(G,[nd(y2,b2,w2,n.dep+1,n,' '.join(nm(h) for h in b2[len(b):]),h_) for y2,b2,w2 in o_.values()]) for G,o_ in al]
        if n.dep<=SH: print('  '*n.dep+f"{n.nm} {Sy[y]} {want}?",'| 갈래',[('+'.join(nm(g) for g in G) or '모든 답',len(ch)) for G,ch in n.alt][:6],f'{time.time()-T0:.0f}초',flush=True)
def work(i):
    s=S_[i]
    try:
        while not over() and root.v is None:
            with lk:
                n=pick(root)
                if n is not None: n.busy=True
            if n is None: time.sleep(.05); tm_['쉼']+=.05; continue
            expand(s,n)
            with lk: n.busy=False
            settle(s,n)
            if root.v is not None: done[0]=1
    except Exception:
        import traceback; traceback.print_exc(file=sys.stdout); sys.stdout.flush(); done[0]=1
def save():
    with lk: d=dict(TT); p=dict(PLAN)
    if os.path.exists(TF): q=pickle.load(open(TF,'rb')); q[0].update(d); q[1].update(p); d,p=q
    pickle.dump((d,p),open(f'{TF}.{os.getpid()}','wb'),4); os.replace(f'{TF}.{os.getpid()}',TF)
def rep(): return f"{time.time()-T0:.0f}초 뿌리 값 {root.c:.1f} 마디 {len(ND)} 산 잎 {sum(n.alt is None and n.v is None for n in list(ND.values()))} 깊은 {max(n.dep for n in list(ND.values()))} {dict(st)} 파일 {sum(live.values())//1024}MB 초 { {k:round(v) for k,v in tm_.items()} }"
if __name__=='__main__':
    x=int(NM); L_=[e.gi[t] for t in E_('LN','').split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); want='W' if bool(R[x])==(len(L_)%2==0) else 'L'; S_=[]
    for i in range(NW): S_.append(Ses(i)); i<NW-1 and time.sleep(6)
    if os.path.exists(TF): d,p=pickle.load(open(TF,'rb')); TT.update(d); PLAN.update(p); print('이어 쓰는 답',len(TT),'통한 열쇠',len(PLAN),flush=True)
    T0=time.time(); root=nd(y,b,want,0,None,'',[]); print(x,'깊이',len(b)-len(pre),'일꾼',NW,flush=True); th=[threading.Thread(target=work,args=(i,),daemon=True) for i in range(NW)]; [t.start() for t in th]; nx=LG
    while any(t.is_alive() for t in th):
        time.sleep(.5)
        if time.time()-T0>nx: nx+=LG; save(); print('---',rep(),flush=True)
        if time.time()-T0>PT+170: break
    save(); print(x,'답',{1:want,0:'반대',None:'모름'}[root.v],rep(),flush=True); pickle.dump([(n.y,n.b,n.want,n.dep,n.nm) for n in ND.values() if n.alt is None and n.v is None],open(f'{TF}.leaf','wb'),4)
    if root.v==1:
        for s in S_:
            s.load(root); q=s.raw(y,b,20); print('  다시 물어 상자로:',q,s.last[:4],flush=True)
            if q in 'LW': f=os.path.abspath(f'lp/{A}.kpnbox{x}'); s.w.write(f'-71 {f} {s.base} 1 {s.last[2]}\n'); s.w.flush(); print('  상자 내보내기',f,s.base,s.r.readline().strip(),os.path.getsize(f)//1024,'KB',flush=True); break
    for s in S_: s.w.close()
    import shutil; shutil.rmtree(SHM,ignore_errors=True)
