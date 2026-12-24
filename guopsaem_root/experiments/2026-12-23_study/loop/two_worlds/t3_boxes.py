import random,sys,time,itertools
from collections import Counter
from boxchk import check
sys.setrecursionlimit(10000)
KK,KZ=0,1   # group ids of 꽝꽝 and 꽝쇄 ; syllable 0 = 꽝
def gen(rng):
    m=rng.randint(3,6); z=1; conv={}
    for s in range(1,m+1):
        if rng.random()<.35:
            t=rng.randint(1,m)
            if t!=s: conv[s]=t
    S=lambda a: frozenset([a]+[s for s in range(1,m+1) if conv.get(s)==a])
    cnt=Counter(); own=[a for a in range(1,m+1) if z not in S(a)]
    if not own: return gen(rng)
    for _ in range(rng.randint(1,4)): cnt[(S(rng.choice(own)),0)]+=1
    n=rng.randint(6,13)
    for _ in range(n): cnt[(S(rng.randint(1,m)),rng.randint(1,m))]+=1
    game=[(frozenset([0]),0,1),(frozenset([0]),z,1)]+[(a,b,c) for (a,b),c in cnt.items()]
    return m,z,game
class Solver:
    """plain exhaustive value on count vectors, restricted to the groups in 'alive'"""
    def __init__(s,game,alive): s.g=game; s.al=alive; s.mm={}
    def val(s,y,n):
        k=(y,n)
        if k in s.mm: return s.mm[k]
        r=False
        for g in s.al:
            if n[g] and y in s.g[g][0] and not s.val(s.g[g][1],n[:g]+(n[g]-1,)+n[g+1:]): r=True; break
        s.mm[k]=r; return r
class Builder:
    """proof DAG with generalised boxes in the dictionary 'alive'; conditions only mention alive groups"""
    def __init__(b,game,alive,rng,reuse=.9): b.g=game;b.al=set(alive);b.s=Solver(game,sorted(alive));b.rng=rng;b.bx=[];b.memo={};b.by={};b.reuse=reuse
    def inside(b,i,n): return all(lo<=n[g]<=hi for g,(lo,hi) in b.bx[i][2].items())
    def build(b,y,n):
        k=(y,tuple(n[g] if g in b.al else 0 for g in range(len(n))))
        if k in b.memo: return b.memo[k]
        v=b.s.val(y,k[1])
        for i in b.by.get((y,v),()):
            if b.inside(i,n) and b.rng.random()<b.reuse: b.memo[k]=i; return i
        dec=lambda g: n[:g]+(n[g]-1,)+n[g+1:]
        mv=[g for g in sorted(b.al) if y in b.g[g][0]]
        lo={};hi={};ch={}
        if v:
            w=[g for g in mv if n[g] and not b.s.val(b.g[g][1],tuple(x if i in b.al else 0 for i,x in enumerate(dec(g))))]
            use=[b.rng.choice(w)]
        else: use=[g for g in mv if n[g]]
        for g in use:
            c=ch[g]=b.build(b.g[g][1],dec(g))
            for h,(a,z) in b.bx[c][2].items():
                N=b.g[h][2]
                if h==g: a=a+1 if a>0 else 0; z=min(z+1,N)
                lo[h]=max(lo.get(h,0),a); hi[h]=min(hi.get(h,N),z)
            if v: lo[g]=max(lo.get(g,0),1)
        if not v:
            for g in mv:
                if n[g]==0: hi[g]=0
        C={h:(lo.get(h,0),hi.get(h,b.g[h][2])) for h in set(lo)|set(hi)}
        C={h:r for h,r in C.items() if r!=(0,b.g[h][2])}
        b.bx.append((y,'W' if v else 'L',C,ch)); i=len(b.bx)-1
        b.memo[k]=i; b.by.setdefault((y,v),[]).append(i); return i
def kgroups(game): return [g for g in range(2,len(game)) if game[g][1]==0]
ONE,NIL=(1,1),(0,0)
def world1(game,bx):
    """T1: every box gets 꽝꽝=1, 꽝쇄=0; nothing about K words; L boxes get one child per K group playable from y"""
    KG=kgroups(game); out=[]; E=len(bx); F=E+1
    for y,v,C,ch in bx:
        C=dict(C); ch=dict(ch); C[KK]=ONE; C[KZ]=NIL
        if v=='L':
            for g in KG:
                if y in game[g][0]: ch[g]=E
        out.append((y,v,C,ch))
    out.append((0,'W',{KK:ONE,KZ:NIL},{KK:F})); out.append((0,'L',{KK:NIL,KZ:NIL},{}))
    return out
def world2(game,bx,R,drop=None):
    """T2: bx is a proof in D2(R). Every box gets 꽝꽝=0, 꽝쇄=0. K conditions are added only where needed and pushed to the parents."""
    KG=kgroups(game); wit={}
    for s in range(1,99):
        for g in KG:
            if g in R and s in game[g][0]: wit.setdefault(s,g)
    n=len(bx); F=n+len(wit); Gid={s:n+i for i,s in enumerate(sorted(wit))}
    need=[{} for _ in bx]; out=[]
    for i,(y,v,C,ch) in enumerate(bx):
        assert y not in wit
        ch=dict(ch)
        if v=='L':
            for g,(S,l,N) in enumerate(game):
                if g in (KK,KZ) or y not in S: continue
                if l==0: need[i][g]=NIL                    # K group playable from y must be used up (y is not in S_K, so g not in R)
                elif l in wit: ch[g]=Gid[l]; need[i][wit[l]]=(1,game[wit[l]][2])
        out.append((y,v,dict(C),ch))
    chg=True
    while chg:                                             # K conditions never shift inside world 2 (no box plays a K word except G_z)
        chg=False
        for i,(y,v,C,ch) in enumerate(bx):
            for c in ch.values():
                for g,r in need[c].items():
                    if g not in need[i]: need[i][g]=r; chg=True
                    else: assert need[i][g]==r
    for i in range(n): out[i][2].update(need[i]); out[i][2].update({KK:NIL,KZ:NIL})
    for s in sorted(wit): out.append((s,'W',{KK:NIL,KZ:NIL,wit[s]:(1,game[wit[s]][2])},{wit[s]:F}))
    out.append((0,'L',{KK:NIL,KZ:NIL},{}))
    return out
def merge(C1,C2,game):
    C=dict(C1)
    for g,(a,b) in C2.items():
        x,y=C.get(g,(0,game[g][2])); C[g]=(max(a,x),min(b,y))
    return C
def boxstates(game,box):
    return itertools.product(*[range(max(0,box[2].get(g,(0,0))[0]),min(game[g][2],box[2].get(g,(0,game[g][2]))[1])+1) for g in range(len(game))])
def truth(game,boxes,FV,cap,ids=None):
    bad=tot=0
    for b in (boxes if ids is None else [boxes[i] for i in ids]):
        k=0
        for n in boxstates(game,b):
            tot+=1;k+=1
            if FV.val(b[0],n)!=(b[1]=='W'): bad+=1
            if k>=cap: break
    return bad,tot
if __name__=='__main__':
    seed,tmax=int(sys.argv[1]),float(sys.argv[2]); rng=random.Random(seed); t0=time.time(); C=Counter()
    while time.time()-t0<tmax:
        m,z,game=gen(rng); C['dicts']+=1; KG=kgroups(game); D1=[g for g in range(2,len(game)) if g not in KG]
        FV=Solver(game,range(len(game)))
        full=tuple(N for _,_,N in game)
        # start state: 꽝 received, both 꽝꽝 and 꽝쇄 unused, a random set of other words used, at least one K word used
        n=[rng.randint(0,N) if rng.random()<.4 else N for N in full]; n[0]=n[1]=1
        k0=rng.choice(KG); n[k0]=min(n[k0],full[k0]-1); n=tuple(n)
        R={g for g in KG if n[g]>0}; SK={s for g in R for s in game[g][0]}
        D2=[g for g in D1 if game[g][1] not in SK]
        b1=Builder(game,D1,rng); r1=b1.build(z,n); b2=Builder(game,D2,rng); r2=b2.build(z,n)
        D1game=[(S if g in D1 else frozenset(),l,N) for g,(S,l,N) in enumerate(game)]
        D2game=[(S if g in D2 else frozenset(),l,N) for g,(S,l,N) in enumerate(game)]
        assert not check(D1game,b1.bx) and not check(D2game,b2.bx); C['boxes D1']+=len(b1.bx); C['boxes D2']+=len(b2.bx)
        T1=world1(game,b1.bx); T2=world2(game,b2.bx,R)
        e=check(game,T1); C['T1 boxes']+=len(T1); C['T1 local errors']+=len(e)
        e=check(game,T2); C['T2 boxes']+=len(T2); C['T2 local errors']+=len(e)
        x,t=truth(game,T1,FV,300); C['T1 states checked']+=t; C['T1 false states']+=x
        x,t=truth(game,T2,FV,300); C['T2 states checked']+=t; C['T2 false states']+=x
        # join at 꽝
        o=len(T1); J=list(T1)+[(y,v,c,{g:d+o for g,d in ch.items()}) for y,v,c,ch in T2]
        q1,q2=T1[r1],T2[r2]; v1,v2=q1[1],q2[1]; both={KK:ONE,KZ:ONE}; ids=[]
        if v1=='L': ids.append(len(J)); J.append((0,'W',{**q1[2],**both},{KZ:r1})); C['꽝=W via world 1']+=1
        if v2=='W':
            J.append((0,'L',{**q2[2],KK:NIL,KZ:ONE},{KZ:r2+o})); ids+=[len(J)-1,len(J)]
            J.append((0,'W',{**q2[2],**both},{KK:len(J)-1})); C['꽝=W via world 2']+=1
        if v1=='W' and v2=='L':
            J.append((0,'W',{**q2[2],KK:NIL,KZ:ONE},{KZ:r2+o})); ids+=[len(J)-1,len(J)]
            J.append((0,'L',{**merge(q1[2],q2[2],game),**both},{KK:len(J)-1,KZ:r1})); C['꽝=L']+=1
        assert all(lo<=n[g]<=hi for g,(lo,hi) in J[-1][2].items())          # the start state lies in the final box
        assert (J[-1][1]=='W')==FV.val(0,n)
        C['join local errors']+=len(check(game,J,ids)); x,t=truth(game,J,FV,2000,ids); C['join false states']+=x; C['join states checked']+=t
        # negative controls: drop one added condition at a time (semantic truth of the boxes)
        def dropc(T,f):
            return [(y,v,{g:r for g,r in c.items() if not f(g,r,y,v)},ch) for y,v,c,ch in T]
        for nm,T,f in [('T1 without 꽝꽝=1',T1,lambda g,r,y,v:g==KK),('T1 without 꽝쇄=0',T1,lambda g,r,y,v:g==KZ),
                       ('T2 without 꽝꽝=0',T2,lambda g,r,y,v:g==KK),('T2 without 꽝쇄=0',T2,lambda g,r,y,v:g==KZ),
                       ('T2 without K>=1',T2,lambda g,r,y,v:g in KG and r[0]>=1),('T2 without K=0',T2,lambda g,r,y,v:g in KG and r[1]==0)]:
            if C['dicts']%5==0:
                nb=len(b1.bx) if T is T1 else len(b2.bx)
                U=dropc(T,f); x,t=truth(game,U[:nb],FV,300); C['CONTROL '+nm+': false states']+=x; C['CONTROL '+nm+': local errors']+=len(check(game,U))
    for a,b in C.items(): print(a,b)
