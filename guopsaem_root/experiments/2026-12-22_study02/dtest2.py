import random, sys, time; from functools import lru_cache; from facts2 import conv; from dead2 import reduce
rng=random.Random(int(sys.argv[1])); t=time.time(); n=cut=words=bad=dec=decbad=deep=0
while time.time()-t<45:
    sy=rng.sample('가나다마바락낙름늠려여릿잇',rng.randint(5,10)); W=set()
    for _ in range(rng.randint(8,17)): W.add(rng.choice(sy)+rng.choice('갸거겨')+rng.choice(sy))
    for x in rng.sample(sy,rng.randint(1,4)): W.add(x+x)
    W=sorted(W)[:]; 
    if len(W)>18: continue
    s0=rng.choice(sy)
    def win(L,s):
        L=tuple(L)
        @lru_cache(None)
        def f(s,u): return any(not u>>i&1 and w[0] in (s,conv(s)) and not f(w[-1],u|1<<i) for i,w in enumerate(L))
        return f(s,0)
    v,R,why=reduce(W,s0); tr=win(W,s0); n+=1
    if v=='?': 
        if why: cut+=1; words+=len(W)-len(R)
        bad+=win(R,s0)!=tr
    else: dec+=1; deep+=bool(why); decbad+=(v=='W')!=tr
print('판',n,'| 줄어든 판',cut,'지운 단어',words,'승패가 달라진 판',bad,'| 줄이다가 바로 판정',dec,'(지운 뒤 판정',deep,') 틀림',decbad)
