"""Two reductions that keep the value of the start syllable.
 (L) one-door loop: s!=start has exactly one loop word, playable only at s, and exactly one other word u ends in s -> delete u.
 (T) trap: T = everything reachable from s, start not in T.  Words playable inside T are all unused until T is entered, and T is never left.
     So the result of an entry word w is fixed.  receiver wins -> delete w.  receiver loses -> w wins whenever legal, so every syllable that can play w
     is won by its receiver, and all words into those syllables are deleted (if the start can play w: start wins)."""
from functools import lru_cache; from facts2 import F,conv
LIM=22
def win(L,s):
    L=tuple(L)
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(L))
    return f(s,0)
def reduce(W,start,lim=LIM):
    W=list(W); steps=[]
    while True:
        out={}; R={start}; q=[start]; 
        first={}
        for w in W: first.setdefault(w[0],[]).append(w)
        for s in q:
            out[s]=[w for a in {s,conv(s)} for w in first.get(a,())]
            for w in out[s]:
                if w[-1] not in R: R.add(w[-1]); q.append(w[-1])
        src={}
        for s in q:
            for w in out[s]: src.setdefault(w,[]).append(s)
        W=[w for w in W if w in src]; into={s:[] for s in R}
        for w in W: into[w[-1]].append(w)
        if not out[start]: return 'L',W,steps
        kill={}
        for s in q:
            if s==start: continue
            loops=[w for w in into[s] if s in src[w]]; doors=[w for w in into[s] if s not in src[w]]
            if len(loops)==1 and src[loops[0]]==[s] and len(doors)==1: kill.setdefault(doors[0],f'고리 {loops[0]}, 문 하나')
            T={s}; tq=[s]; words=set(); ok=True
            for y in tq:
                words.update(out[y])
                if len(words)>lim: ok=False; break
                for w in out[y]:
                    if w[-1] not in T: T.add(w[-1]); tq.append(w[-1])
            if not ok or start in T: continue
            for w in into[s]:
                o=[a for a in src[w] if a not in T]
                if not o: continue
                if win(sorted(words-{w}),s):
                    if len(o)==len(src[w]): kill.setdefault(w,f'들어가면 못 나오는 구석 {"".join(sorted(T))}, 받은 사람 승')
                else:
                    if start in o: return 'W',W,steps+[{w:'이기는 첫 수'}]
                    for a in o:
                        for x in into[a]:
                            if x!=w: kill.setdefault(x,f'{a}에서 {w}로 이김')
        if not kill: return '?',W,steps
        steps.append(kill); W=[w for w in W if w not in kill]
if __name__=='__main__':
    v,W,st=reduce(F,'면'); print(v,'남은 단어',len(W),'직접 지운 단어',sum(map(len,st)),'남은 음절',len({w[-1] for w in W}|{'면'}))
    for i,k in enumerate(st):
        g={}
        for w,r in k.items(): g.setdefault(r,[]).append(w)
        print(i+1,'회째'); [print('  ',r,':',' '.join(ws)) for r,ws in g.items()]
    open('reduced2.txt','w').write('\n'.join(W)+'\n'); print('면의 첫 단어',[w for w in W if w[0]=='면'])
