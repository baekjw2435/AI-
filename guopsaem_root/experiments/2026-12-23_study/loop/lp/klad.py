"""klad.py 이름 바탕 길목들 초 : 열쇠 말 사다리. 못 푼 자리에서 '이 말을 빼면 바로 풀리는 말' g 를 찾아, g 를 뺀 판의 증명을 온전한 판에 옮겨 걷는다. g 가 쓰이는 곳만 숙제로 남고, 숙제마다 같은 일을 되풀이한다(열쇠 말은 한 번씩만 쓰이므로 끝이 있다).
환경 LN PT KM(열쇠 말 몇 개까지 비교) DM(되풀이 깊이) RA"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); E_=os.environ.get; PT=float(E_('PT','50')); KM=int(E_('KM','3')); DM=int(E_('DM','14')); RA=float(E_('RA','1')); sys.setrecursionlimit(10**5)
hub=[ix[c] for c in '면쟁락틀객급탁첩름억겅칭벚긍휼균궤뻑웅형팡' if c in ix]; GL=[e.gi[t] for t in E_('KW','뻑하면,첩첩,첩혈쌍웅,늠균,겅겅,쟁첩,면쟁,면긍,휼방지쟁,틀기름,형성면').split(',')]; st=collections.Counter(); TT={}; T0=time.time(); dead_=lambda: time.time()-T0>PT
key=lambda y,b:(y,tuple(sorted(b)))
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
def ak(y,b,l=LM):
    k=key(y,b); v=TT.get(k)
    if v: return v
    st['물음']+=1; q=ask(y,b,l,1)[0]
    if q in 'LW': TT[k]=q
    return q
def walk(y,b,want,g,lim=12,tm=6):
    """g 를 뺀 판의 증명을 걸어 숙제 자리들을 모은다. 돌려줌: {숙제 열쇠:(글자,쓴 말,바라는 답)} 또는 None(이 길로는 안 됨)"""
    memo={}; t0=time.time()
    def f(y,b,want):
        k=key(y,b)
        if k in memo: return memo[k]
        q=ak(y,b)
        if q in 'LW': memo[k]={} if q==want else None; return memo[k]
        if time.time()-t0>tm: return {k:(y,b,want)}
        K=kids(y,b); memo[k]={k:(y,b,want)}
        if want=='W':      # 우리가 낼 차례: g 를 뺀 판에서 이기는 답을 따른다. g 자체를 내는 답도 본다
            best=None; c=[h for h in K if h!=g and ak(to[h],b+[h,g])=='L']; c.sort(key=lambda h:len(kids(to[h],b+[h])))
            if g in K:
                q=ak(to[g],b+[g])
                if q=='L': memo[k]={}; return memo[k]
                if q!='W': best={key(to[g],b+[g]):(to[g],b+[g],'L')}
            for h in c[:3]:
                r_=f(to[h],b+[h],'L')
                if r_ is not None and (best is None or len(r_)<len(best)): best=r_
                if best is not None and not best: break
            if best is None and not c: best={k:(y,b,want)}
            memo[k]=best; return best
        t_={}
        for h in K:
            if h==g:
                q=ak(to[g],b+[g])
                if q=='L': memo[k]=None; return None
                if q!='W': t_[key(to[g],b+[g])]=(to[g],b+[g],'W')
                continue
            r_=f(to[h],b+[h],'W')
            if r_ is None: memo[k]=None; return None
            t_.update(r_)
            if len(t_)>lim: break
        memo[k]=t_; return t_
    return f(y,b,want)
def keys(y,b,want,hint):
    a=np.array(cap); np.subtract.at(a,b,1); r_=[]; seen=set()
    for h in hint+GL:
        if h in seen or a[h]<=0: continue
        seen.add(h)
        if ak(y,b+[h]*int(a[h]),.06)==want: r_.append(h)
    if len(r_)<2:
        for h in range(N):
            if a[h]>0 and h not in seen and to[h]>=0 and (to[h] in hub or any(m in hub for m in src[h])) and ak(y,b+[h]*int(a[h]),.03)==want:
                r_.append(h)
                if len(r_)>=6 or dead_(): break
    return r_
mxd=[0]; tr_=[]
def solve(y,b,want,d,hint,nmz=''):
    """돌려줌: 답 또는 '?'"""
    q=ak(y,b,RA if d else LM)
    if q in 'LW' or d>=DM or dead_(): return q
    mxd[0]=max(mxd[0],d); K=keys(y,b,want,hint); st['숙제']+=1
    c=[]
    for g in K[:KM]:
        if dead_(): return '?'
        o_=walk(y,b,want,g)
        if o_ is None: st['그 열쇠로는 안 됨']+=1; continue
        if key(y,b) in o_: continue
        c.append((len(o_),g,o_))
        if len(o_)<=1: break
    c.sort(key=lambda t:t[0])
    if time.time()-T0<PT and d<=7: print('  '*d+f"{nmz}{Sy[y]} {want}?",'열쇠',' '.join(nm(h) for h in K[:9]),'| 숙제 수',[(nm(g),n) for n,g,_ in c],f'{time.time()-T0:.0f}초',flush=True)
    for n,g,o_ in c:
        ok=True
        for z,(y2,b2,w2) in sorted(o_.items(),key=lambda t:-len(t[1][1])):
            v=solve(y2,b2,w2,d+1,K,' '.join(nm(h) for h in b2[len(b):])+' → ')
            if v!=w2:
                ok=False; st['숙제 틀림' if v in 'LW' else '숙제 모름']+=1; break
        if dead_(): return '?'
        if ok:
            q=ask(y,b,RA*3,1)[0]; st['풀린 마디']+=1; st['상자 됨' if q in 'LW' else '상자 안 됨']+=1; TT[key(y,b)]=q if q in 'LW' else want; print('  '*d+'!!',nmz,Sy[y],'=',TT[key(y,b)],q,f'{time.time()-T0:.0f}초',flush=True); return TT[key(y,b)]
    return '?'
for x in [int(t) for t in NM.split(',')]:
    T0=time.time(); st.clear(); TT.clear(); mxd[0]=0; L_=[e.gi[t] for t in E_('LN','').split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); want='W' if bool(R[x])==(len(L_)%2==0) else 'L'
    v=solve(y,b,want,0,[]); print(x,'깊이',len(b)-len(pre),Sy[y],'바라는 것',want,'답',v,'되풀이 깊이',mxd[0],dict(st),f'{time.time()-T0:.0f}초',flush=True)
w.close()
