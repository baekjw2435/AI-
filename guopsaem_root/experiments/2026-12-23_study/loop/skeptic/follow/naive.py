import random,subprocess
# naive recursion on explicit word lists, checks theorem statement end to end with independent code
from functools import lru_cache
def win(b,y):
    b=tuple(sorted(b));return _w(b,y)
@lru_cache(None)
def _w(b,y):
    return any(y in b[i][0] and not _w(b[:i]+b[i+1:],b[i][1]) for i in range(len(b)))
def const(G,E,n,extra=()):
    W=set(extra);L=set()
    while True:
        a=(len(W),len(L))
        for s,t in G:
            if t in L:W|=set(s)
        for y in range(n):
            if y not in W and y not in L and all(t in W for s,t in E if y in s):L.add(y)
        if (len(W),len(L))==a:return W,L
def seats(R,z,K):
    st={(z,0)};todo=[(z,0)]
    while todo:
        y,r=todo.pop()
        for s,t in R:
            if y in s and t not in K and (t,1-r) not in st:st.add((t,1-r));todo.append((t,1-r))
    return {y for y,r in st if r==1},{y for y,r in st if r==0}
random.seed(5);import time;t0=time.time();ap=bad=ctl=ctlbad=0;lo=lobad=0;two=0
while time.time()-t0<55:
    n=random.randint(2,5);m=random.randint(3,8);ws=[]
    for _ in range(m):
        a=random.randrange(n);s={a}
        if random.random()<.35:s.add(random.randrange(n))
        ws.append((tuple(sorted(s)),a if random.random()<.2 else random.randrange(n)))
    k=[random.choice('RRR12') for _ in ws];R=[w for w,c in zip(ws,k) if c=='R'];D1=[w for w,c in zip(ws,k) if c=='1'];D2=[w for w,c in zip(ws,k) if c=='2']
    W,L=const(R,ws,n)
    for z in range(n):
        if z in W|L:continue
        A,B=seats(R,z,W|L);p=win(R+D1,z)
        if not p:continue
        q=win(R+D2,z);ctl+=1;ctlbad+=not q
        if any(set(s)&B and t not in W for s,t in D1) or any(set(s)&A and t not in W for s,t in D2):continue
        ap+=1;bad+=not q;two+=any(len(s)>1 for s,t in ws)
    # loops, one at a time
    W,L=const(ws,ws,n);ch=True;used=0
    while ch:
        ch=False
        for s in random.sample(range(n),n):
            h=((s,),s)
            if s in W|L or h not in ws:continue
            R=list(ws);R.remove(h);A,B=seats(R,s,W|L)
            if s in A:continue
            W,L2=const(ws,ws,n,W|{s});L=L2;used+=1;ch=True;break
    if used:
        for y in W|L:lo+=1;lobad+=win(ws,y)!=(y in W)
    if len(ws) and _w.cache_info().currsize>2000000:_w.cache_clear()
print("naive python: 25-1 applied",ap,"wrong",bad,"(with a two-source word",two,") | no condition",ctl,"wrong",ctlbad,"| 25-2 all marks on boards with a loop mark",lo,"wrong",lobad)
