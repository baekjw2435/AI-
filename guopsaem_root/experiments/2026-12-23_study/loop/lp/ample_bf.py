"""넉넉함 정리 검사. 판 = 단어 (받는 글자 집합, 끝 글자). 글자 집합 S가 조건을 만족하면 S의 모든 글자에서 둘 차례인 쪽이 진다.
조건: x∈S에서 나가는 단어마다 (가) x→x이면 x만 받는 고리가 짝수 개, (나) x→y, y∉S이면 d(y)>=e(y)
 d(y) = y에서 S로 가는 단어 가운데 받는 글자가 y뿐인 것(또는 y와 S밖 아닌 것), e(y)= S에서 y로 가는 단어 수"""
import random,sys,time,functools
def ok(ws,S,mode=0):
    for (src,t) in ws:
        X=src&S
        if not X: continue
        if t in S:
            if src==frozenset([t]) and (mode==2 or sum(1 for w in ws if w==(src,t))%2==0): continue
            return False
        d=sum(1 for (s,z) in ws if t in s and z in S and (mode==3 or s==frozenset([t])))
        e=sum(1 for (s,z) in ws if z==t and s&S)
        if d<(1 if mode==1 else e): return False
    return True
def exact(ws,n):
    @functools.lru_cache(None)
    def f(y,u): return any(not u>>i&1 and y in s and not f(t,u|1<<i) for i,(s,t) in enumerate(ws))
    return f
def main(seed,T):
    R=random.Random(seed); t0=time.time(); st={m:[0,0] for m in range(4)}; nb=0
    while time.time()-t0<T:
        n=R.randint(2,6); m=R.randint(2,11); ws=[]
        for _ in range(m):
            a=R.randrange(n); s={a}
            if R.random()<.2: s.add(R.randrange(n))
            ws.append((frozenset(s),R.randrange(n) if R.random()<.8 else a))
        nb+=1; f=exact(ws,n)
        for k in range(1,1<<n):
            S=frozenset(i for i in range(n) if k>>i&1)
            if not any(s&S for s,_ in ws): continue
            for md in st:
                if ok(ws,S,md): st[md][0]+=1; st[md][1]+=any(f(x,0) for x in S)
    print('판',nb,'| 정리',st[0],'| 대조1 답 하나만 요구',st[1],'| 대조2 고리 홀짝 무시',st[2],'| 대조3 같이 쓰는 단어도 셈',st[3])
main(int(sys.argv[1]),float(sys.argv[2]))
