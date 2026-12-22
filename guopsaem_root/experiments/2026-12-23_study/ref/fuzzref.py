# my solver vs raw-rule exhaustive search on small random games (loops, doors, conv pairs)
import random,subprocess,sys,time
from functools import lru_cache
from facts2 import conv
rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); n=q=bad=W1=0
SY=['가','나','름','늠','려','여','녀','락','낙','라','나','리','이','니','면','마','바']
while time.time()-t0<T:
    sy=rng.sample(sorted(set(SY)),rng.randint(2,6)); M='abcd'
    ws=set()
    for _ in range(rng.randint(4,14)): ws.add(rng.choice(sy)+rng.choice(M)+rng.choice(sy))
    for x in sy:
        for _ in range(rng.choice([0,0,1,1,2,3])): ws.add(x+rng.choice(M)+x)
    W=sorted(ws)[:]; rng.shuffle(W); W=W[:15]
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    ends=sorted({w[-1] for w in W}); Q=[];exp=[]
    for _ in range(10):
        s=rng.choice(ends); u=rng.sample(range(len(W)),rng.randint(0,min(4,len(W)))); Q.append(f"{s} * "+' '.join(W[i] for i in u)); exp.append('LW'[f(s,sum(1<<i for i in u))])
    open('fz.txt','w').write('\n'.join(W)+'\n')
    o=subprocess.run(['./ref','fz.txt','5','12'],input='\n'.join(Q)+'\n',capture_output=True,text=True).stdout.split('\n')
    n+=1
    for a,b,c in zip(o,exp,Q):
        q+=1; W1+=b=='W'
        if a[:1]!=b: bad+=1; print('MISMATCH',W,c,a,b)
print('games',n,'queries',q,'W',W1,'mismatches',bad)
