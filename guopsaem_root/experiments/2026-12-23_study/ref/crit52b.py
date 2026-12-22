# reruns section 5.2 (28 pairs, one extra used word), keeps certificates and checks them
from crit2 import *
import cert,json
LOG=[]; A=[nm(c) for c in '긍,억,첩,쟁,험,착,혜,객'.split(',')]; L=start(float(sys.argv[1]),'1 5 1 1'); t=time.time(); res={}; _a=L.ask2
def ask(u,s):
    r=_a(u,s)
    if r!='?': LOG.append((L.id(),s,list(u),int(r=='W')))
    return r
L.ask2=ask
for a in A: L.ask2([w for w in FW if w!=a],'면')
for X in itertools.combinations(A,2):
    r=crit(L,X); res[','.join(X)]=r and r[1]; print(','.join(X),r and r[0],' '.join(w+(':?' if v=='?' else ':W') for w,v in r[1].items()) if r else '못 풂','%.0fs'%(time.time()-t),flush=True)
Q=open('q52.txt','w'); PF=set(FW); seenq=set()
for _,sy,u,r in LOG:
    X=[w for w in FW if w not in u]; e=[w for w in u if w not in PF]
    if len(X)==2: Q.write(f"면 {','.join(X)} {' '.join(e)}\t{'LW'[r]}\n")
Q.close()
p='c52.txt'; L.dumpall(p,[q[0] for q in LOG]); t=time.time(); print('cert ok: queries',len(LOG),'boxes',cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG),'%.0fs'%(time.time()-t))
