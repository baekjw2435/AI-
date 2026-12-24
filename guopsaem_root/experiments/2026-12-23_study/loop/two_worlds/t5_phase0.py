# (A) whole pipeline: phase-0 proof DAG whose 꽝 children are joined T1/T2 proofs.  (B) recycling a D1 proof in world 2.  (C) recycling 'K words blocked' proofs in world 1.
import random,sys,time
from collections import Counter
from t3_boxes import *
class Phase0(Builder):
    """full dictionary, both 꽝꽝 and 꽝쇄 unused. Boxes of D1 / D2 proofs are lifted with world1/world2 and appended."""
    def __init__(b,game,rng):
        super().__init__(game,range(len(game)),rng); b.K=kgroups(game); b.D1=[g for g in range(2,len(game)) if g not in b.K]
        b.wl={}; b.stat=Counter()
    def add(b,T):
        o=len(b.bx); b.bx+= [(y,v,c,{g:d+o for g,d in ch.items()}) for y,v,c,ch in T]; return o
    def lift(b,world,n):
        z=b.g[KZ][1]
        if world==1:
            B=Builder(b.g,b.D1,b.rng); r=B.build(z,n); return b.add(world1(b.g,B.bx))+r
        R={g for g in b.K if n[g]>0}; SK={s for g in R for s in b.g[g][0]}
        B=Builder(b.g,[g for g in b.D1 if b.g[g][1] not in SK],b.rng); r=B.build(z,n); return b.add(world2(b.g,B.bx,R))+r
    def build(b,y,n):
        if y!=0: return super().build(y,n)
        assert n[KK]==1 and n[KZ]==1
        for i in b.by.get((0,b.s.val(0,n)),()):
            if b.inside(i,n): return i
        both={KK:ONE,KZ:ONE}; r1=b.lift(1,n)
        if b.bx[r1][1]=='L': b.bx.append((0,'W',{**b.bx[r1][2],**both},{KZ:r1})); b.stat['꽝 by world1']+=1
        else:
            r2=b.lift(2,n); v=b.bx[r2][1]; b.bx.append((0,'L' if v=='W' else 'W',{**b.bx[r2][2],KK:NIL,KZ:ONE},{KZ:r2})); q=len(b.bx)-1
            if v=='W': b.bx.append((0,'W',{**b.bx[r2][2],**both},{KK:q})); b.stat['꽝 by world2']+=1
            else: b.bx.append((0,'L',{**merge(b.bx[r1][2],b.bx[r2][2],b.g),**both},{KK:q,KZ:r1})); b.stat['꽝=L']+=1
        i=len(b.bx)-1; b.by.setdefault((0,b.bx[i][1]=='W'),[]).append(i); return i
def recycle12(game,bx,root,R):
    """D1 proof -> world 2 proof. Valid iff no W box reachable (after the cut) moves into S_K."""
    KG=kgroups(game); SK={s for g in R for s in game[g][0]}; seen=[root]; mp={root:0}
    for i in seen:
        y,v,C,ch=bx[i]
        for g,c in ch.items():
            if game[g][1] in SK:
                if v=='W': return None
                continue
            if c not in mp: mp[c]=len(seen); seen.append(c)
    sub=[(bx[i][0],bx[i][1],bx[i][2],{g:mp[c] for g,c in bx[i][3].items() if game[g][1] not in SK}) for i in seen]
    return world2(game,sub,R)
seed,tmax=int(sys.argv[1]),float(sys.argv[2]); rng=random.Random(seed); t0=time.time(); C=Counter()
while time.time()-t0<tmax:
    m,z,game=gen(rng); KG=kgroups(game); D1=[g for g in range(2,len(game)) if g not in KG]; FV=Solver(game,range(len(game)))
    C['dicts']+=1; full=[N for _,_,N in game]
    n=[rng.randint(0,N) if rng.random()<.25 else N for N in full]; n[0]=n[1]=1; n=tuple(n); y=rng.randint(1,m)
    P=Phase0(game,rng); r=P.build(y,n); e=check(game,P.bx); C['A boxes']+=len(P.bx); C['A local errors']+=len(e)
    assert (P.bx[r][1]=='W')==FV.val(y,n) and P.inside(r,n)
    x,t=truth(game,P.bx,FV,100); C['A states']+=t; C['A false']+=x; C.update(P.stat)
    # (B)
    k0=rng.choice(KG); n2=list(n); n2[k0]=min(n2[k0],full[k0]-1); n2=tuple(n2); R={g for g in KG if n2[g]>0}
    B=Builder(game,D1,rng); r=B.build(z,n2); T=recycle12(game,B.bx,r,R); C['B tried']+=1
    if T is not None:
        C['B recycled']+=1; C['B local errors']+=len(check(game,T)); x,t=truth(game,T,FV,100); C['B states']+=t; C['B false']+=x
        if B.bx[r][1]=='W': C['B recycled with 쇄=W (then 꽝=W)']+=1; C['B 꽝 not W (must be 0)']+= not FV.val(0,n2)
    # (C) proof in the full dictionary with all K words used up; conditions K=0 appear at L boxes; drop them, add world-1 conditions
    n3=list(n); 
    for g in KG+[KK,KZ]: n3[g]=0
    B=Builder(game,range(len(game)),rng); r=B.build(z,tuple(n3)); C['C boxes with K=0 condition']+=sum(any(g in KG for g in b[2]) for b in B.bx)
    assert all(b[0]!=0 for b in B.bx)
    Tc=world1(game,[(y,v,{g:q for g,q in c.items() if g not in KG and g not in (KK,KZ)},ch) for y,v,c,ch in B.bx])
    C['C local errors']+=len(check(game,Tc)); x,t=truth(game,Tc,FV,100); C['C states']+=t; C['C false']+=x
for a,b in C.items(): print(a,b)
