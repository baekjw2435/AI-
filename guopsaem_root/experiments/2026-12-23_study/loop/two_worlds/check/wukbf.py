# 욱 상자(욱욱=1, 잎자욱=0, 지킴 단어)를 진짜 사전의 부분 판에서 정확한 탐색으로 시험. 모드 a: 연구자가 적은 지킴 단어만, b: 내가 보탠 조건까지
from base import *
import random,sys,time
sys.setrecursionlimit(20000)
mode=sys.argv[1]; rnd=random.Random(int(sys.argv[2])); T=float(sys.argv[3]); extra=int(sys.argv[4]); t0=time.time()
A=['욱욱','회장꾼','꾼둑','꾼둑꾼둑','둑슨','슨몽','몽둥이춤']
B=A+['못둑','몽꾼','춤꾼','회즙','청둑']
fix=A if mode=='a' else B
drop=sys.argv[5].split(',') if len(sys.argv)>5 else []
fix=[w for w in fix if w not in drop]
Kset={k for k in range(NG) if dst[k]==ix['꽝'] or ix['꽝'] in src[k]}
ban={gi['춤가락'],gi['잎자욱']}|Kset
ws=[(w,k) for k in range(NG) if k not in ban for w in g[k]]
core=set(ix[c] for c in '욱청회꽈꾼둑슨몽춤못핀짐덕향붕즙핵면벽형운급칙삽땜첩똑똘')
near=[(w,k) for w,k in ws if dst[k] in core and src[k]&core and w not in B and w not in drop]
key=[(w,k) for w,k in near if any(c in '욱꽈못' for c in (w[0],w[-1])) or w in('회꽈',) or w[-1]=='회' or w[-1]=='몽']
C=collections.Counter(); best=None
def val(s,m):
    q=memo.get((s,m))
    if q is not None: return q
    if len(memo)>60000: raise OverflowError
    r=False
    for i in out.get(s,()):
        if m>>i&1 and not val(D[i],m&~(1<<i)): r=True; break
    memo[s,m]=r; return r
U=ix['욱']
while time.time()-t0<T:
    e=rnd.randint(4,extra); L=[(w,gi[w]) for w in fix]
    pick=rnd.sample(key,min(len(key),e*2//3))+rnd.sample(near,e-e*2//3)
    if mode=='a' and rnd.random()<.5: pick+=[(w,gi[w]) for w in B if w not in A and rnd.random()<.5]
    seen=set(w for w,_ in L)
    for w,k in pick:
        if w not in seen: seen.add(w); L.append((w,k))
    if '회꽈' not in seen and rnd.random()<.8:
        for w in ('회꽈','꽈욱'): L.append((w,gi[w])); seen.add(w)
    out={}; D=[dst[k] for w,k in L]
    for i,(w,k) in enumerate(L):
        for s in src[k]: out.setdefault(s,[]).append(i)
    memo={}
    try: v=val(U,(1<<len(L))-1)
    except OverflowError: C['넘침']+=1; continue
    C['LW'[v]]+=1
    if not v and (best is None or len(L)<len(best)): best=[w for w,_ in L]
print(mode,dict(C)); 
if best: print('반례(욱=L) 남은 단어:',' '.join(best))
