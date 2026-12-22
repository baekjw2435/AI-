"""PAIR LEMMA: u playable only on a and ending in b, v playable only on b and ending in a (among receivable syllables) -> deleting both keeps every value."""
import random, time, sys; from functools import lru_cache; from facts2 import conv
rng=random.Random(int(sys.argv[1])); t=time.time(); n=bad=dn=dbad=0
def win(L,s):
    L=tuple(L)
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(L))
    return f(s,0)
while time.time()-t<40:
    sy=rng.sample('가나다마바락낙름늠려여륜윤',rng.randint(4,9)); W=set()
    for _ in range(rng.randint(5,14)): W.add(rng.choice(sy)+rng.choice('갸거겨')+rng.choice(sy))
    a,b=rng.choice(sy),rng.choice(sy); u,v=a+'교'+b,b+'구'+a; W=sorted(W); s0=rng.choice(sy); RS={w[-1] for w in W}|{s0,a,b}
    src=lambda w:{s for s in RS if w[0] in (s,conv(s))}
    x=win(W+[u,v],s0)==win(W,s0)
    if src(u)=={a} and src(v)=={b}: n+=1; bad+=not x
    else: dn+=1; dbad+=not x
print('정확한 짝',n,'승패가 달라짐',bad,'| 두음이 끼어 정확하지 않은 짝',dn,'달라짐',dbad)
