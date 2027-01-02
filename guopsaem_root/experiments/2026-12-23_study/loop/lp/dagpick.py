import sys,os,random,collections,json; os.chdir('/tmp/claude-0/s/277957607726/scratchpad/indep/me'); import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load('gr2','gp2c'); rnd=random.Random(8); n=min(len(KL),len(V),len(TR)); K=np.asarray(KL)
# V 의 뜻: 펼쳐서 풀린 자리에서 자식과 견준다
c=np.nonzero((V[:n]>=0)&(K[:n]>0))[0]; a=collections.Counter()
for x in rnd.sample(c.tolist(),4000):
    k=[int(V[z]) for z in KN[KS[x]:KS[x]+KL[x]]]; a[int(V[x]),'지는 자식 있음' if 0 in k else '모두 이기는 자식' if all(q==1 for q in k) else '모름']+=1
print('V 와 자식',a)
PAR=None
for nm in ('path',):
    f=path.__closure__; PAR=[c_.cell_contents for c_ in f if hasattr(c_.cell_contents,'dtype')][0]; print([ (c_.cell_contents.dtype,len(c_.cell_contents)) for c_ in f if hasattr(c_.cell_contents,'dtype')],f and path.__code__.co_freevars)
ci={q:c_.cell_contents for q,c_ in zip(path.__code__.co_freevars,path.__closure__)}; PAR=ci['PAR']
T=np.asarray(TR)[:n]; h=np.nonzero((V[:n]>=0)&(T>=0.1)&(K[:n]==0))[0].tolist(); lose=set()
for x in h:
    y=int(PAR[x])
    while y>=0 and V[y]>=0:
        if V[y]==0: lose.add(y)
        y=int(PAR[y])
K=K[:n]; V_=V[:n]
for v in (0,1):
    for k in (0,1): z=(V_==v)&((K>0)==bool(k)); print('받은 쪽','승' if v else '패','펼침' if k else '잎',int(z.sum()),'시간 분포',np.percentile(T[z],[50,90,99,99.9,100]).round(3) if z.any() else '')
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]; blk=[e.gi[w] for w in os.environ['BLK'].split(',') if w]; out=[]
from collections import defaultdict
def take(z,nm,m):
    by=defaultdict(list); [by[int(Y[x])].append(int(x)) for x in np.nonzero(z)[0]]; ks=list(by); rnd.shuffle(ks); g=[]
    while len(g)<m and ks:
        for q in list(ks):
            if len(g)>=m: break
            b=by[q]; g.append(b.pop(rnd.randrange(len(b)))); 
            if not b: ks.remove(q)
    for x in g:
        u=collections.Counter(pre+[int(q) for q in path(x)]); rem=[]
        for q,t in u.items(): rem+=list(e.g[q])[:t]
        for b in blk: rem+=[z for z in e.g[b] if z not in rem]
        out.append((e.S[int(Y[x])],nm,int(V[x]),float(T[x]),rem,[e.g[q][0] for q in path(x)][-3:]))
take((V_==0)&(K>1),'패',400)
json.dump(out,open('/tmp/claude-0/s/277957607726/scratchpad/think2/lose.js','w')); print(len(out),collections.Counter((a[1],a[2]) for a in out)); [print(a[0],a[1],a[2],a[3],len(a[4]),a[5]) for a in rnd.sample(out,min(6,len(out)))]
