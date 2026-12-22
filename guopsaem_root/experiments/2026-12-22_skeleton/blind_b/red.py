from g import *
import sys
Sall=sorted(set(End)|set(B)|{'면'})
def reduce_state(used,verbose=0):
    """returns alive word set after repeated: (1) cancel antiparallel pairs / loop pairs between syllable classes, (2) permanent retrograde, deleting edges into W."""
    alive={w for w in W if w not in used}; log=[]; status={}
    while True:
        changed=False
        mvs={s:frozenset(w for w in moves(s) if w in alive) for s in Sall}
        cls=mvs  # class key = playable alive word set
        # retrograde
        st={}; ch=True
        while ch:
            ch=False
            for s in Sall:
                if s in st: continue
                if any(st.get(w[-1])=='L' for w in mvs[s]): st[s]='W'; ch=True
                elif all(st.get(w[-1])=='W' for w in mvs[s]): st[s]='L'; ch=True
        status=st
        d=[w for w in alive if st.get(w[-1])=='W']
        # keep edges into L vertices from W vertices (they are winning moves)
        if d: alive-=set(d); log.append(('delW',len(d))); changed=True
        mvs={s:frozenset(w for w in moves(s) if w in alive) for s in Sall}
        # antiparallel cancellation: a: first c, end t ; b: first t', end c'. require class(end a)=class(first b), class(end b)=class(first a)
        by=collections.defaultdict(list)
        for w in alive:
            if w[-1] in st and st[w[-1]]=='L': continue
            by[(mvs[w[0]],mvs[w[-1]])].append(w)
        n=0
        for (x,y),l in list(by.items()):
            if x==y:
                l=sorted(l)
                while len(l)>=2: 
                    a,b=l.pop(),l.pop(); alive-={a,b}; n+=1; log.append(('loop',a,b))
            else:
                l2=by.get((y,x),[])
                while l and l2:
                    a=l.pop();b=l2.pop(); alive-={a,b}; n+=1; log.append(('pair',a,b))
            if n: break   # recompute the classes after each change of a class pair
        if n: changed=True
        if not changed: break
    return alive,status,log
if __name__=='__main__':
    for u in [()]+[(w,) for w in moves('면')]:
        al,st,log=reduce_state(set(u))
        s=u[0][-1] if u else '면'
        # words reachable from s
        seen={s};q=[s];ws=set()
        while q:
            x=q.pop()
            for w in moves(x):
                if w in al:
                    ws.add(w)
                    if w[-1] not in seen: seen.add(w[-1]);q.append(w[-1])
        print(u,'alive',len(al),'pairs',sum(l[0]=='pair' for l in log),'loops',sum(l[0]=='loop' for l in log),'status',collections.Counter(st.values()),s,st.get(s),'reach',len(seen),len(ws))
