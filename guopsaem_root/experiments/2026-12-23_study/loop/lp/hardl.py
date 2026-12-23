"""어려운 답만 따라 내려간다. 지는 쪽(예측 L) 자리: 모든 답을 짧게 물어 안 풀리는 답만 남긴다. 이기는 쪽 자리: 예측 L로 가는 답을 짧게 물어 하나라도 풀리면 그 자리는 끝.
hardl.py 씨앗 총초 물음초 첫단어"""
import sys,random,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from acc import EV,NM,G,Sy,acc,W as WW
sd,T,t,w0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; R=random.Random(sd); U0=NM+G; e=EV(U0,'0'); EX={s:[w for w in WW if s in acc[w] and w not in set(U0)] for s in Sy}; t0=time.time(); C=Climb('./core','LIVE 300000;NOISE 3;SEED %d'%sd,tt=18); C.vb=0; f=open(f'lp/hardl_{sd}.jsonl','a'); val={}
def ask(us,y):
    k=(y,frozenset(us))
    if val.get(k,'?')=='?': C.L.sett(t); val[k]=C.L.ask2(U0+sorted(us),y)
    return val[k]
def reps(us,y):
    d={}
    for w in EX[y]:
        if w not in us: d.setdefault((w[-1],frozenset(acc[w])),w)
    return list(d.values())
while time.time()-t0<T:
    us=[w0]; y=w0[-1]; tr=[]; end=''
    while time.time()-t0<T:
        r=reps(us,y); hard=[]
        for w in r:
            q=ask(us+[w],w[-1])
            if q=='L': end='지는 쪽 답이 이김!! '+w; break
            if q=='?': hard.append(w)
        if end: break
        tr.append((len(us),y,len(r),len(hard),[w for w in hard][:9]))
        if not hard: end='다 풀림'; break
        w=R.choice(hard); us.append(w); y=w[-1]; v=e(us); g=[x for x in reps(us,y) if v[x[-1]]=='L']+[x for x in reps(us,y) if x[-1]==y]; g=[x for x in dict.fromkeys(g) if e(us+[x])[x[-1]]=='L']
        if not g: end='예측으로는 답 없음 '+w; break
        R.shuffle(g); g=g[:8]; q=[ask(us+[x],x[-1]) for x in g]
        if 'L' in q: val[(y,frozenset(us))]='W'; us.pop(); y=us[-1][-1]; tr.pop(); continue
        x=R.choice([a for a,b in zip(g,q) if b=='?'] or g); us.append(x); y=x[-1]
    f.write(json.dumps([us,end,tr],ensure_ascii=False)+'\n'); f.flush(); print(w0,'|',end or '시간','| 길이',len(us),'| 지는 쪽 자리마다 (답 수, 어려운 답 수)',[(a[1],a[2],a[3]) for a in tr],'|',' '.join(us),flush=True)
