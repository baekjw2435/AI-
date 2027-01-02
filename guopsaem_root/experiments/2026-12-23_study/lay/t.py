# 작은 마구잡이 사전에서 정의대로 센 답과 견준다: W/L 은 진짜 답과 같아야 하고, 한도 안에서 이길 수 있으면 N 이라고 하면 안 된다
import sys,random,subprocess,collections; from functools import lru_cache; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A; BIN=sys.argv[5] if len(sys.argv)>5 else 'coreL2'
sys.setrecursionlimit(20000); rnd=random.Random(int(sys.argv[1])); C=collections.Counter(); bad=0
for it in range(int(sys.argv[2])):
    n=rnd.randint(3,7); L='가나다라마바사'[:n]; W=sorted({rnd.choice(L)+chr(0xAC00+588*12+i)+rnd.choice(L) for i in range(rnd.randint(8,20))}); H={a:[a] for a in L}
    if rnd.random()<.5: H[L[0]]=[L[0],L[1]]
    MODE=sys.argv[3]; 
    if MODE!='raw':
        cnt=collections.Counter((w[0],w[-1]) for w in W); V=[]; left={}
        for (x,y),n_ in cnt.items(): left[x,y]=(n_%2 if x==y else max(0,n_-cnt[y,x]))
        if MODE=='noloop': left={k:(0 if k[0]==k[1] else v) for k,v in left.items()}
        for w in W:
            k=(w[0],w[-1])
            if left[k]>0: left[k]-=1; V.append(w)
        W=V
        if not W: continue
    if MODE!='raw' and sys.argv[4]=='x': H={a:[a] for a in L}
    e=A.Eng(W,H,1); q=[]
    @lru_cache(None)
    def win(s,u): return any(not win(w[-1],u|{w}) for w in W if w[0] in H[s] and w not in u)
    for hub in L[:3]:
        cls={c for c in L if e.ix.get(c)==e.ix[hub]} if hub in e.ix else set()
        if not cls: continue
        @lru_cache(None)
        def lim(s,u,t,k): # 이기려는 쪽이 이기나 (t=1 이기려는 쪽 차례)
            m=[w for w in W if w[0] in H[s] and w not in u]
            if t: return any(lim(w[-1],u|{w},0,k) for w in m)
            return all((w[-1] not in cls or k>0) and lim(w[-1],u|{w},1,k-(w[-1] in cls)) for w in m)
        for lt in (0,1):
            for k in (0,1,2): q.append((hub,lt,k,rnd.choice(L))) 
        q=[x for x in q if x[3] in e.ix]; 
    c=e.inp+f'-20 NOISE 3\n-20 SEED {it}\n-2 5\n'+''.join(f'-20 HUB {e.ix[h]}\n-20 LT {lt}\n-20 LK {k}\n{e.ix[s]} 0 \n' for h,lt,k,s in q); env={'EVX':'1'}
    r=subprocess.run(['./'+BIN,'5','1','3000',rnd.choice('02')],input=c,capture_output=True,text=True); z=[l.split()[0] for l in r.stdout.splitlines() if l[:1] in 'WLN?']
    if len(z)!=len(q): print('멈춤',r.returncode,r.stderr[-200:],W,H); bad+=1; continue
    for (h,lt,k,s),a in zip(q,z):
        real='W' if win(s,frozenset()) else 'L'; cls={c for c in L if e.ix.get(c)==e.ix[h]}
        @lru_cache(None)
        def lim(s,u,t,k):
            m=[w for w in W if w[0] in H[s] and w not in u]
            if t: return any(lim(w[-1],u|{w},0,k) for w in m)
            return all((w[-1] not in cls or k>0) and lim(w[-1],u|{w},1,k-(w[-1] in cls)) for w in m)
        lw=lim(s,frozenset(),int(lt==0),k); C[a,'한도안승' if lw else '한도안못이김']+=1
        if a in 'WL' and a!=real or a=='?' or (a=='N' and lw): bad+=1; print('어긋남',a,real,lw,h,lt,k,s,W,H)
print('틀림',bad,dict(C))
