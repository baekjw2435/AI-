import sys,random; sys.path.insert(0,'lp'); from loop4 import closure
from functools import lru_cache
import time
seed=int(sys.argv[1]); T=float(sys.argv[2]); rnd=random.Random(seed); t0=time.time(); n=bad=red=dec=0; r3=0
while time.time()-t0<T:
    k=rnd.randint(2,6); m=rnd.randint(4,14); S=list(range(k)); cv={s:(rnd.choice(S) if rnd.random()<.2 else s) for s in S}; W=list(range(m)); st={}; end={}
    for w in W:
        a=rnd.choice(S); st[w]=a; end[w]=a if rnd.random()<.3 else rnd.choice(S)
    src={w:{s for s in S if s==st[w] or cv[s]==st[w]} for w in W}; out={s:[w for w in W if s in src[w]] for s in S}
    def solver(alive):
        al=frozenset(alive)
        @lru_cache(None)
        def f(s,U):
            for w in out[s]:
                if w in al and not U>>w&1 and not f(end[w],U|1<<w): return True
            return False
        return f
    root=rnd.choice(S); U0=[w for w in W if rnd.random()<.1]; full=solver([w for w in W if w not in U0]); a=full(root,0)
    c=closure(root,W,src,end,U0); n+=1; r3+=any('문 ' in str(v) and '한 번 문 {' not in str(v) or '돌아오는' in str(v) for v in c['why'].values())
    if c['ans']: dec+=1; b=c['ans']=='W'
    else: b=solver(c['words'])(root,0); red+=len(c['words'])<m-len(U0)
    if a!=b: bad+=1; print('어긋남',seed,n,k,m,st,end,cv,U0,root,a,b,c['why']); break
    # 이름표 자체도 확인: 원래 판에서 실제로 닿는 모든 상태에서 이름표 글자의 값이 맞나 (다른 이름표 글자를 지나지 않은 길)
    seen=set(); q=[(root,0)]; lb=c['lab']; dl=c['dele']
    while q:
        s,U=q.pop()
        if (s,U) in seen: continue
        seen.add((s,U))
        if s in lb and s!=root:
            if full(s,U)!=(lb[s]=='W'): bad+=1; print('이름표 어긋남',seed,n,st,end,cv,U0,root,s,bin(U),lb[s],c['why']); break
            continue
        for w in out[s]:
            if w in U0 or U>>w&1: continue
            q.append((end[w],U|1<<w))
    if bad: break
print('씨',seed,'게임',n,'한 번 문 규칙이 걸린 것',r3,'판이 준 것',red,'바로 결정',dec,'어긋남',bad)
