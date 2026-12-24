# 꾼 상자 씨앗 축소(gadgets: D1 674단어)의 방법이 진짜 단어 부분 판에서도 틀리는가. 지킴 단어 모두 남은 상태에서 참값과 축소값 비교
from st import *
import random,sys,time
sys.setrecursionlimit(20000); rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time()
fix='꾼둑 꾼둑꾼둑 둑슨 슨몽 몽둥이춤 못둑 몽꾼 춤꾼 춤알못 짐꾼 못핀 십자못 십자나사못 눅십'.split()
bad=set(ix[c] for c in '꽝'); BAN=set(gi[w] for w in ['춤가락'])|{k for k in range(NG) if dst[k]==K or K in src[k]}
seed={ix['꾼']:'L',ix['둑']:'W',ix['슨']:'L'}
C=collections.Counter(); best=None
ALL=[(w,k) for k in range(NG) for w in g[k] if w not in fix and k not in BAN]
bysrc=collections.defaultdict(list)
for w,k in ALL:
    for s in src[k]: bysrc[s].append((w,k))
while time.time()-t0<T:
    L=[(w,gi[w]) for w in fix]; seen=set(fix); S=[ix[c] for c in '핀몽룩눅']
    for _ in range(rnd.randint(4,9)):
        s=rnd.choice(S); c=[x for x in bysrc[s] if x[0] not in seen]
        if not c: continue
        if rnd.random()<.6:
            c2=[x for x in c if dst[x[1]] in S]; c=c2 or c
        w,k=rnd.choice(c); L.append((w,k)); seen.add(w); S.append(dst[k])
    n=[0]*NG
    for w,k in L: n[k]+=1
    nodes=set(dst[k] for _,k in L)|{s for _,k in L for s in src[k]}
    lab={}; lab.update(seed); D=[dst[k] for w,k in L]; out={}
    for i,(w,k) in enumerate(L):
        for s in src[k]: out.setdefault(s,[]).append(i)
    ch=True
    while ch:
        ch=False
        for s in nodes:
            if s in lab: continue
            z=[lab.get(D[i]) for i in out.get(s,()) if D[i]!=s]; lp=sum(D[i]==s for i in out.get(s,()))
            if 'L' in z: lab[s]='W'; ch=True
            elif all(x=='W' for x in z) and all(len(src[L[i][1]])==1 for i in out.get(s,()) if D[i]==s): lab[s]='LW'[lp%2]; ch=True
    red=sum(1<<i for i in range(len(L)) if D[i] not in lab)
    m1={}
    def val(s,m):
        q=m1.get((s,m))
        if q is not None: return q
        if len(m1)>40000: raise OverflowError
        r=False
        for i in out.get(s,()):
            if m>>i&1 and not val(D[i],m&~(1<<i)): r=True; break
        m1[s,m]=r; return r
    full=(1<<len(L))-1
    try:
        for s in nodes:
            t=val(s,full)
            if s in lab: C['정적 '+('맞음' if t==(lab[s]=='W') else '틀림')]+=1; bad_=t!=(lab[s]=='W')
            else: r=val(s,red); C['축소 '+('맞음' if t==r else '틀림')]+=1; bad_=t!=r
            if bad_ and (best is None or len(L)<best[0]): best=(len(L),SL[s],'LW'[t],lab.get(s),[w for w,_ in L])
    except OverflowError: C['넘침']+=1
print(dict(C)); print('반례',best)
