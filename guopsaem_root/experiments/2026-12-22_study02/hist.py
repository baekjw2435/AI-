"""Section 4 on real words: random sublists holding the key words; every position reachable from 면 is visited, blunders included."""
import random, sys, time; from facts2 import *
def run(seed,secs):
    rng=random.Random(seed); t=time.time(); boards=pos=0; n={'면흉':0,'면벨벳':0,'짚받음':0,'짚넘김':0}; bad=dict(n); later=0
    key=['면흉','흉흉','면벨벳','벳짚','짚뽈','뽈뽈','짚홰','홰홰']; ends=play('흉')+play('뽈')+play('홰')+play('벳')+play('면')
    back=[w for w in F if w[-1] in '면흉벳밑잇릿짚']
    while time.time()-t<secs:
        W=set(key); mids=set()
        for w in rng.sample(ends,5): W.add(w); mids.add(w[-1])
        for m in mids:
            c=[w for w in play(m) if w[-1] in '면밑릿잇벳' or w[-1] in mids]
            if c: W.update(rng.sample(c,min(2,len(c))))
        if rng.random()<.5: W.update(['밑깔이짚','잇짚'])
        W=sorted(W)[:]; 
        if len(W)>19: continue
        N=len(W); boards+=1; sys.setrecursionlimit(10000)
        @lru_cache(None)
        def f(s,u): return any(not u>>i&1 and w[0] in {s,conv(s)} and not f(w[-1],u|1<<i) for i,w in enumerate(W))
        seen={('면',0)}; q=[('면',0)]
        for s,u in q:
            if s=='짚' and u: n['짚받음']+=1; bad['짚받음']+=f(s,u)
            for i,w in enumerate(W):
                if not u>>i&1 and w[0] in {s,conv(s)}:
                    k=(w[-1],u|1<<i); r=f(*k)
                    if w in('면흉','면벨벳'): n[w]+=1; bad[w]+=not r; later+=u>0
                    if w in('벳짚','밑깔이짚','잇짚'): n['짚넘김']+=1; bad['짚넘김']+=r
                    if k not in seen: seen.add(k); q.append(k)
        pos+=len(q)
    print('판',boards,'자리',pos,'확인',n,'첫 수가 아닌 면에서',later,'어긋남',bad)
run(int(sys.argv[1]),45)
