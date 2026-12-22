"""면플란넬/면후란넬 in EVERY history from 면: 넬슨 used -> wins; 넬슨 unused and (슨몽 used or 몽꾼 unused) -> loses; otherwise open.  Exhaustive on random boards of real words."""
import random, sys, time; from facts2 import *; from collections import Counter
def run(seed,secs):
    rng=random.Random(seed); t=time.time(); boards=0; C=Counter()
    key=['면플란넬','넬슨','슨몽','몽꾼','꾼둑','둑슨']; opt=['면후란넬','꾼둑꾼둑','둑지꽝','꽝꽝','꽝쇄','빙설턴넬','착빙','면착','몽탄면','빠넬','턴넬','몽틀몽틀','규슨','쟁규','면쟁','갬비슨']
    P=[w for w in F if w[-1]=='면']+[w for w in F if w[0] in '몽면쇄틀턴빠']
    while time.time()-t<secs:
        W=set(key)|set(rng.sample(opt,rng.randint(5,9)))|set(rng.sample(P,rng.randint(1,4))); W=sorted(W)
        for m in {w[-1] for w in W}:
            c=[w for w in play(m) if w[-1] in '면넬몽꾼']
            if c and rng.random()<.6: W.append(rng.choice(c))
        W=sorted(set(W)); N=len(W)
        if N>20: continue
        boards+=1; ix={w:i for i,w in enumerate(W)}; used=lambda u,w: w not in ix or u>>ix[w]&1
        @lru_cache(None)
        def f(s,u): return any(not u>>i&1 and w[0] in {s,conv(s)} and not f(w[-1],u|1<<i) for i,w in enumerate(W))
        seen={('면',0)}; q=[('면',0)]
        for s,u in q:
            for i,w in enumerate(W):
                if not u>>i&1 and w[0] in {s,conv(s)}:
                    k=(w[-1],u|1<<i)
                    if w[-1]=='넬' and w[0]=='면':
                        c='넬슨 쓰임' if used(u,'넬슨') else '넬슨 남음, 슨몽 쓰임' if used(u,'슨몽') else '넬슨·슨몽·몽꾼 남음' if not used(u,'몽꾼') else '넬슨·슨몽 남음, 몽꾼 쓰임'
                        C[c,'이김' if not f(*k) else '짐']+=1
                        if not used(u,'슨몽') and used(u,'둑슨'): C['슨몽 남았는데 둑슨 쓰임','']+=1
                    if k not in seen: seen.add(k); q.append(k)
    print(boards,dict(C))
run(int(sys.argv[1]),30)
