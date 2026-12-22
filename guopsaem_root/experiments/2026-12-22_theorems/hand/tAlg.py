# reductions (1)-(3) + T1 + one-door, applied repeatedly (program t1, flag 3) vs raw search
from e3 import *; from rawpy import raw; import random
from collections import Counter
random.seed(11); SY='락낙름늠려여면꾼둑형급탁'; I=[]
for _ in range(12000):
    S=random.sample(SY,random.randint(3,8)); W=set(); m=random.randint(8,17)
    while len(W)<m:
        a=random.choice(S); b=a if random.random()<.3 else random.choice(S); W.add(a+random.choice('가나다라마바사아자차')+b)
    I.append((random.choice(sorted({w[0] for w in W})),sorted(W)))
R=raw(I)
J=[inp(W,h) for h,W in I]
for fl in (0,1,2,3):
    o=run(J,fl,10**6,40)[:len(I)]
    print('flag',fl,'agree',sum(x[0]==r for x,r in zip(o,R)),'of',len(I),'| decided with no search:',sum('static=0' in x or 'static=1' in x for x in o),'nodes',sum(int(x.split()[1]) for x in o),flush=True)
