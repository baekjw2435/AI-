"""deep.py 이름 일꾼수 증명서 총초 - 바탕 : 한 자리를 나눠 가며 푼다(두 일꾼이 서로 다른 자식을 맡고, 푼 상자는 함께 쓴다).
표준입력 한 줄: "글자 쓴단어,.. | 살릴단어,.. | all|cur" """
import sys
s=open('lp/climb13.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; a,al,md=[x.strip() for x in sys.stdin.readline().split('|')]; y,us=(a.split()+[''])[:2]; us=[w for w in us.split(',') if w]; al=[w for w in al.split(',') if w]
cnt={g:len(pf.ws[g]) for g in {gi[w] for w in al if w in pf.U}}; skip=bytearray(len(pf.Y))
if cnt:
    pass # 상자는 저마다 참인 말이므로 모두 불러온다
C=Cores(pf,skip); base=[gi[w] for w in (CAND if md=='all' else pf.U) if w in gi and w not in al and w not in us]; P('시작',len(pf.Y),'막음',len(base))
out_=[[] for _ in SL]; to=[B.ix[ws[0][-1]] for ws in B.g]
for g in range(NL):
    for x in src[g]: out_[x].append(g)
class Nd: pass
def mk(y,p,par):
    n=Nd(); n.y=y; n.p=p; n.par=par; n.r=None; n.t=0; n.k=None; return n
root=mk(B.ix[y],tuple(gi[w] for w in us),None); lk=threading.Lock(); busy=set(); nask=[0]; memo={}
def settle(n):
    while n is not None and n.k is not None and n.r is None:
        if any(c.r=='L' for c in n.k): n.r='W'
        elif all(c.r=='W' for c in n.k): n.r='L'
        else: return
        P('   풀림',SL[n.y],'←',' '.join(B.g[g][0] for g in n.p[-10:]),n.r,f'물음 {nask[0]}'); n=n.par
def cost(n): # 증명수 비슷하게: (이 자리가 W임을 보이는 값, L임을 보이는 값)
    if n.r: return (0,1e9) if n.r=='W' else (1e9,0)
    if n.k is None: c=1+n.t; return c,c
    k=[cost(c) for c in n.k]; return min(x[1] for x in k),sum(x[0] for x in k)
def pick(n):
    if n.r: return None
    if n.k is None: return None if n in busy else n
    w,l=cost(n); ks=[c for c in n.k if not c.r]; ks.sort(key=lambda c:cost(c)[1]+.3*cost(c)[0]); 
    for c in ks:
        x=pick(c)
        if x: return x
    return None
def expand(n):
    u=collections.Counter(base)+collections.Counter(n.p); n.k=[]
    for g in out_[n.y]:
        if cap[g]-u[g]>0: n.k.append(mk(to[g],n.p+(g,),n))
    if not n.k: n.r='L'
def work(j):
    while root.r is None and time.time()-t0<T:
        with lk:
            n=pick(root)
            if n: busy.add(n)
        if not n: time.sleep(.05); continue
        t=2 if n.t==0 else 6 if n.t<=2 else 20; r,i=C.ask(j,n.y,base+list(n.p),t)
        with lk:
            busy.discard(n); nask[0]+=1; n.t+=t
            if r!='?': n.r=r; (P('   풀림',SL[n.y],'←',' '.join(B.g[g][0] for g in n.p[-10:]),r,f'물음 {nask[0]} 메모리 {C.mem():.1f}G') if n.t>2 else 0); settle(n.par)
            elif n.t>=8: expand(n); settle(n)
th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [x.start() for x in th]; [x.join() for x in th]
def show(n,d=0):
    if d<4: print('  '*d+(B.g[n.p[-1]][0] if n.p else '')+'→'+SL[n.y],n.r or '?',int(n.t)); [show(c,d+1) for c in (n.k or []) if c.r!='W' or d<1]
P('결과',root.r or '?','물음',nask[0]); show(root)
if root.r and len(sys.argv)>7: # 증명서: 나눠서 정해진 자리를 아래부터 다시 물어 상자로 만들고, 마지막에 뿌리(글자)를 묻는다
    RY,cn=sys.argv[7].split(':')
    def post(n):
        if n.k is None: return
        ks=n.k if n.r=='L' else [c for c in n.k if c.r=='L'][:1]
        for c in ks: post(c)
        x=team(n.y,base+list(n.p),30,t0+T+600); P('   상자',SL[n.y],x and x[0],'기대',n.r) if not x or x[0]!=n.r else 0
    post(root); x=team(B.ix[RY],base,120,t0+T+600); P('뿌리',RY,x and x[0])
    if x:
        U=[w for w in (CAND if md=='all' else pf.U) if w in gi and w not in al]; nw=build(dump(pf,(x[1],x[2])),RY,U,x[0],True); p=write(nw,cn); P('저장',cn,'상자',len(nw.Y),'막은 단어',nw.nblk,p.communicate()[0].strip())
C.stop()
