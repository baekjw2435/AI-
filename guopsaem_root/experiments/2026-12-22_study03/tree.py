"""goal explorer: B-node (syllable, used) -> skeleton-good replies -> smallest plan whose goals are all predicted wins for B."""
import sys, time, json; from goals import *; from multiprocessing import Pool
def anode(a):
    H,r,K,secs=a; U=frozenset(H)|{r}; W=[w for w in D if w not in U]; v,W,_=reduce(W,r[-1])
    if v=='L': return r,0,[],[]
    if v=='W': return r,99,[],[]
    ban=set(); k=0
    while k<=K:
        p=plan(W,r[-1],k,secs,1,tuple(ban))
        if p=='time' or p is None: k+=1; continue
        g=sorted(replay(W,r[-1],p[0],p[1])[0],key=lambda t:len(t[1])); bad=set()
        for y,V in g[:12]:
            if y in bad: continue
            q=pred(y,U|V)[0]
            if q in('패','확정L'): bad.add(y)
        if bad: ban|=bad; continue
        return r,k,p,g
    return r,40,[],sorted(ban)
def bnode(pool,s,H,K,secs,all_=False):
    pr,go=pred(s,H)
    if pr=='확정W': return pr,[]
    if pr in('패','확정L'): return pr,[]
    R=[w for w in D if w[0] in (s,conv(s)) and w not in H] if all_ else go
    return pr,sorted(pool.imap_unordered(anode,[(tuple(H),r,K,secs) for r in R]),key=lambda t:t[1])
if __name__=='__main__':
    H=sys.argv[1].split(','); t=time.time()
    with Pool(3) as p:
        pr,L=bnode(p,H[-1][-1],H,int(sys.argv[2]),float(sys.argv[3]))
        print(H,pr,'%.0fs'%(time.time()-t))
        for r,k,q,g in L: print('  ',r,k,(''.join(q[2]) if q else ''),(len(g) if q else g),[y+':'+' '.join(sorted(V)) for y,V in g[:3]] if q else '')
