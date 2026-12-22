import sys, random; seed=int(sys.argv[1]); k=int(sys.argv[2]); sys.argv=['x']
from run9 import go; from subs import sub; from c2 import *; from dead2 import reduce
import time; rng=random.Random(seed); W=sub(k); t=time.time(); n=ip=gr=0; tm=0; left=[]
acc=lambda w,s:w[0] in (s,conv(s))
while time.time()-t<45:
    s='면'; h=[]
    for _ in range(rng.randint(2,30)):
        c=[w for w in W if acc(w,s) and w not in h]
        if not c: break
        w=rng.choice(c); h.append(w); s=w[-1]
    V=[w for w in W if w not in h]; v,V2,_=reduce(V,s)
    if v!='?': continue
    o=go(V2,s,[],2,0,2000000)
    if not o.startswith('L') : continue
    n+=1; g=go(V2,s,[],2,300,2000000); gr+='expanded=0' in g; p=plan(V2,s,0,5); ip+=bool(p) and p!='time'; tm+=p=='time'
    if not p: left.append((s,len(V2)))
print(k,'지는 자리',n,'예약표 존재(정확히 계산)',ip,'빠른 방법이 찾음',gr,'시간 초과',tm,left[:8])
