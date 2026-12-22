"""P1의 3개짜리 가운데 안 풀린 것 + 4개짜리. RAM/시간 제한"""
from sup import *
from phase import GK,G
import phase
T=time.time(); tot=float(sys.argv[1]); t1=float(sys.argv[2])
P=lambda z: list(dict.fromkeys((G+' '+GK[z]).split()))
LOG=[]
def ask(X,D,t,tag):
    if time.time()-T>tot: return '?'
    L.sett(t); r=L.ask2(U(X,D),'면'); 
    if r!='?': LOG.append((L.id(),'면',U(X,D),int(r=='W')))
    print(f'{time.time()-T:5.0f}s {tag:6} {X:12} {r} {L.sec:.1f}s 규칙 {L.nb}',flush=True); return r
five='긍 억 쟁 험 혜'.split()
if __name__=='__main__':
    for z in five:
        for k in (1,2):
            for X in itertools.combinations([x for x in five if x!=z],k): L.sett(3); r=L.ask2(U(','.join(X),P(z)),'면'); LOG.append((L.id(),'면',U(','.join(X),P(z)),0)) if r=='L' else print(X,z,r)
    todo=[(','.join(X),z) for z in five for X in itertools.combinations([x for x in five if x!=z],3)]
    for t in (3,12,t1):
        n=[]
        for X,z in todo:
            if ask(X,P(z),t,'문:'+z)!='L': n.append((X,z))
        todo=n
    for t in (3,t1):
        for X in itertools.combinations(five,4): ask(','.join(X),[],t,'처음')
    for z in five: ask(','.join(x for x in five if x!=z),P(z),t1,'문:'+z)
    ask(','.join(five),[],t1,'처음')
    import cert; p=f'cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('증명서',len(LOG),*cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),f'{time.time()-T:.0f}s',flush=True); os.remove(p)
