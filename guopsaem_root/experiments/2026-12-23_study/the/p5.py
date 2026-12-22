"""착이 든 다섯·여섯 단어 판. p5.py 총초"""
from sup import *
from phase import GK,G
T=time.time(); tot=float(sys.argv[1]); C=['착즙','즙청',next(w for w in F if w[0]=='청' and w[-1]=='면')]; five='긍 억 쟁 험 혜'.split(); LOG=[]; res={}
P=lambda z: list(dict.fromkeys((G+' '+GK[z]).split()))
def ask(X,D,t,tag):
    k=(X,tuple(D))
    if res.get(k,'?')!='?': return res[k]
    if time.time()-T>tot: return '?'
    L.sett(t); r=L.ask2(U(','.join(X),D),'면'); res[k]=r
    if r!='?': LOG.append((L.id(),'면',U(','.join(X),D),int(r=='W')))
    if L.sec>2 or tag.startswith('**') or r=='W': print(f'{time.time()-T:5.0f}s {tag:8} {",".join(X):14} {r} {L.sec:.1f}s 규칙 {L.nb}',flush=True)
    return r
cb=itertools.combinations; Q=[]
for z in five:
    o=[x for x in five if x!=z]
    for k in (1,2): Q+=[(X,P(z)+e,'문:'+z) for X in cb(o,k) for e in ([],C)]+[(X+('착',),P(z),'문:'+z) for X in cb(o,k)]
for k in (1,2,3): Q+=[(X,C,'착씀') for X in cb(five,k)]+[(X,[],'처음') for X in cb(five,k)]+[(X+('착',),[],'처음') for X in cb(five,k)]
for z in five: Q+=[(X,P(z)+e,'문:'+z) for X in cb([x for x in five if x!=z],3) for e in ([],C)]
Q+=[(X+('착',),P(z),'문착:'+z) for z in five for X in cb([x for x in five if x!=z],3)]
Q+=[(X,C,'착씀') for X in cb(five,4)]+[(X,[],'처음') for X in cb(five,4)]
Q+=[(X+('착',),[],'** 처음') for X in cb(five,4)]
for t in (2,6,18,50):
    n=[]
    for X,D,g in Q:
        if ask(X,D,t,g)!='L': n.append((X,D,g))
    print(f'{time.time()-T:.0f}s 단계 t={t} 남음 {len(n)}',flush=True); Q=n
    if not n or time.time()-T>tot: break
ask(tuple(five),[],20,'** 처음'); ask(tuple(five)+('착',),[],20,'** 처음')
print('여기까지',collections.Counter((len(X),r) for (X,D),r in res.items() if D==()))
import cert; p=f'cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('증명서',len(LOG),*cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),f'{time.time()-T:.0f}s',flush=True); os.remove(p)
