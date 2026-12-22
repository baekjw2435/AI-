"""한 단어 판(첫 단어 x 하나만 남음)에서 A가 이기게 만드는 '쓰인 단어' 최소 묶음을 찾는다. 깊이 우선 충돌 탐색:
L이면 증명에 쓰인 단어(받침)가 나온다 -> A가 이기려면 받침 중 하나는 쓰여야 한다 -> 그 하나씩을 쓴 것으로 놓고 되풀이(크기 K까지)."""
from stair import *
LOG=[]
def support(L): return [int(a.split(',')[0]) for a in L.last.split(' :')[1].split() if int(a.split(',')[1])>0]
def search(L,X,K,secs,base=()):
    t=time.time(); seen=set(); wins=[]; n=0; q=[frozenset(base)]; unk=0
    for D in q:
        if D in seen or any(w<=D for w in wins): continue
        seen.add(D)
        if time.time()-t>secs: return wins,n,False,len(D),unk
        used=[w for w in FW if w not in X]; ok=True
        r=L.ask2(used+list(D),'면'); n+=1
        if r!='?': LOG.append((L.id(),'면',used+list(D),int(r=='W')))
        if r=='W': wins.append(D); continue
        if r=='?': unk+=1; continue
        if len(D)-len(base)>=K: continue
        for g in support(L):
            ws=[w for w in L.b.g[g][1] if w not in D and w not in used]
            if ws and ws[0][0]!='면': q.append(D|{ws[0]})
    return wins,n,True,K,unk
def verify(L,W):
    import cert; p=f'/tmp/claude-0/s/277957607726/scratchpad/indep/r4/cw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); r=cert.check(W,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG); os.remove(p); return r
if __name__=='__main__':
    K=int(sys.argv[1]); secs=float(sys.argv[2]); L=start(1.0,'1 5 1 1',exe='./box14')
    for c in sys.argv[3:]:
        n0=len(LOG)
        a,_,e=c.partition('+'); w,n,done,d,u=search(L,[nm(x) for x in a.split(',')],K,secs,[x for x in e.split(',') if x])
        print(c,f'(물음 {n}, {"크기 "+str(K)+"까지 전부" if done else "크기 "+str(d)+" 도중"}, 모름 {u}):',' | '.join(sorted((' '.join(sorted(s)) for s in w),key=lambda s:(s.count(' '),s)))[:1500],flush=True)
    t=time.time(); print('증명서 확인: 물음',len(LOG),'상자',*verify(L,F),'%.0f초'%(time.time()-t))
