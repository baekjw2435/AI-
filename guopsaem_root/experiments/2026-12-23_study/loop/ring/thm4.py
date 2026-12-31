"""thm4.py 판수 씨앗 [풀이기] : 짝 깨기, 짝 있나 없나 나누기, 들어온 횟수 셈, 살아 있는 짝으로만 합치기까지 넣은 되돌이 묶기 정리를 작은 무작위 판에서 정의 그대로 확인"""
import sys,random,itertools,subprocess,collections; from functools import lru_cache
T=int(sys.argv[1]); rnd=random.Random(int(sys.argv[2])); exe=sys.argv[3] if len(sys.argv)>3 else None; pw=[0,0]; extra=0; brk=0
def rm(t,x): i=t.index(x); return t[:i]+t[i+1:]
def one():
    global extra,brk
    n=rnd.randint(4,8); k=rnd.randint(1,min(3,n-2)); S=set(range(k)); h=0; pairs=[]
    pal=[frozenset([x]) for x in range(n)]+[frozenset(rnd.sample(range(n),2)) for _ in range(rnd.randint(0,3))]
    for _ in range(rnd.randint(1,4)):
        x=rnd.randrange(k,n); sg=rnd.choice([p for p in pal if p&S]); sh=[p for p in pal if x in p and not p&S]
        if sh: pairs.append(((sg,x),(rnd.choice(sh),rnd.randrange(k))))
    ky=lambda w:(sorted(w[0]),w[1]); A=tuple(sorted(((rnd.choice(pal),rnd.randrange(n)) for _ in range(rnd.randint(3,9))),key=ky)); V=tuple(sorted(pairs,key=lambda p:(ky(p[0]),ky(p[1]))))
    add=lambda t,w:tuple(sorted(t+(w,),key=ky))
    cap0=collections.Counter(A)+collections.Counter(w for p in V for w in p); y0=[None]
    def feas(p,y,A):
        a=collections.Counter(A)
        for r in p:
            if sum((z==y0[0])-(z==y)+sum(cap0[w]-a[w] for w in cap0 if w[1]==z) for z in r[0])<=0: return False
        return True
    @lru_cache(None)
    def G(y,side,A,V):
        if side:
            if y in S:
                Rr={y}; ch=True
                while ch:
                    ch=False
                    for g,v in V:
                        if g[0]&Rr&S and v[1] not in Rr: Rr.add(v[1]); ch=True
            for w in set(A):
                if (w[0]&Rr if y in S else y in w[0]) and not G(w[1],0,rm(A,w),V): return False
            if y not in S:
                for p in set(V):
                    g,v=p
                    if y in v[0] and not G(v[1],0,add(A,g),rm(V,p)): return False
                    if y in g[0] and not G(g[1],0,add(A,v),rm(V,p)): return False
            return True
        if any(y in w[0] and G(w[1],1,rm(A,w),V) for w in set(A)): return True
        for p in set(V):
            if (y in p[0][0] or y in p[1][0]) and (not feas(p,y,A) or G(y,0,A,rm(V,p))) and G(y,0,add(add(A,p[0]),p[1]),rm(V,p)): return True
        return False
    @lru_cache(None)
    def R(y,A_): return any(y in w[0] and not R(w[1],rm(A_,w)) for w in set(A_))
    def real(y,side):
        for m in [(1<<len(V))-1]:
            r=R(y,tuple(sorted(A+tuple(w for i,p in enumerate(V) if m>>i&1 for w in p),key=ky)))
            if r==bool(side): return m
        return None
    for y,side in [(rnd.randrange(k),1),(rnd.randrange(n),0),(rnd.randrange(k,n),1)]:
        y0[0]=y; G.cache_clear(); v=G(y,side,A,V); pw[side]+=v
        if v: assert real(y,side) is None,('반례',n,S,A,V,y,side)
        if exe:
            cap=collections.Counter(A)+collections.Counter(w for p in V for w in p); a=collections.Counter(A); L=list(cap); ix={w:i for i,w in enumerate(L)}; vc=collections.Counter(V)
            inp=f"{n} {len(L)} {len(vc)}\n"+'\n'.join(f"{len(w[0])} {' '.join(map(str,sorted(w[0])))} {w[1]} {cap[w]} {a[w]}" for w in L)+'\n'+'\n'.join(f"{ix[g]} {ix[q]} {c}" for (g,q),c in vc.items())+f"\n{len(S)} {' '.join(map(str,sorted(S)))}\n{y} {side} 5 -\n"
            q=subprocess.run([exe,'1.25','0','12','15',rnd.choice('01'),rnd.choice('125')],input=inp,capture_output=True,text=True); o=q.stdout
            if o[:1]=='P' and not v: assert real(y,side) is None,('풀이기 P승이 거짓',o[:80],inp); extra+=1; continue
            assert o[:1]==('P' if v else 'O'),('풀이기 틀림',q.returncode,q.stderr[-300:],o[:80],v,inp)
for t in range(T): one()
print('판',T,'우리가 이긴 것: 우리 차례',pw[0],'상대 차례',pw[1],'고리 규칙으로 더 이긴 것',extra,'→ 반례 없음',flush=True)
