"""어려운 나무의 크기 어림(크누스 방법): 지는 쪽 자리에서 어려운 답 하나를 고르게 뽑고 가지 수를 곱해 간다. 이기는 쪽 자리에서는 예측 L 답 가운데 다음 자리의 어려운 답 수가 가장 적은 것을 고른다(깊이 1 앞보기).
knuth.py 씨앗 총초 물음초 첫단어 판(a|k)"""
import sys,random,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from acc import EV,NM,G,Sy,acc,W as WW
sd,T,t,w0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; R=random.Random(sd); U0=NM+G+(['꾼둑꾼둑'] if sys.argv[5:]==['k'] else []); e=EV(U0,'0'); EX={s:[w for w in WW if s in acc[w] and w not in set(U0)] for s in Sy}; t0=time.time(); C=Climb('./core','LIVE 300000;NOISE 3;SEED %d'%sd,tt=18); C.vb=0; val={}; NL={}; S=[]; bad=0
def ask(us,y):
    k=(y,frozenset(us))
    if val.get(k) is None: C.L.sett(t); val[k]=C.L.ask2(U0+sorted(us),y)
    return val[k]
def reps(us,y):
    d={}
    for w in EX[y]:
        if w not in us: d.setdefault((w[-1],frozenset(acc[w])),w)
    return list(d.values())
def hard(us,y):
    """지는 쪽 자리의 어려운 답들. 이기는 답이 있으면 None"""
    k=(y,frozenset(us))
    if k in NL: return NL[k]
    h=[]
    for w in reps(us,y):
        q=ask(us+[w],w[-1])
        if q=='L': h=None; break
        if q=='?': h.append(w)
    if h==[]: val[k]='L'
    NL[k]=h; return h
while time.time()-t0<T:
    us=[w0]; y=w0[-1]; m=1.; tot=0; dep=0; end=''; path=[]
    while True:
        if time.time()-t0>T: end='시간'; break
        h=hard(us,y)
        if h is None: end='예측 틀림'; break
        tot+=m
        if not h: end='끝'; break
        m*=len(h); w=R.choice(h); u2=us+[w]; z=w[-1]; v=e(u2); g=[x for x in reps(u2,z) if x[-1]==z or v[x[-1]]=='L']; g=[x for x in g if e(u2+[x])[x[-1]]=='L']; b=None
        R.shuffle(g)
        for x in g[:8]:
            q=ask(u2+[x],x[-1])
            if q=='L': b=(0,x); break
            if q=='W': continue
            hh=hard(u2+[x],x[-1])
            if hh is None: continue
            if b is None or len(hh)<b[0]: b=(len(hh),x)
            if b[0]==0: break
        if b is None: end='답 없음'; break
        us=u2+[b[1]]; y=b[1][-1]; dep+=1; path.append(len(h))
        if b[0]==0: end='끝'; break
    if end!='시간': S.append((tot,dep,end)); print(end,'깊이',dep,'크기 %.2g'%tot,path,flush=True)
g=[s[0] for s in S]; print(w0,'물음초',t,'뽑은 수',len(S),'끝',sum(s[2]=='끝' for s in S),'평균 크기 %.3g'%(sum(g)/max(1,len(g))),'가운데 %.3g'%(sorted(g)[len(g)//2] if g else 0),'깊이 평균',sum(s[1] for s in S)/max(1,len(S)))
