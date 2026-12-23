"""a형에서 되는 대로(바로 지는 수는 빼고) 둔 자리마다, 새로 상쇄되는 짝이 몇이나 생기는지"""
import sys,random,time; sys.path[:0]=['.','lp','cross']; from canc import *
sd,T,w0=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; R=random.Random(sd); U0=NM+G+[w0]; B0=[w for w in WW if w not in set(U0)]; t0=time.time(); D=collections.defaultdict(list); ex=collections.Counter()
while time.time()-t0<T:
    log,Cur,r=reduce(B0,w0[-1]); y=w0[-1]; d=0
    while True:
        mv=[w for w in Cur if y in acc[w]]
        if not mv: break
        w=R.choice(mv); y=w[-1]; d+=1; n0=len(Cur); log,Z,r=reduce([z for z in Cur if z!=w],y)
        if r: D[d].append((0,0,1)); break
        k=2*sum(map(len,log)); D[d].append((k,len(Z),0)); 
        for s in log:
            for p in s: ex[p]+=1
        Cur=Z
g=collections.defaultdict(list)
for d in D: g[d//10*10]+=D[d]
print(w0,'깊이 묶음: 자리 수, 끝난 비율, 새로 상쇄된 단어가 있는 자리 비율, 평균 상쇄, 평균 남은 단어'); 
for d in sorted(g): x=g[d]; a=[q for q in x if not q[2]]; print(' ',d,len(x),'%.3f'%(sum(q[2] for q in x)/len(x)),'%.3f'%(sum(q[0]>0 for q in a)/max(1,len(a))),'%.2f'%(sum(q[0] for q in a)/max(1,len(a))),int(sum(q[1] for q in a)/max(1,len(a))))
print('자주 나온 짝',ex.most_common(14))
