"""reservation certificate, stronger loop rule (F'): the loop of y may serve the LAST possible visit of B at y.
 plan(W,s,k): strategy with at most k missing replies in total, or None (proved impossible) / 'time'."""
import sys, time; from facts2 import conv; from ortools.sat.python import cp_model
def plan(W,s0,k=0,secs=10,workers=1,ban=()):
    S=sorted({w[-1] for w in W}|{s0}); by={}
    for w in W: by.setdefault(w[0],[]).append(w)
    out={s:[w for a in {s,conv(s)} for w in by.get(a,())] for s in S}; src={}
    for s in S:
        for w in out[s]: src.setdefault(w,[]).append(s)
    M=cp_model.CpModel(); r={}; into={s:[] for s in S}; Rl={s:[] for s in S}
    for w,L in src.items():
        for y in L: v=r[w,y]=M.NewBoolVar(''); into[w[-1]].append(v); Rl[y].append(v)
        if len(L)>1: M.AddAtMostOne([r[w,y] for y in L])
    m={}
    for p in S:
        for w in out[p]: m[p,w[-1]]=m.get((p,w[-1]),0)+1
    P={y:[] for y in S}; mx={p:1 for p in S}
    for (p,y),c in m.items(): P[y].append(p); mx[p]=max(mx[p],c)
    b={s:sum(into[s])+(s==s0) for s in S}; ge={}
    for p in S:
        top=len(into[p])+1
        for j in range(1,mx[p]+1): ge[p,j]=M.NewBoolVar(''); M.Add(b[p]<=j-1+top*ge[p,j])
        for j in range(1,mx[p]): M.AddImplication(ge[p,j+1],ge[p,j])
    for (w,y),v in r.items():
        for p in src[w]:
            if p!=y: M.AddImplication(v,ge[p,1].Not())
    F={}; U={}
    for y in S:
        if not P[y]: continue
        dem=sum(ge[p,j] for p in P[y] for j in range(1,m[p,y]+1)); Ry=sum(Rl[y]); f=None
        lp=[w for w in out[y] if w[-1]==y]
        if len(lp)==1 and y!=s0:
            f=F[y]=M.NewBoolVar(''); M.AddImplication(f,r[lp[0],y]); M.Add(b[y]==1).OnlyEnforceIf(f); M.Add(Ry>=dem-ge[y,1]).OnlyEnforceIf(f)
        u=0
        if k and y not in ban: u=U[y]=M.NewIntVar(0,k,'')
        for p in P[y]: M.Add(Ry+u>=dem+b[y]).OnlyEnforceIf([ge[p,1]]+([f.Not()] if f is not None else []))
    if k: M.Add(sum(U.values())<=k)
    M.Minimize(sum(r.values()))
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=secs; sv.parameters.num_workers=workers; sv.parameters.relative_gap_limit=.3
    st=sv.Solve(M)
    if st==cp_model.INFEASIBLE: return None
    if st not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return 'time'
    return [(w,y) for (w,y),v in r.items() if sv.Value(v)],[y for y in F if sv.Value(F[y])],{y:sv.Value(v) for y,v in U.items() if sv.Value(v)}
def replay(W,s0,R,flips,lim=20000):
    """walk every A play against the plan, raw rules. returns the positions where B has no reserved reply (goals); all others are answered."""
    loop={y:w for w,y in R if w[-1]==y}; res={}
    for w,y in sorted(R): res.setdefault(y,[]).append(w)
    for y in res: res[y].sort(key=lambda w:w[-1]==y)           # the loop goes last
    Ws=set(W); by={}
    for w in W: by.setdefault(w[0],[]).append(w)
    goals=set(); seen=set(); st=[(s0,frozenset())]
    while st:
        s,U=st.pop()
        if (s,U) in seen: continue
        seen.add((s,U)); assert len(seen)<lim
        for a in {s,conv(s)}:
            for w in by.get(a,()):
                if w in U: continue
                y=w[-1]; V=U|{w}; c=[x for x in res.get(y,()) if x not in V]
                if not c: goals.add((y,V)); continue
                x=c[0]; assert x in Ws and x[0] in (y,conv(y)); st.append((x[-1],V|{x}))
    return goals,len(seen)
