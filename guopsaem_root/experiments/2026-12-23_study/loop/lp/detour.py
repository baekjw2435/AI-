"""detour.py 이름 바탕 : 상대가 면쟁·쟁볕·볕뉘로 돌아왔을 때 뉘우춤→춤가락→락→낙면으로 다시 면을 넘긴 자리 z 는 바탕의 면 자리 b 와 닮았다(우회한 단어만 더 쓰였다).
z 를 b 의 답을 그대로 따라 풀어 보고, 어디서 따라갈 수 없는지 센다(도는 계산기를 하나 갈라 쓴다)"""
import sys,os,time,random,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng; sys.setrecursionlimit(20000)
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); PAR=o.par; KG=o.kg; OKN=o.kn; PT=o.ptr; random.seed(int(os.environ.get('SEED','1')))
cap=[len(g) for g in e.g]; OUT={}
for i,g in enumerate(e.g):
    for y_ in eng.acc[g[0]]: OUT.setdefault(y_,[]).append(i)
F=[x for x in spl if x<n0 and e.S[Y[x]]=='뉘' and R[x]==1 and L[x] and V[x]<0]; F.sort(key=lambda x:len(path(x))); NS=int(os.environ.get('NS','3')); S=[F[int((len(F)-1)*(i+.5)/NS)] for i in range(NS)]
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); cnt=collections.Counter()
def ask(y,u,l,c):
    w.write(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+c}\n"); w.flush(); a=r.readline().split()[0]; cnt[l]+=1; return {'W':1,'L':0}.get(a,-1)
nm=lambda g:e.g[g][0]
def kids(b): return {int(KG[j]):int(OKN[j]) for j in range(PT[b],PT[b+1]) if OKN[j]>=0}
def run(b,u,T):
    memo={}; holes=collections.Counter(); ex=[]; t0=time.time(); nn=[0,0]; stop=[0]
    def leaf(y,u,c,why,g):
        for l in (.06,.4):
            v=ask(y,u,l,c)
            if v>=0: break
        if v==c: return 1
        k=(why,'뒤집힘' if v>=0 else '모름',e.S[y],nm(g)); holes[k]+=1; ex.append((why,v,y,list(u))); return 0
    def go(b,u,y,c,dep):
        k=(y,tuple(sorted(u)));
        if k in memo: return memo[k]
        nn[0]+=1; v=ask(y,u,.004,c)
        if v>=0:
            memo[k]=int(v==c)
            if v!=c: holes[('답 바뀜','뒤집힘',e.S[y],nm(u[-1]))]+=1
            return memo[k]
        if time.time()-t0>T: stop[0]=1; return 0
        memo[k]=1; nn[1]+=1; q=kids(b); cu=collections.Counter(u); av=lambda g:cu[g]<cap[g]
        if c==1:
            a=[g for g in q if av(g)]
            if not a: memo[k]=leaf(y,u,c,'바탕 답을 이미 씀',next(iter(q),u[-1])); return memo[k]
            memo[k]=go(q[a[0]],u+[a[0]],int(Y[q[a[0]]]),0,dep+1); return memo[k]
        s=1
        for g in OUT.get(e.S[y],()):
            if not av(g) or stop[0]: continue
            z=e.ix[e.g[g][0][-1]]
            if g in q: s&=go(q[g],u+[g],z,1,dep+1)
            else: s&=leaf(z,u+[g],1,'바탕에 없던 수',g)
        memo[k]=s; return s
    ok=go(b,u,int(Y[b]),int(R[b]),0); return ok and not stop[0],nn,holes,time.time()-t0,stop[0]
for x in S:
    p=[int(t) for t in path(x)]; i=max(j for j in range(len(p)) if nm(p[j])=='쟁볕'); b=x
    for _ in range(3): b=int(PAR[b])      # 뉘 → 볕 → 쟁 → 쟁으로 보낸 자리
    print(len(p),' '.join(map(nm,p))[-90:],'| b 글자',e.S[Y[b]],'이김' if R[b] else '짐',flush=True); cu=collections.Counter(pre+p)
    if e.S[Y[b]]!='면' or R[b]: print('   면 자리가 아님'); continue
    u=pre+p+[e.gi['뉘우춤'],e.gi['춤가락'],e.gi['낙면']]
    if cu[e.gi['낙면']]>=cap[e.gi['낙면']]: print('   낙면이 없음'); continue
    ok,nn,h,t,st=run(b,u,float(os.environ.get('T','25'))); print('   풀림' if ok else '   못 풂','자리',nn,'초',round(t,1),'시간 다 씀' if st else '','구멍',sum(h.values()),h.most_common(10),flush=True)
w.close(); print(cnt)
