# random positions inside certified boxes of the REAL dictionary, solved by my solver
import random,sys,subprocess
sys.dont_write_bytecode=True
from bx import *
rng=random.Random(int(sys.argv[2])); b=B(F,'면'); g=[ws for _,ws in b.g]; S=b.S; cap=[len(x) for x in g]
box=[]
for l in open(sys.argv[1]):
    a,_=l.split('|'); a=a.split(); box.append((int(a[0]),int(a[1]),int(a[2]),{int(x):(int(lo),int(hi)) for x,lo,hi in (t.split(',') for t in a[4:])}))
Q=[];E=[]
for _ in range(int(sys.argv[3])):
    bid,y,r,c=rng.choice(box); p=rng.choice([0,0.002,0.01,0.05,0.2,0.5]); u=[]
    for i,ws in enumerate(g):
        lo,hi=c.get(i,(0,-1)); hi=cap[i] if hi<0 else min(hi,cap[i]); k=rng.randint(lo,hi) if rng.random()<p or i in c and rng.random()<.5 else hi
        u+=rng.sample(ws,cap[i]-k)
    Q.append(f"{S[y]} * "+' '.join(u)); E.append('LW'[r])
o=subprocess.run(['timeout','90','./ref','dict.txt',sys.argv[4],'24'],input='\n'.join(Q)+'\n',capture_output=True,text=True).stdout.split('\n')
import collections; c=collections.Counter((a[:1],e) for a,e in zip(o,E) if a); print(sys.argv[1],'(mine, box):',dict(c))
for a,e,q in zip(o,E,Q):
    if a[:1] in 'WL' and a and a[0]!=e: print('MISMATCH',a,e,q[:300])
