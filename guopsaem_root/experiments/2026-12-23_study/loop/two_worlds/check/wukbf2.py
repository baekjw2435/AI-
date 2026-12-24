# 욱 상자를 못둑 샛길을 따라가는 길을 심어 시험
from base import *
import random,sys,time
sys.setrecursionlimit(20000); rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); drop=sys.argv[3].split(',') if len(sys.argv)>3 else []
fix=[w for w in '욱욱 회장꾼 꾼둑 꾼둑꾼둑 둑슨 슨몽 몽둥이춤 못둑 몽꾼 춤꾼 회즙 청둑'.split() if w not in drop]
no={'춤가락','잎자욱'}|set(drop); bad=set(ix[c] for c in '꾼둑슨춤못꽝')
def path(a,b):
    prev={ix[a]:None}; q=[ix[a]]
    for s in q:
        ks=OUT[s][:]; rnd.shuffle(ks)
        for k in ks:
            z=dst[k]
            if z in prev or (z in bad and z!=ix[b]) or g[k][0] in no or z==ix['욱']: continue
            if s==ix['회'] and b=='십' : continue
            prev[z]=(s,k); q.append(z)
            if z==ix[b]:
                r=[]
                while prev[z]: s,k=prev[z]; r.append(k); z=s
                return r[::-1]
C=collections.Counter(); best=None; Y=ix['욱']
ALL=[(w,k) for k in range(NG) for w in g[k] if w not in fix and dst[k]!=ix['꽝'] and ix['꽝'] not in src[k] and w not in no]
while time.time()-t0<T:
    ks=path('욱','십')+[gi['십자못']]+path('몽','회')+[gi['회꽈'],gi['꽈욱']]
    L=[(w,gi[w]) for w in fix]; seen=set(fix)
    for k in ks:
        w=rnd.choice([x for x in g[k] if x not in no] or [None])
        if w and w not in seen: seen.add(w); L.append((w,k))
    S=set(dst[k] for _,k in L); near=[(w,k) for w,k in ALL if dst[k] in S and src[k]&S and w not in seen]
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
print('뺀 지킴',drop,dict(C),'| 반례',' '.join(best) if best else '없음')
