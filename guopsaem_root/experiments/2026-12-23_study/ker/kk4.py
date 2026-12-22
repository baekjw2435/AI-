"""핵(kernel) 안내 풀이. python3 kk.py Pk '수순' '막을단어들;막을단어들;...;(빈칸=다 연 판)' 총초
단계마다: 짧게 풀기 → 푼 '이기는 음절'로 가는 말을 지운 작은 판(핵 판)의 값을 안내로 삼아 전체 판에서 확인(solve) → 목표가 풀리면 수순을 거슬러 올라간다."""
from ker3 import *; import cert
k,h,st,tot=sys.argv[1],sys.argv[2].split(),[x.split() for x in sys.argv[3].split(';')],float(sys.argv[4]); PRE=float(os.environ.get('PRE','15')); B0,BQ,BF=3000,100,400
L=start(1,'1 5 1 1',exe='./rep4',tt=24); S=[s for s in L.b.S if s!='면']; t=time.time(); tend=t+tot; u,s=P[k]; LOG=[]
def say(*a): print('%4.0f'%(time.time()-t),*a,flush=True)
def stage(U,tgt,easy,pre=PRE,need=None,hubs=[(F[0],2)],prev=None):
    """easy: 앞 단계에서 이미 쉽게 이긴다고 나온 음절(지울 말 정하기용). 돌려줌: 목표 결과, 이 단계의 쉬운 W 음절"""
    Z=climb(L,U,S,pre,0.4,tend); val,dele=kernel(L,U,S,Z); W1={y for y in val if val[y]=='W'}; r=L.ask2(U,tgt); say('짧게 풀기 모름',len(Z),''.join(Z)[:70],'목표',tgt,r,L.nb); W=W1|(easy-{y for y in val if val[y]=='L'}); per=1.0; Us=set(U)
    if prev is not None:   # 앞 단계 상자가 작은(쉬운) 음절부터
        sz={}
        for y in Z:
            a=L.ask2(prev,y); sz[y]=int(L.last.split('rootbox ')[1].split()[0]) if a!='?' else 9999
        Z.sort(key=lambda y:sz[y]); say('  쉬운 차례',' '.join(f'{y}{sz[y]}' for y in Z)[:500])
    while Z and time.time()<tend and (r=='?' or not need):
        dele=[w for w in F if w not in Us and (w[-1]=='면' or w[-1] in W)]; setkl(L,dele); V=list(Us|set(dele)); L.sett(0.5); pv={y:L.ask2(V,y) for y in Z}
        r=L.ask2(U,tgt)
        if r=='?': r=repq(L,U,tgt,min(per*4,40),hubs,B0,BQ,BF); say('  목표',tgt,L.lics)
        if r!='?' and need: break
        N=[]; bad=[]
        for y in Z:
            if time.time()>tend: N.append(y); continue
            a=repq(L,U,y,per,hubs,B0,BQ,BF); 
            if a=='?': N.append(y)
            elif pv[y]!=a: bad.append(y+pv[y]+a)
        nb=L.ask2(U,tgt); say('  핵 예상:',sum(v=='W' for v in pv.values()),'W',sum(v=='L' for v in pv.values()),'L',sum(v=='?' for v in pv.values()),'? | 모름',len(Z),'→',len(N),''.join(N)[:60],'| 예상과 다름',' '.join(bad),'| 목표',nb,L.nb)
        if len(N)>0.75*len(Z): per*=1.7
        Z=N; r=nb
        if L.nb-LASTGC[0]>25000: gc(U,tgt,'?'); LASTGC[0]=L.nb
        if not need and r!='?' and (len(Z)<=3 or per>2.5): break
    return r,W
def solved(U,y,r): 
    if L.ask2(U,y)!='?': LOG.append((L.id(),y,list(U),int(r=='W'))); return True
KEEP={}; LASTGC=[0]
def gc(U,tgt,r):
    L.sett(0.02); n0=L.nb
    for y in S:
        if L.ask2(U,y)!='?': KEEP[(y,frozenset(U))]=L.id()
    ids=sorted(set(KEEP.values())); L.p.stdin.write(f"-10 {len(ids)} {' '.join(map(str,ids))}\n"); L.p.stdin.flush(); l=L.p.stdout.readline(); say('상자 정리',n0,'→',l.strip())
    if r!='?' and L.ask2(U,tgt)!='?':
        p=f'./cert_stage_{k}_{os.getpid()}_{len(U)}.txt'; q=[(L.id(),tgt,list(U),int(r=='W'))]; L.dumpall(p,[q[0][0]]); say('단계 증명서 통과',p,cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,q),[w for w in U if w not in REM])
if __name__=='__main__':
    U0=REM+u+h; tgt=h[-1][-1] if h else s; easy=set(); r='?'
    for i,x in enumerate(st):
        say('== 막은 단어',' '.join(x) or '없음')
        if i:
            g=sorted({L.b.gi[w] for w in st[i-1] if w not in x}); L.p.stdin.write(f"-9 {len(g)} {' '.join(map(str,g))}\n")
        r,easy=stage(U0+x,tgt,easy,need=(i==len(st)-1),hubs=[(F[0],2)]+([(F[0],3)] if i else []),prev=U0+st[i-1] if i else None)
        gc(U0+x,tgt,r)

    say('목표',k,' '.join(h),tgt,r)
    if r!='?':
        solved(U0,tgt,r)
        for i in range(len(h)-1,-1,-1):
            V=REM+u+h[:i]; y=h[i-1][-1] if i else s; L.sett(5); a=L.ask2(V,y)
            if a=='?': a=repq(L,V,y,60,[(F[0],2)],B0,BQ,BF)
            if a=='?':
                mv=[ws[0] for (src,z),ws in ((kk,[w for w in ws if w not in V]) for kk,ws in L.b.g) if ws and L.b.ix[y] in src]; L.sett(1); say('  자식',' '.join(m+L.ask2(V+[m],m[-1]) for m in mv)[:900])
            say('거슬러',' '.join(h[:i]) or k,y,a); 
            if a!='?': solved(V,y,a)
        p=f'./cert_{k}_{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); say('증명서 통과',p,cert.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG)); say([(q[1],'LW'[q[3]],[w for w in q[2] if w not in REM]) for q in LOG])
