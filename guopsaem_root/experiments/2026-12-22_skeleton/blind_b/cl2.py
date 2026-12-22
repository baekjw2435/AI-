from g import *
Sall=sorted(set(End)|set(B)|{'면'})
C0={s:frozenset(moves(s)) for s in Sall}
def loopok(w):
    # loop word playable from exactly one move-class, and it returns to that class
    src=[s for s in Sall if w in C0[s]]
    return len({C0[s] for s in src})==1 and C0[w[-1]]==C0[src[0]]
LOOP={w for w in W if w[-1] in starts(w[0]) or w[0] in starts(w[-1]) if loopok(w)}
def closure2(used,baseL=(),baseW=()):
    st={s:'L' for s in baseL}; st.update({s:'W' for s in baseW}); why={s:'base' for s in st}; rank={s:0 for s in st}; r=0
    mv={s:[w for w in moves(s) if w not in used] for s in Sall}
    while True:
        r+=1; new={}
        for s in Sall:
            if s in st: continue
            k=[w for w in mv[s] if st.get(w[-1])=='L']
            if k: new[s]=('W',k[0]); continue
            if all(st.get(w[-1])=='W' for w in mv[s]): new[s]=('L',''); continue
            lp=[w for w in mv[s] if w in LOOP]
            if len(lp)==1 and all(st.get(w[-1])=='W' for w in mv[s] if w!=lp[0]): new[s]=('W','loop '+lp[0])
        if not new: break
        for s,(a,b) in new.items(): st[s]=a;why[s]=b;rank[s]=r
    return st,why,rank,mv
def residual(st,mv,s):
    seen={s};q=[s];g={}
    while q:
        x=q.pop(); g[x]=[w for w in mv[x] if w[-1] not in st]
        for w in g[x]:
            if w[-1] not in seen: seen.add(w[-1]);q.append(w[-1])
    return g
if __name__=='__main__':
    print('loops usable',len(LOOP))
    hubL=['슨'];hubW=['넬']
    for used,start,bl,bw in [(set(),'면',[],[]),(set(),'면',hubL,hubW),({'꾼둑','둑지꽝'},'면',['꾼','슨'],[]),({'꾼둑','둑지꽝','꽝쇄'},'쇄',['꾼','슨'],[]),({'꾼둑','둑지꽝','꽝쇄','꽝꽝'},'쇄',['꾼','슨'],[])]:
        st,why,rank,mv=closure2(used,bl,bw)
        g=residual(st,mv,start)
        print(used,start,st.get(start),collections.Counter(st.values()),'residual',len(g),sum(map(len,g.values())))
        print('   ',[(s,st[s],why[s]) for s in sorted(st,key=lambda s:rank[s])][:150])
