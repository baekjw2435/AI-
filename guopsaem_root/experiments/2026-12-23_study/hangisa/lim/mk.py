# 기록된 판 몇 개의 증명을 단어로 적어 독립 검증기에 넘긴다. 쓰는 시간과 검사하는 시간도 잰다
from lim2 import *; import time; kind=sys.argv[1]; D=hangisa() if kind=='han' else gue(); E=len(D.TY); SY=[s for s in D.T if len(D.T[s])>=2]; t0=time.time(); n=0
for fn in sorted(__import__('glob').glob(f'cx_{kind}_*.js')):
    sd=int(fn[:-3].split('_')[2]); rnd=random.Random(sd*1000+7+(kind=='gue')); B=[]
    for _ in range(300): od=list(range(E)); rnd.shuffle(od); s=rnd.choice(SY) if kind=='han' or rnd.random()<.6 else '면'; B.append((s,od))
    for l in list(open(fn)):
        r=json.loads(l); 
        if time.time()-t0>28: break
        s,od=B[r[8]]; on=set(od[:r[3]]); turn=1 if r[7]=='상대승' else 0; h=go(D,s,turn,[1]*E,on,4,6)
        if 'U' not in h or h['증명']>25000: print(s,r[3],'증명이 커서 안 적음',h.get('증명'),h.get('너무큼')); continue
        u=set(h['U']); pf=f'c2/p_{kind}.txt'; z=go(D,s,turn,[int(j in u) for j in range(E)],on,0,6,pf=pf)
        if 'U' in z: cert(D,s,turn,on,z['U'],HERE+'/'+pf,f'c2/{kind}_{sd}_{r[8]}_{r[3]}.json',f'{kind} {s} {r[3]}'); n+=1
print(kind,'적은 증명',n,f'{time.time()-t0:.1f}초')
