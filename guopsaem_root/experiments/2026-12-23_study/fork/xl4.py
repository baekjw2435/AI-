"""A's surviving lines for {첩,y}@P1(z): follow the B reply that leaves the fewest open A moves. xl2.py t depth maxperpair 'X@z' ..."""
from rob import *; import dumpq
t,dep,per=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); L=mk(tt=14,certs=os.environ.get('CERTS','w2').split(',')); T=time.time(); LOG={}
def ask(U,y,s):
    L.sett(s); r=L.ask2(U,y)
    if r!='?': LOG[(y,frozenset(U))]=(L.id(),y,list(U),int(r=='W'))
    return r
def aopts(y,U):
    Us=set(U); seen={}
    for w in F:
        if w[0] in (y,conv(y)) and w not in Us: seen.setdefault((w[0],w[-1]),w)
    return list(seen.values())
def openA(U,y,s,cap=99):
    r=ask(U,y,s)
    if r!='?': return [] if r=='L' else None
    o=[]
    for w in aopts(y,U):
        a=ask(U+[w],w[-1],s)
        if a=='L': return None
        if a=='?': o.append(w)
        if len(o)>=cap: break
    return o
def go(U,path,ops,te):
    leaves=[]
    for w in ops:
        V=U+[w]; z=w[-1]; c=[]; done=False
        for v in aopts(z,V):
            if time.time()>te: break
            o=openA(V+[v],v[-1],t,6)
            if o==[]: done=True; ask(V,z,1); break
            if o is not None: c.append((len(o),v,o))
        if done: continue
        c.sort(key=lambda x:x[0])
        if c and c[0][0]<=2 and len(path)<dep*2 and time.time()<te: leaves+=go(V+[c[0][1]],path+[w,c[0][1]],c[0][2],te)
        else: leaves.append((path+[w],[f'{v}({n}{"+" if n>=6 else ""}:{",".join(o[:4])})' for n,v,o in c[:4]],time.time()>te))
    return leaves
first=[x for x in sys.argv[4:]]
for a in first:
    X,z=a.split('@'); U=REMX(X.split(','))+(P1(z) if z else [])+os.environ.get('XTRA','').split(); t1=time.time(); te=t1+per; o=openA(U,'면',t*4); print(f'## {a} open A first moves: {o}',flush=True)
    if o:
        lv=go(U,[],o,te)
        if not lv: print('   all closed; root now',ask(U,'면',5))
        for p,b,to in lv: print('   ',' '.join(p),'| B:',' '.join(b) or '-','(time)' if to else '')
    print('   %.0fs boxes %d'%(time.time()-t1,L.nb),flush=True)
n=f'xl2_{os.getpid()}'; q=list(LOG.values()); dumpq.save(L,q,n); print('cert',n,len(q),cert.check(F,[ws for _,ws in L.b.g],L.b.S,n+'.cert',None,None,None,conv,q),'%.0f'%(time.time()-T))
