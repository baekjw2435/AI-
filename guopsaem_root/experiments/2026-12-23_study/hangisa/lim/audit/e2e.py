# end to end: real binary (own build of the untouched lim.cpp) against a word-level brute force and an independent certificate check
import random,subprocess,sys,time,collections; from functools import lru_cache
rnd=random.Random(int(sys.argv[1])); t0=time.time(); LIM=float(sys.argv[2]); cnt=collections.Counter(); sys.setrecursionlimit(10000)
while time.time()-t0<LIM:
    n=rnd.randint(2,6); words=[]
    for i in range(rnd.randint(4,11)):
        h,l=rnd.randrange(n),rnd.randrange(n)
        if rnd.random()<.15: l=h
        if words and rnd.random()<.2: h,l=words[-1][:2]
        elif words and rnd.random()<.2: l,h=words[-1][:2]
        words.append((h,l,i))
    H=[[s] if rnd.random()<.92 else [] for s in range(n)]
    for _ in range(rnd.randint(0,2)):
        s,h=rnd.randrange(n),rnd.randrange(n)
        if h not in H[s]: H[s].append(h)
    kinds=sorted({w[:2] for w in words}); c={k:sum(w[:2]==k for w in words) for k in kinds}; gi={k:j for j,k in enumerate(kinds)}; L=[[w for w in words if w[0] in H[s]] for s in range(n)]
    def solver(A):
        @lru_cache(None)
        def win(s,u,t):
            m=[w for w in L[s] if w not in u and (t==0 or gi[w[:2]] in A)]; return any(win(w[1],u|{w},0) for w in m) if t else all(win(w[1],u|{w},1) for w in m)
        return win
    s=rnd.randrange(n); t=rnd.randrange(2); mode=rnd.choice((0,1,2,3,4,5)); f=[int(rnd.random()<.6) for _ in kinds] if mode in(0,4,5) else [int(rnd.random()<.15) for _ in kinds]
    inp=f"{n} {n} {len(kinds)}\n"+''.join(f"{len(h)} {' '.join(map(str,h))}\n" for h in H)+''.join(f"{k[0]} {k[1]} {c[k]} {f[j]}\n" for j,k in enumerate(kinds))+f"{s} {t} {mode} 20 {rnd.choice((3,5,12))} pe.txt {rnd.randrange(10**6)}\n"
    r=subprocess.run(['./lim_my'],input=inp,capture_output=True,text=True); o=[x for x in r.stdout.splitlines()]; a=[x for x in o if x.split()[0] in('우리승','상대승','모름')][0].split()[0]
    want=solver(frozenset(i for i,x in enumerate(f) if x))(s,frozenset(),t) if mode in(0,4,5) else solver(frozenset(range(len(kinds))))(s,frozenset(),t)
    cnt['runs mode %d'%mode]+=1
    if a!=('우리승' if want else '상대승'): cnt['WRONG ANSWER mode %d'%mode]+=1; print('WRONG',mode,inp,o)
    if a=='우리승':
        z=[x for x in o if x.startswith('잼 자리')][0]; U={int(x) for x in z.split('|')[1].split()}; pol={}
        for l in open('pe.txt'): x,m=l.split(' > '); x=x.split(); pol[int(x[0]),tuple(sorted(tuple(map(int,y.split(':'))) for y in x[1:]))]=int(m)
        seen=set()
        def chk(y,t,u): # u counts used per kind
            k=(y,t,u); 
            if k in seen: return True
            seen.add(k); d=dict(u)
            if t:
                g=pol.get((y,u)); 
                if g is None or g not in U or kinds[g][0] not in H[y] or d.get(g,0)>=c[kinds[g]]: return False
                d[g]=d.get(g,0)+1; return chk(kinds[g][1],0,tuple(sorted(d.items())))
            for g,k2 in enumerate(kinds):
                if k2[0] in H[y] and d.get(g,0)<c[k2]:
                    e=dict(d); e[g]=e.get(g,0)+1
                    if not chk(k2[1],1,tuple(sorted(e.items()))): return False
            return True
        good=chk(s,t,()); cnt['certificates '+('ok' if good else 'BAD')]+=1; cnt['strategy words alone still win (definition)' if solver(frozenset(U))(s,frozenset(),t) else 'STRATEGY WORDS ALONE LOSE']+=1; cnt['original win' if solver(frozenset(range(len(kinds))))(s,frozenset(),t) else 'ORIGINAL LOSS']+=1; cnt['state count ok' if len(seen)==int(z.split()[2]) else 'STATE COUNT OFF']+=1
print(sorted(cnt.items()))
