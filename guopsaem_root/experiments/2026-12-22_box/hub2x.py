"""단계마다 모르는 음절을 시간을 늘려 가며 되풀이해 푼 뒤 다음 단계로 간다.
python3 hub2x.py 단계당초 목표초 '쓴 단어' 목표음절 '름단어들' [최대 물음초]"""
from stair import *
def climb(L,U,todo,lim,tmax,tag,say=True):
    t0=time.time(); t=0.1; c={'W':0,'L':0}; tot=len(todo)
    while todo and time.time()-t0<lim:
        L.sett(t); nxt=[]
        for y in todo:
            if time.time()-t0>lim: nxt.append(y); continue
            r=L.ask2(U,y)
            if r=='?': nxt.append(y)
            else: c[r]+=1
        if len(nxt)>0.85*len(todo): t=min(t*2,tmax) if t<tmax else t
        if len(nxt)==len(todo) and t>=tmax: todo=nxt; break
        todo=nxt
    if say: print(tag,c,'모름',len(todo),'/',tot,'%.0f초'%(time.time()-t0),'규칙',L.nb,''.join(todo)[:70],flush=True)
    return todo
if __name__=='__main__':
    lim=float(sys.argv[1]); tl=float(sys.argv[2]); base=sys.argv[3].split(); tgt=sys.argv[4]; hubw=sys.argv[5].split(); tmax=float(sys.argv[6]) if len(sys.argv)>6 else 3
    X=['면벚','면사포구름']; L=start(1,'1 5 1 1'); used=[w for w in FW if w not in X]+base; S=[s for s in L.b.S if s!='면']; L.ask2(used,'면')
    for k in range(0,len(hubw)+1):
        for Y in itertools.combinations(hubw,k): climb(L,used+[w for w in hubw if w not in Y],S,lim,tmax,'남긴 단어 '+(' '.join(Y) or '없음'))
    t=time.time(); L.sett(10); r='?'
    while r=='?' and time.time()-t<tl: r=L.ask2(used,tgt)
    print('목표',' '.join(base),tgt,'→',r,'%.0f초'%(time.time()-t),L.last[L.last.index(' p '):][:40],flush=True)
