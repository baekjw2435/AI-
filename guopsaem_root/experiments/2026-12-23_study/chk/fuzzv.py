# soundness fuzz of vchk: random small games, random boxes (true and false claims); fixpoint-remove rejected boxes; everything that survives must be true by exhaustive raw search
import random,subprocess,sys,time,itertools,re,os
from functools import lru_cache
from facts2 import conv
rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); BIN=sys.argv[3] if len(sys.argv)>3 else './vchk'; t0=time.time(); games=claims=false=acc=accfalse=0; rules={}
SY=['가','나','름','늠','려','여','녀','락','낙','라','나','리','이','니','면','마','바']; t='f%d'%os.getpid()
env=dict(os.environ,SMALL='1')
while time.time()-t0<T:
    sy=rng.sample(sorted(set(SY)),rng.randint(2,5)); ws=set()
    for _ in range(rng.randint(2,8)): ws.add(rng.choice(sy)+rng.choice('abcd')+rng.choice(sy))
    for x in sy:
        for _ in range(rng.choice([0,1,1,1,2])): ws.add(x+rng.choice('abcd')+x)
    W=sorted(ws); rng.shuffle(W); W=W[:11]
    S=sorted({w[-1] for w in W}); W=[w for w in W if any(w[0] in (s,conv(s)) for s in S)]
    if len(W)<3: continue
    S=sorted({w[-1] for w in W}); 
    if any(not any(w[0] in (s,conv(s)) for s in S) for w in W): continue
    g={}
    for w in W: g.setdefault((tuple(s for s in S if w[0] in (s,conv(s))),w[-1]),[]).append(w)
    G=list(g.values()); src=[k[0] for k in g]; to=[k[1] for k in g]; cap=[len(x) for x in G]; E=len(G)
    @lru_cache(None)
    def f(s,c): return any(c[i] and s in src[i] and not f(to[i],c[:i]+(c[i]-1,)+c[i+1:]) for i in range(E))
    B={}; truth={}
    for _ in range(rng.choice([30,80,150])):
        s=rng.choice(S); base=[rng.randint(0,c) for c in cap]; iv=[]
        for i in range(E):
            r=rng.random()
            if r<0.55: iv.append((base[i],base[i]))
            elif r<0.7: iv.append((0,base[i]))
            elif r<0.85: iv.append((base[i],cap[i]))
            else: iv.append((0,cap[i]))
        pts=[p for p in itertools.product(*[range(a,b+1) for a,b in iv])] if 1 else 0
        if len(pts)>600: continue
        vals={f(s,p) for p in pts}; r=int(f(s,tuple(base)))
        if rng.random()<0.1: r=1-r
        i=len(B)+1; B[i]=[s,r,iv]; truth[i]=vals=={bool(r)}
    if not B: continue
    open(t+'.d','w').write('\n'.join(W)); open(t+'.g','w').write('\n'.join(' '.join(x) for x in G)+'\n'); open(t+'.s','w').write(' '.join(S))
    alive=set(B)
    games+=1; claims+=len(B); false+=sum(not v for v in truth.values())
    while alive:
        with open(t+'.c','w') as fo:
            for i in alive:
                s,r,iv=B[i]; k=' '.join(f'{h},{j}' for h in range(E) if s in src[h] for j in alive if B[j][0]==to[h] and B[j][1]==1-r)
                fo.write(f"{i} {S.index(s)} {r} 0 "+' '.join(f'{h},{a},{b if b<cap[h] or rng.random()<.5 else -1}' for h,(a,b) in enumerate(iv) if (a,b)!=(0,cap[h]))+' |'+k+'\n')
        o=subprocess.run([BIN,t+'.d',t+'.g',t+'.s',t+'.c'],input='',capture_output=True,text=True,env=env).stdout
        bad={int(x) for x in re.findall(r'FAIL box (\d+)',o)}
        if 'REJECT' in o: print(o); raise SystemExit
        if not bad: break
        alive-=bad
    if alive:
        for a,b in re.findall(r'(closure|door|loop|move) (\d+)',o): rules[a]=rules.get(a,0)+int(b)
    acc+=len(alive); x=[i for i in alive if not truth[i]]; accfalse+=len(x)
    if x: print('UNSOUND',W,[B[i] for i in x][:2]); 
    if accfalse>5: break
print('games',games,'claims',claims,'false claims',false,'accepted',acc,'accepted-but-false',accfalse,rules); [os.remove(t+e) for e in ('.d','.g','.s','.c')]
