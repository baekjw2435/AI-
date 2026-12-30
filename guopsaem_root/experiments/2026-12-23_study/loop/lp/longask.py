"""longask.py 이름 바탕 : 지금 가장 싼 줄기들에 걸린 갈래를 뽑아, 묻는 시간을 늘리면 얼마나 풀리는지 잰다(도는 계산기를 하나 갈라 쓴다)"""
import sys,os,time,random; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; NS=int(os.environ.get('NS','60')); LIM=[float(t) for t in os.environ.get('LIM','0.06,0.25,1').split(',')]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); h=np.load(f'lp/{A}.hz.npz') if os.path.exists(f'lp/{A}.hz.npz') else None
z=np.load(f'lp/{os.environ["HZ"]}.hz.npz'); lv=z['lv']; C=z['C'][0]; val=z['val']; spl=set(z['sx'].tolist()); two=dict(zip(lv.tolist(),map(tuple,C.tolist())))
K=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); random.seed(int(os.environ.get('SEED','1')))
def down(x,g):      # 싼 쪽으로 내려가되 비슷하게 싼 답 가운데서는 아무거나
    while x in spl:
        q=[w for w in K(x) if w in two and val[w]<0]
        if not q: return None
        if g: m=min(two[w][0] for w in q); q=[w for w in q if two[w][0]<=m+1.5]; x=random.choice(q)
        else: x=random.choices(q,[two[w][1]+.1 for w in q])[0]
        g=1-g
    return x,g
rt=[(int(w),1-int(R[x])) for x in range(n0) if L[x] and V[x]<0 for w in K(x) if w>=n0 and w in two and val[w]<0]; S=set(); t0=time.time()
random.shuffle(rt); i=0; rt.sort(key=lambda t:two[t[0]][t[1]]); print('시작 자리',[(e.S[Y[x]],g,round(two[x][g],1)) for x,g in rt[:12]]); rt=rt[:30]
while len(S)<NS and i<20000 and rt:
    x,g=rt[i%len(rt)]; i+=1; r=down(x,g)
    if r: S.add(r)
S=list(S); random.shuffle(S); print('뽑은 갈래',len(S),'이김 바람',sum(g for x,g in S),flush=True)
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); print('붙음',r.readline().strip()[:80],flush=True); res=[]; T0=time.time()
for x,g in S:
    if time.time()-T0>float(os.environ.get('TT','80')): break
    u=pre+[int(t) for t in path(x)]; row=[x,g]
    for l in LIM:
        t=time.time(); w.write(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+R[x]}\n"); w.flush(); a=r.readline().strip(); dt=time.time()-t
        if not res and l==LIM[0]: print('답 꼴',a[:160],flush=True)
        c=[t for t in a.split() if t in ('W','L','?')]; v={'W':1,'L':0}.get(c[0],-1) if c else -2; row+=[v,dt]
        if v>=0: break
    res.append(row)
w.close(); print('물은 갈래',len(res),'초',round(time.time()-T0))
for g in (0,1):
    q=[r_ for r_ in res if r_[1]==g]; print('바라는 답','짐이김'[g*1:g*1+1] if 0 else ('이김' if g else '짐'),len(q),end=': '); left=len(q)
    for i,l in enumerate(LIM):
        k=[r_ for r_ in q if len(r_)>2+2*i]; a=sum(r_[2+2*i]==g for r_ in k); b=sum(r_[2+2*i]==1-g for r_ in k); print(f'{l}초 물은 {len(k)} 바라는 답 {a} 반대 {b} 실제 초 {sum(r_[3+2*i] for r_ in k):.1f}',end=' | ')
    print()
np.save(f'lp/longask_{os.getpid()}.npy',np.array([r_+[-9]*(2+2*len(LIM)-len(r_)) for r_ in res],float))
