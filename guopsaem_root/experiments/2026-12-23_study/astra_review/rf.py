"""아스트라의 축약 개수·유량·작은 사전을 새로 짠 코드로 대조. 아스트라 코드는 쓰지 않는다."""
import sys,random,collections,functools,itertools,time
def du(c):
    o=ord(c)-0xAC00;t=o%28;v=o//28%21;l=o//588;n=l
    if l==5: n=11 if v in(2,6,7,12,17,20) else 2 if v in(0,1,8,11,13,18) else l
    elif l==2 and v in(6,12,17,20): n=11
    return chr(0xAC00+n*588+v*28+t)
srcs=lambda c,A: [s for s in A if s==c or du(s)==c]
def maxuse(words,src,to,D,s,t):
    """words: 단어 목록, src[w]: 낼 수 있는 음절들, D: 세려는 단어 집합(모두 t로 끝남)"""
    cap=collections.defaultdict(int); adj=collections.defaultdict(set)
    def e(a,b,c): cap[a,b]+=c; adj[a].add(b); adj[b].add(a)
    for w in words:
        for x in src[w]: e(('s',x),('w',w),1)
        e(('w',w),'END' if w in D else ('s',to[w]),1)
    def aug(a):
        pr={a:None}; q=[a]
        for x in q:
            if x=='END': break
            for y in adj[x]:
                if y not in pr and cap[x,y]>0: pr[y]=x; q.append(y)
        if 'END' not in pr: return False
        y='END'
        while pr[y] is not None: x=pr[y]; cap[x,y]-=1; cap[y,x]+=1; y=x
        return True
    if not aug(('s',s)): return 0
    n=1
    while aug(('s',t)): n+=1
    return n
def reduce(W,y,verbose=0):
    A=set(W); A_s={w[-1] for w in A}|{y}
    S={w:frozenset(srcs(w[0],A_s)) for w in A}
    while True:
        n0=len(A)
        # 도달
        out=collections.defaultdict(list)
        for w in A:
            for s in S[w]: out[s].append(w)
        R={y}; q=[y]
        for s in q:
            for w in out[s]:
                if w[-1] not in R: R.add(w[-1]); q.append(w[-1])
        A={w for w in A if S[w]&R}; S={w:frozenset(S[w]&R) for w in A}
        val={}; ch=True
        while ch:
            ch=False
            for s in R:
                if s in val: continue
                o=[w for w in out[s] if w in A]
                if all(val.get(w[-1])=='W' for w in o): val[s]='L'; ch=True
                elif any(val.get(w[-1])=='L' for w in o): val[s]='W'; ch=True
        A={w for w in A if val.get(w[-1])!='W'}   # 이긴 자리로 보내는 수는 지는 수
        if y in val: return A,val[y],S
        A={w for w in A if any(s not in val for s in S[w])}
        # 전용 고리 하나 + 바깥 진입이 최대 한 번
        for z in R:
            if z==y or z in val: continue
            lo=[w for w in A if w[-1]==z and z in S[w]]
            if len(lo)!=1 or S[lo[0]]!={z}: continue
            E={w for w in A if w[-1]==z and w!=lo[0]}
            if E and maxuse(A,S,{w:w[-1] for w in A},E,y,z)<=1: A-=E
        if len(A)==n0: return A,None,{w:frozenset(S[w]) for w in A}
if __name__=='__main__':
    m=sys.argv[1]; W=open('../dict.txt').read().split()
    if m=='count':
        A,v,S=reduce(W,'면'); g=collections.Counter((S[w],w[-1]) for w in A); print('기본 면 축약:',len(A),'묶음',len(g),v,flush=True)
        t0=time.time(); to={w:w[-1] for w in A}; tot=0; ch=0; B=collections.defaultdict(set)
        for w in A: B[S[w],w[-1]].add(w)
        for (s,t),D in B.items():
            k=min(len(D),maxuse(A,S,to,D,'면',t)) if len(D)>1 else 1; tot+=k; ch+=k<len(D)
            if time.time()-t0>50: print('시간 초과'); break
        print('묶음별 최대 사용 합',tot,'줄어든 묶음',ch,flush=True)
    if m=='mong':
        H='면쟁 쟁기꾼 꾼둑 둑슨 슨몽 몽꾼 꾼둑꾼둑 둑지꽝 꽝쇄 쇄수룩 눅십 십칠첩 첩섭 섭육십 십삼현 현몽'.split()
        A,v,S=reduce([w for w in W if w not in H],'몽'); E=sorted(w for w in A if w[-1]=='몽'); print('16수 뒤 몽:',len(A),v,'몽으로 들어오는 단어',E,'맛 출구',[w for w in A if '맛' in S[w]],'셸',[w for w in A if '셸' in S[w] or w[-1]=='셸'])
        H15=H[:15]; A,v,S=reduce([w for w in W if w not in H15],'현'); print('15수 뒤 현:',len(A),v)
        D16='면긍 긍긍 긍낙 긍척 긍휼 낙면 척척 휼형 휼방지쟁 쟁쟁 형애긍 형형 형삭 삭회 회전형 회벽'.split()
        def win(y,D):
            @functools.lru_cache(None)
            def f(y,m): return any(not f(D[i][-1],m&~(1<<i)) for i in range(len(D)) if m>>i&1 and (D[i][0]==y or du(y)==D[i][0]))
            return f(y,((1<<len(D))-1)&~1)
        print('D16 긍',win('긍',D16),'D17 긍',win('긍',D16+['벽면']))
        def small(L,y='x'):
            @functools.lru_cache(None)
            def f(y,m): return any(not f(L[i][1],m&~(1<<i)) for i in range(len(L)) if m>>i&1 and L[i][0]==y)
            return f(y,(1<<len(L))-1)
        print('xx xz xb bz zr rx rb:',small('xx xz xb bz zr rx rb'.split()),'/ rb를 빼면',small('xx xz xb bz zr rx'.split()),'/ 재진입 두 번',small('xx xz xb bz zr rx zq qx'.split()))
    if m=='flow':   # 작은 판(두 출발점을 가진 단어 섞음)에서 최대 사용 횟수를 완전탐색과 대조
        rnd=random.Random(int(sys.argv[2])); end=time.time()+float(sys.argv[3]); n=bad=naive=0
        while time.time()<end:
            N=rnd.randint(3,6); L=[]
            for _ in range(rnd.randint(3,11)):
                a=rnd.randrange(N); b=rnd.randrange(N); L.append((frozenset({a,b}) if rnd.random()<.35 else frozenset({a}),rnd.randrange(N)))
            for t in {x[1] for x in L}:
                I=[i for i in range(len(L)) if L[i][1]==t]; D=set(rnd.sample(I,rnd.randint(1,len(I)))); s=rnd.randrange(N)
                @functools.lru_cache(None)
                def f(y,m): return max((f(L[i][1],m&~(1<<i))+(i in D) for i in range(len(L)) if m>>i&1 and y in L[i][0]),default=0)
                a=f(s,(1<<len(L))-1); b=maxuse(range(len(L)),{i:L[i][0] for i in range(len(L))},{i:L[i][1] for i in range(len(L))},D,s,t); n+=1; bad+=a!=b
        print('유량 대조',n,'어긋남',bad)
