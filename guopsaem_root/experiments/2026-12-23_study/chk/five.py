from sup import *
from phase import GK,G
from dumpq import save
T=time.time(); tot=float(sys.argv[1]); P=lambda z: list(dict.fromkeys((G+' '+GK[z]).split())); CC=['착즙','즙청',next(w for w in F if w[0]=='청' and w[-1]=='면')]; LOG=[]; five='긍 억 쟁 험 혜'.split(); cb=itertools.combinations; done={}
def ask(X,D,t,tag):
    k=(X,tuple(D))
    if k in done: return 'L'
    if time.time()-T>tot: return '?'
    L.sett(t); r=L.ask2(U(','.join(X),D),'면')
    if r!='?': LOG.append((L.id(),'면',U(','.join(X),D),int(r=='W'))); done[k]=r
    if L.sec>4 or tag[:2]=='**': print(f'{time.time()-T:5.0f}s {tag:8} {"".join(X):8} {r} {L.sec:.1f}s 규칙 {L.nb}',flush=True)
    return r
O=[tuple(x for x in five if x!=y) for y in ('험','억','쟁','긍','혜')]
for k in (1,2):
    for z in five:
        for X in cb([x for x in five if x!=z],k):
            for e in ([],CC): ask(X,P(z)+e,3,'P1'+z)
            ask(X+('착',),P(z),3,'P1'+z)
    for X in cb(five,k):
        ask(X,CC,3,'C'); ask(X+('착',),[],3,'0')
for X in cb(five,3): ask(X,[],5,'0'); ask(X,CC,5,'C'); ask(X+('착',),[],5,'0')
rnd=0
for t in (3,10,25,60):
    for Y in O:
        if (Y+('착',),()) in done: continue
        for z in Y:
            X=tuple(x for x in Y if x!=z); ask(X,P(z),t,'P1'+z); ask(X,P(z)+CC,t,'P1C'+z); ask(X+('착',),P(z),t,'P1착'+z)
        ask(Y,[],t,'0'); ask(Y,CC,t,'C'); ask(Y+('착',),[],t,'**0')
        if time.time()-T>tot: break
    print('round',t,len(LOG),'%.0fs'%(time.time()-T),flush=True); save(L,LOG,'c5w')
