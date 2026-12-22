from base import *
def outw(S,x):
    c=conv(x)
    return frozenset(w for w in S if w[0]==x or (c and w[0]==c))
def cancel(S,verbose=False):
    """delete loop pairs and 2-cycle pairs. pair (w,v): w=s..y, v=t..x with
       s in{x,conv x}, t in{y,conv y}, out(x)=out(s), out(y)=out(t)."""
    S=set(S); syl=set(w[-1] for w in S)|set(w[0] for w in S)
    b=collections.defaultdict(set)
    for w in S: b[w[0]].add(w)
    def ow(x):
        c=conv(x); return frozenset(b.get(x,()))|(frozenset(b.get(c,())) if c else frozenset())
    cls={x:ow(x) for x in syl}   # node class = option set in the unreduced dictionary
    arcs=collections.defaultdict(list)
    for w in sorted(S): arcs[(cls[w[0]],cls[w[-1]])].append(w)
    pairs=[]
    done=set()
    for (a,c),l in list(arcs.items()):
        if (a,c) in done or not c: continue
        done|={(a,c),(c,a)}
        if a==c:
            for i in range(0,len(l)-1,2): pairs.append((l[i],l[i+1]))
        else:
            m=arcs.get((c,a),[])
            for p in zip(l,m): pairs.append(p)
    for p in pairs: S-=set(p)
    return S,pairs
def static(S,syl):
    b=collections.defaultdict(list)
    for w in S: b[w[0]].append(w)
    def o(x):
        c=conv(x); return b.get(x,[])+(b.get(c,[]) if c else [])
    st={};rank=0
    while True:
        ch={}
        for x in syl:
            if x in st: continue
            q=o(x)
            if any(st.get(w[-1],'?')[0]=='L' for w in q): ch[x]='W%d'%rank
            elif all(st.get(w[-1],'?')[0]=='W' for w in q): ch[x]='L%d'%rank
        if not ch: return st
        st.update(ch); rank+=1
if __name__=='__main__':
    syl=set(w[-1] for w in W)|{'면'}
    S,p=cancel(W); print('after cancel',len(S),'pairs',len(p))
    it=0
    while True:
        st=static(S,syl)
        print('static',collections.Counter(v[0] for v in st.values()),{k:v for k,v in st.items()})
        T={w for w in S if st.get(w[-1],'?')[0]!='W' and st.get(w[0],'?')[0] not in 'W'}
        # keep words only between undecided
        und=[x for x in syl if x not in st]
        T={w for w in S if w[-1] not in st and any(w[0] in (x,conv(x)) for x in und)}
        T2,p=cancel(T); print('undecided',len(und),'core words',len(T),'->',len(T2))
        if T2==S: break
        S=T2; syl=set(und)
