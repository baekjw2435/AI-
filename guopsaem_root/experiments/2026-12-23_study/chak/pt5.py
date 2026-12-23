"""pt.py name tot "LOADs" "TG:who ..." : proof tree for 'B wins'; B only tries moves that win on the door-burnt board D (exact value there), A tries everything.
Leaves are asked on the real board. TG list: solved one after the other (all must be B wins)."""
import sys,os,signal; from pos import *; from facts2 import play
name,tot,LD,TL=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),sys.argv[4].split(); DOOR=[]; DZ=['면착','착샷','샷웰','웰링턴','턴불청']
TS=float(os.environ.get('TS','0.7')); TX=float(os.environ.get('TX','2')); TD=float(os.environ.get('TD','0.4')); SHOW=float(os.environ.get('SHOW','60'))
C=Climb(os.environ.get('EXE','./hd3'),os.environ.get('OPT','LIVE 300000'),tt=8); C.vb=0; L=C.L; g=L.b.gi; dl=lambda: tot-(time.time()-C.T); wr=lambda s: L.p.stdin.write(s+'\n'); DG=sorted({g[w] for w in DOOR}); last=[time.time()]
for c in LD: wr(f'-11 {c}.cert'); L.p.stdin.flush(); C.say('load',c,L.p.stdout.readline().strip())
def burn(X): s=sorted({g[w] for w in X}); wr(f"-8 {len(s)} {' '.join(map(str,s))}")
def hint(on): wr('-9 0'); on and wr(f"-9 {len(DG)} {' '.join(map(str,DG))}")
def pd(): a=L.last.split(' p ')[1].split(); return int(a[0]),int(a[2])
def save(): C.save(name); last[0]=time.time(); C.say('  saved',len(C.LOG),'boxes',L.nb)
def D(u,y,t): return C.ask(u+[w for w in DZ if w not in u],y,min(t,max(.2,dl())))
def ask(u,y,t):
    r=C.ask(u,y,min(t,max(.2,dl()))); 
    if time.time()-last[0]>300: save()
    return r
def opts(y,u):
    s=set(u); o={}
    for w in play(y,s): o.setdefault(g[w],w)
    return list(o.values())
class N: __slots__='y u B r c ch par w dep nask dv'.split()
T={}; DS={g[w] for w in DZ}
def mk(y,u,B,dep,w):
    k=(y,B,tuple(sorted(collections.Counter(g[x] for x in u).items())))
    if k in T: return T[k]
    n=N(); n.y=y;n.u=u;n.B=B;n.dep=dep;n.w=w;n.ch=None;n.par=[];n.nask=0;n.c=1;n.r='?'; T[k]=n; ev(n,TS); return n
def ev(n,t):
    r=ask(n.u,n.y,t); n.nask+=1; n.r=r
    if r=='?': p,d=pd(); n.c=max(1,p if n.B else d); return
    if (r=='W')!=n.B: C.say('!!! A wins',n.y,'B' if n.B else 'A',' '.join(w for w in n.u if w[0]!='면' and w not in U0)); n.c=1e9
    else: n.c=0
good=lambda n: n.r!='?' and (n.r=='W')==n.B
bad=lambda n: n.r!='?' and (n.r=='W')!=n.B
def expand(n):
    n.ch=[]; ms=opts(n.y,n.u)
    if n.B:
        v=[(w,D(n.u+[w],w[-1],TD)) for w in ms]; o=[w for w,a in v if a=='L']; n.dv=len(o); q=[w for w,a in v if a=='?']; NQ=int(os.environ.get('NQ','2')); o=o+([w for w in q if g[w] not in DS][:NQ] if o else [])
        if not o: o=[w for w,a in v if a=='?']; C.say('  no D-move at',n.y,'open',len(o),path(n))
        ms=o
    for w in ms:
        c=mk(w[-1],n.u+[w],not n.B,n.dep+1,w); c.par.append(n); n.ch.append(c)
        if n.B and good(c): break
def path(n): return ' '.join(w for w in n.u if w not in U0)[-160:]
def upd(n):
    st=[n]
    while st:
        n=st.pop(); o=(n.r,n.c)
        if n.ch is not None and n.r=='?':
            if n.B:
                if any(good(c) for c in n.ch): ev(n,4)
                else: a=[c.c for c in n.ch if not bad(c)]; n.c=min(a) if a else 1e9
            else:
                if all(good(c) for c in n.ch): ev(n,6)
                elif any(bad(c) for c in n.ch): ev(n,4); n.c=1e9
                else: n.c=sum(c.c for c in n.ch if c.r=='?')
        if (n.r,n.c)!=o: st+=n.par
def show(n,d,mx,out,wd=6):
    if d>mx or n.ch is None or n.r!='?': return
    b=sorted([c for c in n.ch if c.r=='?'],key=lambda c:c.c); out.append('  '*d+(n.w or 'root')+(' B' if n.B else ' A')+' %.0f | '%n.c+' '.join('%s:%.0f'%(c.w,c.c) for c in b[:9]))
    for c in (b[:1] if n.B else b[:wd]): show(c,d+1,mx,out,3)
STOP=[0]; signal.signal(signal.SIGUSR1,lambda *a: STOP.__setitem__(0,1)); hint(True); burn([]); res={}
for tl in TL:
    if dl()<3: break
    tg,who=tl.split(':'); u,y=TG[tg]; U0=set(u); per=time.time()+float(os.environ.get('PER','1e9')); C.say('D-board',tg,D(u,y,10)); T.clear(); root=mk(y,u,who=='B',0,''); it=0; nx=time.time()+SHOW; C.say('root',tg,root.r,root.c)
    while root.r=='?' and dl()>2 and not STOP[0] and time.time()<per and root.c<1e9:
        it+=1; n=root; pa=[n]
        while n.ch is not None and n.r=='?':
            q=[c for c in n.ch if c.r=='?']
            if not q: break
            n=min(q,key=lambda c:c.c); pa.append(n)
            if len(pa)>200: break
        if n.r=='?' and n.ch is None: 
            if n.nask<2 and TX>0: ev(n,TX)
            if n.r=='?': expand(n)
        elif n.r=='?': ev(n,5); 
        for m in reversed(pa): upd(m)
        # re-ask the lower part of the path briefly: new boxes may settle it
        for m in reversed(pa[max(1,len(pa)-4):-1]):
            if m.r=='?': c0=m.c; ev(m,0.25); m.r=='?' and setattr(m,'c',c0); upd(m)
        for m in pa[1:5]:
            if m.r!='?' : C.say('** solved dep',m.dep,m.r,'by',m.w,'OK' if good(m) else 'BAD','|',path(m),'boxes',L.nb)
        if time.time()>nx: nx=time.time()+SHOW; o=[]; show(root,0,7,o); C.say('it',it,'nodes',len(T),'solved',sum(m.r!='?' for m in T.values()),'root %.0f'%root.c,'boxes',L.nb,'\n'+'\n'.join(o[:14]))
    C.say('END',tg,root.r); res[tg]=root.r
    if root.r!='?': ask(root.u,root.y,2)
    save()
C.say(res)
