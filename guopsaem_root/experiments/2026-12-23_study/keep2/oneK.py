"""one 꾼둑 word used from the start: which sets of first words are L?"""
import sys,itertools; from stair import *; import dumpq
tot=float(sys.argv[1]); name=sys.argv[2]; L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 150000\n'); LOG=[]; t0=time.time(); done={}; D=['꽝꽝']
A=sys.argv[3].split(','); KM=int(sys.argv[4]); TL=[float(x) for x in sys.argv[5].split(',')]
def ask(X,D,t):
    U=[w for w in FW if w not in X]+D; k=frozenset(U)
    if done.get(k,'?')!='?': return done[k]
    L.sett(t); r=L.ask2(U,'면'); done[k]=r
    if r!='?': LOG.append((L.id(),'면',U,int(r=='W')))
    return r
W=[nm(x) for x in A]
for k in range(1,KM+1):
    S=[X for X in itertools.combinations(W,k)]; op=S; 
    for t in TL:
        nx=[]
        for X in op:
            if time.time()-t0>tot: nx.append(X); continue
            if ask(X,D+['꾼둑꾼둑'],t/2)=='?': pass
            if ask(X,D,t)=='?': nx.append(X)
        op=nx
        if not op: break
    c=collections.Counter(done.get(frozenset([w for w in FW if w not in X]+D),'?') for X in S)
    print('%4.0f'%(time.time()-t0),k,'words',dict(c),'W',[''.join(map(sh,X)) for X in S if done.get(frozenset([w for w in FW if w not in X]+D))=='W'][:20],'?',[''.join(map(sh,X)) for X in op][:40],flush=True)
    if time.time()-t0>tot: break
dumpq.save(L,LOG,name); print('saved',len(LOG))
