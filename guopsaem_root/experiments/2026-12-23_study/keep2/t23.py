"""re-solve the 23 triples with ONE word pre-used, with core (no rule E), certificate for the unmodified vchk"""
import sys,itertools; from stair import *; import dumpq
pre=sys.argv[1].split(','); secs=float(sys.argv[2]); tot=float(sys.argv[3]); L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 60000\n'); LOG=[]; t0=time.time(); done={}
def ask(X,D=(),t=1,y='면'):
    U=[w for w in FW if w not in X]+list(D); k=(y,frozenset(U))
    if done.get(k,'?')!='?': return done[k]
    L.sett(t); r=L.ask2(U,y); done[k]=r
    if r!='?': LOG.append((L.id(),y,U,int(r=='W')))
    return r
A=[nm(c) for c in '긍 억 첩 쟁 험 혜 객'.split()]; GK={'억':['억지꾼'],'쟁':['쟁기꾼'],'험':['험담꾼'],'객':['객꾼'],'긍':['긍휼','휼방지쟁','쟁기꾼'],'혜':['혜휼','휼방지쟁','쟁기꾼']}; G='꾼둑 둑슨 슨몽 몽탄면'.split()
T=[t for t in itertools.combinations(A,3) if ('면회객' in t or '면역첩' in t)]
ONLY=[tuple(nm(c) for c in a.split(".")) for a in sys.argv[5].split(",")] if len(sys.argv)>5 else None
if ONLY: T=[t for t in T if set(t) in [set(o) for o in ONLY]]
for p in pre:
    for k in (1,2):
        for X in itertools.combinations(A,k): ask(X,[p],.5)
    for rnd,t in enumerate((.5,2,8,25)):
        op=[]
        for X in T:
            if time.time()-t0>tot: break
            r=ask(X,[p],t)
            if r=='?':
                for x in X:
                    s=sh(x)
                    if s in GK and p not in GK[s]+G: ask([z for z in X if z!=x],[p]+GK[s]+G,t/2)
                r=ask(X,[p],t)
            if r!='L': op.append(''.join(map(sh,X))+r)
        print(p,'round',rnd,'%.0fs'%(time.time()-t0),'open/W',op,flush=True)
        if not op: break
dumpq.save(L,LOG,sys.argv[4]); print('saved',len(LOG))
