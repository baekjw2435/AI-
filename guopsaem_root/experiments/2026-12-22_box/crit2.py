"""두 단어 판의 급소: 단어 하나를 미리 써 버리면 A 패배가 깨지는(이김 W 또는 모름 ?) 단어. 증명에 쓰인 단어만 확인하면 된다."""
from stair import *
def crit(L,X,extra=()):
    used=[w for w in FW if w not in X]+list(extra)
    if L.ask2(used,'면')!='L': return None
    todo=[g for g,(lo) in ((int(a.split(',')[0]),int(a.split(',')[1])) for a in L.last.split(' :')[1].split()) if lo>0]; bad={}
    for g in todo:
        ws=[w for w in L.b.g[g][1] if w not in used]
        if not ws or ws[0][0]=='면': continue
        r=L.ask2(used+[ws[0]],'면')
        if r!='L': bad[ws[0]]=r
    return len(todo),bad
if __name__=='__main__':
    A=[nm(c) for c in sys.argv[1].split(',')]; L=start(float(sys.argv[2]),'1 5 1 1'); t=time.time()
    for a in A: L.ask2([w for w in FW if w!=a],'면')
    for X in ([(a,) for a in A] if len(sys.argv)<5 else [])+list(itertools.combinations(A,2)):
        if len(sys.argv)>3 and sys.argv[3]!='-' and nm(sys.argv[3]) not in X: continue
        r=crit(L,X); print(','.join(map(sh,X)),r and r[0],' '.join(w+(':?' if v=='?' else '') for w,v in r[1].items()) if r else '못 풂','%.0f초'%(time.time()-t),flush=True)
