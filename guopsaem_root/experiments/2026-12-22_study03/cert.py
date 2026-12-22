"""RESERVATION CERTIFICATE.  A is to move at s0 on word set W; B wants to always have a reply (the game is finite, so then A gets stuck).
R = B's reserved words, each assigned to one syllable sigma(r).  b(p) = number of reserved words ending in p (+1 at s0): A is at p at most b(p) times.
demand(y) = sum_p min(b(p), #words playable at p ending in y): B is at y at most that often.
Conditions: a reserved word is playable at no other syllable p with b(p)>0;  for every y with demand(y)>0 either
 (N) |R_y| >= demand(y)+b(y), or (F) R_y={loop at y}, b(y)=1 (from the loop only), demand(y) without the loop <=1."""
import sys, time; from facts2 import conv; from ortools.sat.python import cp_model
def cert(W,s0,secs=20,workers=2,flip=True):
    S=sorted({w[-1] for w in W}|{s0}); acc={s:{s,conv(s)} for s in S}; out={s:[w for w in W if w[0] in acc[s]] for s in S}
    src={w:[s for s in S if w[0] in acc[s]] for w in W}
    M=cp_model.CpModel(); r={(w,y):M.NewBoolVar('') for w in W for y in src[w]}
    for w in W:
        if len(src[w])>1: M.Add(sum(r[w,y] for y in src[w])<=1)
    into={s:[] for s in S}
    for (w,y),v in r.items(): into[w[-1]].append(v)
    b={s:sum(into[s])+(s==s0) for s in S}; m={}
    for p in S:
        for w in out[p]: m[p,w[-1]]=m.get((p,w[-1]),0)+1
    mx={p:max([m[p,y] for y in S if (p,y) in m],default=0) for p in S}; ge={}
    for p in S:
        K=max(1,mx[p]); top=len(into[p])+1
        for k in range(1,K+1): ge[p,k]=M.NewBoolVar(''); M.Add(b[p]<=k-1+top*ge[p,k])
        for k in range(1,K): M.AddImplication(ge[p,k+1],ge[p,k])
    for (w,y),v in r.items():
        for p in src[w]:
            if p!=y: M.AddImplication(v,ge[p,1].Not())
    F={}
    for y in S:
        P=[p for p in S if (p,y) in m]
        if not P: continue
        dem=sum(ge[p,k] for p in P for k in range(1,m[p,y]+1)); Ry=sum(r[w,y] for w in out[y])
        lp=[w for w in out[y] if w[-1]==y]; f=None
        if flip and len(lp)==1 and y!=s0:
            f=F[y]=M.NewBoolVar(''); M.Add(r[lp[0],y]==1).OnlyEnforceIf(f); M.Add(Ry==1).OnlyEnforceIf(f); M.Add(b[y]==1).OnlyEnforceIf(f); M.Add(dem-ge[y,1]<=1).OnlyEnforceIf(f)
        for p in P:
            c=M.Add(Ry>=dem+b[y]); c.OnlyEnforceIf([ge[p,1]]+([f.Not()] if f is not None else []))
    M.Minimize(sum(r.values()))
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=secs; sv.parameters.num_workers=workers; st=sv.Solve(M); nm=sv.StatusName(st)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE): return nm,[(w,y) for (w,y),v in r.items() if sv.Value(v)],[y for y in F if sv.Value(F[y])]
    return nm,None,None
def check(W,s0,R,flips):
    """independent check of the conditions"""
    S={w[-1] for w in W}|{s0}; pl=lambda w,s:w[0] in (s,conv(s)); from collections import Counter
    b=Counter(w[-1] for w,_ in R); b[s0]+=1; assert len({w for w,_ in R})==len(R)
    for w,y in R:
        assert pl(w,y)
        if any(b[p] and p!=y and pl(w,p) for p in S): return False
    for y in S:
        d=[(p,sum(1 for w in W if w[-1]==y and pl(w,p))) for p in S if b[p]]; D=sum(min(b[p],k) for p,k in d); Ry=[w for w,z in R if z==y]
        if not D: continue
        if y in flips:
            l=Ry[0]; D2=sum(min(b[p],sum(1 for w in W if w[-1]==y and pl(w,p) and w!=l)) for p in S if b[p])
            if not(len(Ry)==1 and l[-1]==y and b[y]==1 and y!=s0 and D2<=1): return False
        elif len(Ry)<D+b[y]: return False
    return True
if __name__=='__main__':
    W=open(sys.argv[1]).read().split(); s0=sys.argv[2]; h=sys.argv[3].split(',') if len(sys.argv)>3 else []; W=[w for w in W if w not in h]; s=h[-1][-1] if h else s0; t=time.time()
    nm,R,f=cert(W,s,40); print(s0,h,nm,R and len(R),f,'%.1fs'%(time.time()-t)); 
    if R: print(check(W,s,R,f),R)
