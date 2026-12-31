"""oblig.py 이름 바탕 길목들 초 : 길목에서 열쇠 말 g(G)를 뺀 판의 증명을 온전한 판에 옮겨 걷는다. 온전한 판에서 바로 풀리면 거기서 멈추고, 상대가 g 를 낼 수 있는 곳에서는 '그 뒤 자리'가 숙제가 된다. 숙제가 몇 개이고 그 가운데 몇 개가 바로 풀리는지 센다. 환경 G PT"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','22')); sys.setrecursionlimit(10**5)
hub=[ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤뻑' if c in ix]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
for x in [int(t) for t in NM.split(',')]:
    for gn in os.environ.get('G','뻑하면,형성면').split(','):
        g=e.gi[gn]; T0=time.time(); memo={}; ob={}; op_={}; fail=collections.Counter(); na=[0]; u=pre+[int(t) for t in path(x)]
        def ak(y,b,l): na[0]+=1; return ask(y,b,l,1)[0]
        def f(y,b,me,d):
            """돌려줌: 남은 숙제 자리의 모음(없으면 풀림), None 이면 이 길로는 안 됨"""
            k=(y,tuple(sorted(b)))
            if k in memo: return memo[k]
            if time.time()-T0>PT: fail['시간']+=1; return frozenset([k])
            q=ak(y,b,LM); want='W' if me else 'L'
            if q in 'LW': memo[k]=frozenset() if q==want else None; return memo[k]
            K=kids(y,b)
            if me:
                if any(to[h]<0 for h in K): memo[k]=frozenset(); return memo[k]
                best=None; c=[h for h in K if h!=g and ak(to[h],b+[h,g],LM)=='L']; c.sort(key=lambda h:len(kids(to[h],b+[h])))
                if not c: fail['우리 답 모름 '+Sy[y]]+=1; memo[k]=frozenset([k]); return memo[k]
                for h in c[:2]:
                    r_=f(to[h],b+[h],False,d+1)
                    if r_ is not None and (best is None or len(r_)<len(best)): best=r_
                    if best is not None and not best: break
                memo[k]=best; return best
            tot_=set()
            for h in K:
                if to[h]<0: memo[k]=None; return None
                if h==g:
                    z=(to[g],tuple(sorted(b+[g])))
                    if z not in ob: op_[z]=b+[g]; ob[z]=ak(to[g],b+[g],LM*4)
                    if ob[z]=='L': fail['g 뒤에 우리가 짐']+=1; memo[k]=None; return None
                    if ob[z]!='W': tot_.add(z)
                    continue
                r_=f(to[h],b+[h],True,d+1)
                if r_ is None: memo[k]=None; return None
                tot_|=r_
            memo[k]=frozenset(tot_); return memo[k]
        r0=f(int(Y[x]),u,bool(R[x]),0); c_=collections.Counter(ob.values())
        print(x,'깊이',len(u)-len(pre),gn,'| 뿌리:', '이 길로는 안 됨' if r0 is None else '풀림!' if not r0 else f'남은 숙제 {len(r0)}','| g 뒤 숙제',len(ob),dict(c_),'| 걸은 자리',len(memo),'물음',na[0],f'{time.time()-T0:.0f}초',dict(fail.most_common(6)),flush=True)
        if r0:
            for z in list(r0)[:4]:
                b=op_.get(z); print('   숙제',Sy[z[0]],'지나온 말',' '.join(nm(h) for h in b[len(u):]) if b else '(시간/모름 자리)',flush=True)
                if not b: continue
                if os.environ.get('KEY'):
                    a=np.array(cap); np.subtract.at(a,b,1); hit=[]
                    for h in range(N):
                        if a[h]<=0 or to[h]<0 or not (to[h] in hub or any(m in hub for m in src[h])): continue
                        if time.time()-T0>PT+float(os.environ['KEY']): break
                        q=ask(z[0],b+[h]*int(a[h]),0.05,1)[0]
                        if q=='W': hit.append(nm(h))
                    print('     열쇠 말',len(hit),' '.join(hit),flush=True)
w.close()
