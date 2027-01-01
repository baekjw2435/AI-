"""wks.py : 막고 걷기(-83)가 꺼지지 않고 규칙대로 도는지 혼자 켠 계산기로 작게 본다. 상자는 그 자리에서 짧게 물어 만든 것만 쓴다"""
import sys,random; exec(open('lp/liv.py').read().split("def live(")[0].replace('coreZ71','coreZ72'))
def say(m):
    w.write(m+'\n'); w.flush()
    while True:
        q=r.readline()
        if not q: raise SystemExit(f'꺼짐 {z.p.poll()}')
        q=q.split()
        if q and q[0] in ('W','L','?','Y','C'): return q
rr=random.Random(3); X=[x for x in range(n0) if V[x]>=0]; X=rr.sample(X,400); n=0; c=collections.Counter(); t0=time.time(); hard=[]
for x in X:
    p=pre+[int(t) for t in path(x)]; q=say(f"-60 {int(Y[x])} {len(p)} {' '.join(map(str,p))} 0 0.05 20000"); c[q[0]]+=1
    if q[0]=='?': hard.append(x)
    if time.time()-t0>25: break
print('물음',dict(c),f'{time.time()-t0:.0f}초 어려운 것',len(hard)); t0=time.time(); d=collections.Counter()
for x in hard[:12]:
    p=pre+[int(t) for t in path(x)]; v=int(V[x]); q=say(f"-83 {int(Y[x])} {v} {len(p)} {' '.join(map(str,p))} 3 100 100 300 3 2 1 2 3"); d[q[1]==('W' if v else 'L'),q[1]]+=1; print(S[Y[x]],v,' '.join(q)[:330],flush=True)
    if time.time()-t0>40: break
print(dict(d))
