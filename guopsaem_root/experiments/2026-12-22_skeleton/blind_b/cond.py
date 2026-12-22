from g import *
Sall=sorted(set(End)|set(B)|{'면'})
def condclosure(used,baseL,frozen):
    """closure with the syllables baseL declared lost (conditional, frozen words intact). frozen words are not available as ordinary moves for the closure"""
    st={s:'L' for s in baseL}
    mv={s:[w for w in moves(s) if w not in used] for s in Sall}
    ch=True
    while ch:
        ch=False
        for s in Sall:
            if s in st: continue
            if any(st.get(w[-1])=='L' for w in mv[s]): st[s]='W';ch=True
            elif all(st.get(w[-1])=='W' for w in mv[s]): st[s]='L';ch=True
    return st,mv
def residual(st,mv,s):
    seen={s};q=[s];g={}
    while q:
        x=q.pop(); g[x]=[w for w in mv[x] if w[-1] not in st]
        for w in g[x]:
            if w[-1] not in seen: seen.add(w[-1]);q.append(w[-1])
    return g
if __name__=='__main__':
    for used,start in [({'면억','억지꾼','꾼둑','둑지꽝','꽝쇄'},'쇄'),({'면억','억지꾼','꾼둑','둑지꽝','꽝쇄','꽝꽝'},'쇄')]:
        st,mv=condclosure(used,['꾼','슨'],None)
        c=collections.Counter(st.values()); print(start,st.get(start),c,'L:',[s for s in st if st[s]=='L'])
        g=residual(st,mv,start); print('residual',len(g),sum(map(len,g.values())))
        for s in sorted(g,key=lambda s:len(g[s]))[:60]: print(s,len(g[s]),[w for w in g[s]][:12])
