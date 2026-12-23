# second implementation in python, straight from the statement
import random,time,sys
from functools import lru_cache
from itertools import product
random.seed(5); T=time.time(); tot=bad=claims=ctl=ctlbad=later=0; rec=0;recbad=0
def run(B,cur,cond):
    S=sorted({c for a,b in B for c in a+b}); mk={}; claims=[]
    def clo():
        while 1:
            ch=0
            for y in S:
                if y in mk: continue
                tg=[b for a,b in B if y in a]
                if any(mk.get(t)=='L' for t in tg): mk[y]='W';ch=1
                elif all(mk.get(t)=='W' for t in tg): mk[y]='L';ch=1
            if not ch:return
    clo(); base=dict(mk)
    while 1:
        R=[y for y in S if y not in mk]
        live={y for y in R if sum(1 for a,b in B if a==y==b)==1}
        E={(y,b) for a,b in B if b in R for y in a if y in R and not(a==b and b in live)}
        E0=E|{(y,y) for y in live}
        def rch(x):
            q=[x];s={x}
            while q:
                u=q.pop()
                for p,r in E0:
                    if p==u and r not in s:s.add(r);q.append(r)
            return s
        rr={x:rch(x) for x in R}; new=[]
        for s in live:
            C={z for z in R if z in rr[s] and s in rr[z]}
            seen={(s,0)};q=[(s,0)]
            while q:
                u,p=q.pop()
                for a,b in E:
                    if a==u and b in C and (b,1-p) not in seen: seen.add((b,1-p));q.append((b,1-p))
            if (s,1) in seen and cond: continue
            new.append(s)
        if not new:break
        for s in new:mk[s]='W';claims.append(s)
        clo()
    return S,base,claims,mk
while time.time()-T<40:
    n=random.randint(2,5);al='abcde'[:n];m=random.randint(3,9);B=[]
    for _ in range(m):
        r=random.random()
        if r<.25: c=random.choice(al);B.append((c,c))
        else: B.append((''.join(sorted(random.sample(al,2 if random.random()<.3 else 1))),random.choice(al)))
    @lru_cache(None)
    def win(bd,y): return any(y in B[i][0] and not win(bd&~(1<<i),B[i][1]) for i in range(len(B)) if bd>>i&1)
    f=(1<<m)-1; tot+=1
    S,base,cl,mk=run(B,None,True); claims+=len(cl); bad+=sum(not win(f,s) for s in cl)
    x=[y for y in mk if y not in base and y not in cl]; rec+=len(x); recbad+=sum(win(f,y)!=(mk[y]=='W') for y in x)
    S,base,cl,mk=run(B,None,False); ctl+=len(cl); ctlbad+=sum(not win(f,s) for s in cl)
print('python boards',tot,'theorem marks',claims,'bad',bad,'reclosure',rec,'bad',recbad,'| control marks',ctl,'bad',ctlbad)
