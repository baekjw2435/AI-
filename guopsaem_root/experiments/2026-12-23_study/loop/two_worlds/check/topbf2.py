from base import *
import random,sys,time
sys.setrecursionlimit(20000); rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time()
fix='톱톱 톱니형 꾼둑 꾼둑꾼둑 둑슨 슨몽 몽둥이춤 못둑 몽꾼 춤꾼 쌈꾼 회장꾼 창꾼 짐꾼'.split()
bad=set(ix[c] for c in '꾼둑슨춤못꽝')
def path(a,b,first=None):
    # 무작위 짧은 길(a에서 b까지)
    prev={ix[a]:None}; q=[ix[a]]
    for s in q:
        ks=OUT[s][:]; rnd.shuffle(ks)
        for k in ks:
            z=dst[k]
            if z in prev or (z in bad and z!=ix[b]) or g[k][0] in('춤가락','틀톱'): continue
            if s==ix['몽'] and a!='몽': continue
            prev[z]=(s,k); q.append(z)
            if z==ix[b]:
                r=[]; 
                while prev[z]: s,k=prev[z]; r.append(k); z=s
                return r[::-1]
C=collections.Counter(); best=None; Y=ix['톱']
ALL=[(w,k) for k in range(NG) for w in g[k] if w not in fix and dst[k]!=ix['꽝'] and ix['꽝'] not in src[k] and w not in ('춤가락','틀톱')]
while time.time()-t0<T:
    ks=path('형','십')+[gi['십자못']]+path('몽',rnd.choice('쌈뱀'))+[gi[rnd.choice(['쌈발톱','뱀톱'])]]
    L=[(w,gi[w]) for w in fix]; seen=set(fix)
    for k in ks:
        w=rnd.choice(g[k]); 
        if w not in seen: seen.add(w); L.append((w,k))
    S=set(dst[k] for _,k in L)
    near=[(w,k) for w,k in ALL if dst[k] in S and src[k]&S and w not in seen]
    for w,k in rnd.sample(near,min(len(near),rnd.randint(0,6))): L.append((w,k)); seen.add(w)
    out={}; D=[dst[k] for w,k in L]
    for i,(w,k) in enumerate(L):
        for s in src[k]: out.setdefault(s,[]).append(i)
    memo={}
    def val(s,m):
        q=memo.get((s,m))
        if q is not None: return q
        if len(memo)>40000: raise OverflowError
        r=False
        for i in out.get(s,()):
            if m>>i&1 and not val(D[i],m&~(1<<i)): r=True; break
        memo[s,m]=r; return r
    try: v=val(Y,(1<<len(L))-1)
    except OverflowError: C['넘침']+=1; continue
    C['LW'[v]]+=1
    if not v and (best is None or len(L)<len(best)): best=[w for w,_ in L]
print(dict(C)); print('톱=L 반례',' '.join(best) if best else '없음')
