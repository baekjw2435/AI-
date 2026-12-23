"""판 안에서 '면=패' 규칙이 깨지는 자리를 찾는다: 파이썬 깊이우선(예상 순서). 면이 받는 쪽 승인 자리의 수순을 적고, 그런 자리로는 더 깊이 안 들어간다(값 '?')."""
import sys,time; sys.path[:0]=['lp']; from exp import *; sys.setrecursionlimit(10000)
B=board(); Sy,ix,g,A=B; keep=['면'+x for x in sys.argv[1].split('+')]; T=float(sys.argv[2]); end=time.time()+T
K=[k for k,L in g]; N=[[w for w in L if w[0]!='면' or w in keep] for k,L in g]; c0=[len(L) for L in N]; OUT=collections.defaultdict(list); 
for i,(ss,t) in enumerate(K):
    for s in ss: OUT[s].append(i)
MY=ix['면']; LP={t:i for i,(ss,t) in enumerate(K) if ss==(t,)}; H={}; bad=collections.Counter(); badp={}; q={}
def pred(c,force):
    val=dict(force); loop=[s for s in range(len(Sy)) if s in LP and c[LP[s]]]
    for s in loop: val.setdefault(s,'W')
    ch=True
    while ch:
        ch=False
        for s in range(len(Sy)):
            if s in val: continue
            e=[K[i][1] for i in OUT[s] if c[i]]
            if any(val.get(t)=='L' for t in e): val[s]='W'; ch=True
            elif all(val.get(t)=='W' for t in e): val[s]='L'; ch=True
    return val
PC={}
def go(y,c,path):
    """'W','L','?'"""
    k=(y,tuple(c)); 
    if k in H: return H[k]
    if time.time()>end: raise TimeoutError
    e=[i for i in OUT[y] if c[i]]
    if not e: H[k]='L'; return 'L'
    S=sum(c[i] for i in OUT[MY]); v=pred(c,{MY:'L'}); 
    def o(i):
        t=K[i][1]
        if t==MY: return 0
        if t==y: return 1.5
        return {'L':1,'W':3,None:2}[v.get(t)]
    r='L'; 
    for i in sorted(e,key=o):
        t=K[i][1]; w=N[i][c[i]-1]; c[i]-=1; x=go(t,c,path+[w]); c[i]+=1
        if x=='L': r='W'; break
        if x=='?': r='?'
        if t==MY and x!='L':  # 면 규칙이 깨진 자리: 더 들어가지 않는다
            r='?'; key=(sum(c[j] for j in OUT[MY]),' '.join(sorted(N[j][c[j]-1][1:] for j in OUT[MY] if c[j]))); bad[key]+=1; badp.setdefault(key,[]).append(' '.join(path+[w])+' = 면 '+x); break
    H[k]=r; return r
t0=time.time()
try: r=go(MY,c0,[])
except TimeoutError: r='시간'
print(sys.argv[1],'면을 받은 쪽',r,'%.1f초'%(time.time()-t0),'자리',len(H),collections.Counter(H.values()),'규칙 깨짐',sum(bad.values()))
for k,L in badp.items():
    print(k,len(L)); [print('   ',x) for x in sorted(L,key=len)[:4]]
