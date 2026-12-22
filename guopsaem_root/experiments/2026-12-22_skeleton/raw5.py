"""t5 (exact search with the theorems) against exhaustive search written from the rules, on random dictionaries with 두음 cases."""
import random, sys, time, subprocess; from functools import lru_cache; from cmp import text, ModelV3
from verify_v3 import conv
seed0,secs=int(sys.argv[1]),float(sys.argv[2]); t=time.time(); inp=[]; ans=[]; nd=0; seed=seed0; names=[]
while time.time()-t<secs:
    seed+=1; rng=random.Random(seed); sy=rng.sample('가나다마바락낙름늠려여',rng.randint(4,8)); W=sorted({rng.choice(sy)+''.join(rng.choice('갹걱격곡') for _ in range(rng.randint(0,2)))+rng.choice(sy) for _ in range(rng.randint(9,19))}|{s+s for s in rng.sample(sy,2)})
    E=[(w[0],w[-1]) for w in W]; n=len(E); adj={h:[i for i in range(n) if E[i][0] in (h,conv(h))] for h in set(sy)}
    @lru_cache(None)
    def raw(h,u): return any(not u>>i&1 and not raw(E[i][1],u|1<<i) for i in adj[h])
    m=ModelV3('\n'.join(W).encode(),len(W)); nd+=1
    for h in rng.sample(sorted({w[-1] for w in W}),2):
        v,c,_=m.position({'initial_syllable':h,'history':[]}); inp.append(text(m,v,c)); ans.append(raw(h,0)); names.append((seed,h))
o=subprocess.run(['./t5b'],input=''.join(inp),capture_output=True,text=True).stdout.split('\n')[:-1]
assert len(o)==len(ans); bad=[n for n,x,a in zip(names,o,ans) if (x[0]=='W')!=a]; print('dictionaries',nd,'positions',len(ans),'needed search',sum(x.split()[1]!='0' for x in o),'L',ans.count(False),'WRONG',len(bad),bad[:3])
