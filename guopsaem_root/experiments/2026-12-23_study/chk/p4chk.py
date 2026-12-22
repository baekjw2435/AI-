from rq import *; from functools import lru_cache
sub=['면사포구름','늠쩍','쩍쩍','쩍하면']; base=[w for w in FW if w!='면사포구름']+['벚꽃잎','잎덧거름','늠름','늠급','늠균']
for s in '면름쩍': 
    ex=[w for w in D if w[0] in (s,conv(s)) and w not in base]; assert set(ex)<=set(sub),(s,ex); assert all(w[-1] in '면름쩍' for w in ex); print(s,'exits',ex)
@lru_cache(None)
def f(s,u): return any(w[0] in (s,conv(s)) and not u>>i&1 and not f(w[-1],u|1<<i) for i,w in enumerate(sub))
print({s:'LW'[f(s,0)] for s in '면름쩍'})
R=['늠쩍','쩍쩍','쩍하면']; rng=random.Random(5); S=sorted({w[-1] for w in D}); qs=[]
C='급수꾼 꾼둑 둑슨 슨몽 몽고주름'.split()
for _ in range(1500):
    p=rng.choice([0.03,.1,.2,.35,.6]); u=base+[w for w in D if w not in base and w not in sub and rng.random()<p]; s=rng.choice(S); qs+=[(s,None,u),(s,None,u+R)]
o=[x[0] for x in ref(qs,0.03,22)]; c=collections.Counter((o[i]+o[i+1]) for i in range(0,len(o),2)); print('full vs reduced:',c)
# line legality
s='급'; U=list(dict.fromkeys(base[:]));U.remove('늠균')
for w in C: assert w[0] in (s,conv(s)) and w not in U; print(s,'->',w,'| all exits here:',len([x for x in D if x[0] in (s,conv(s)) and x not in U]) if len([x for x in D if x[0] in (s,conv(s)) and x not in U])>4 else [x for x in D if x[0] in (s,conv(s)) and x not in U]); U.append(w); s=w[-1]
print(s,'exits',[x for x in D if x[0] in (s,conv(s)) and x not in U])
