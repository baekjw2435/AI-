"""vlog.py 이름 바탕 답파일 : 논리로 푼 마디를 열쇠 말 없이 검산한다. 먼저 푼 것부터, 상대 차례는 모든 답을, 우리 차례는 이기는 답 하나를 찾는다. 계산기가 바로 답한 자리나 이미 검산한 마디에서만 멈춘다. 환경 PT PER(마디마다 초) FROM"""
import sys,pickle; A,BN,LF=sys.argv[1:4]; LM='0.1'; sys.argv=['amp3.py',A,BN,'1',LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); PT=float(os.environ.get('PT','44')); PER=float(os.environ.get('PER','8')); FR=int(os.environ.get('FROM','0')); T0=time.time(); sys.setrecursionlimit(10**5)
TT=pickle.load(open(LF,'rb')); L_=pickle.load(open(LF+'.l','rb')); ok={}; key=lambda y,b:(y,tuple(sorted(b))); claim={key(y,b):TT[key(y,b)] for y,b in L_ if key(y,b) in TT}; en={}; c=collections.Counter()
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
def eng_(y,b,l=.1):
    k=key(y,b)
    if k in ok: return ok[k]
    if k in en and en[k][0] in 'LW' or k in en and en[k][1]>=l: return en[k][0]
    q=ask(y,b,l,1)[0]; en[k]=(q,l); return q
def ver(y,b,want,dl,d=0):
    """1 확인, 0 반대로 확인, None 모름"""
    q=eng_(y,b,.1 if d<2 else .25)
    if q in 'LW': return int(q==want)
    if time.time()>dl: return None
    K=kids(y,b); r_=[(eng_(to[h],b+[h]),h) for h in K]
    if want=='W':
        if any(q=='L' for q,h in r_): return 1
        un=[h for q,h in r_ if q!='W']
        if not un: return 0
        un.sort(key=lambda h:(claim.get(key(to[h],b+[h]))!='L',len(kids(to[h],b+[h]))))
        for h in un:
            v=ver(to[h],b+[h],'L',dl,d+1)
            if v==1: return 1
            if time.time()>dl: return None
        return None
    if any(q=='L' for q,h in r_): return 0
    for q,h in r_:
        if q=='W': continue
        v=ver(to[h],b+[h],'W',dl,d+1)
        if v!=1: return v
    return 1
for i,(y,b) in enumerate(L_[FR:],FR):
    if time.time()-T0>PT: break
    w_=TT.get(key(y,b)); t0=time.time(); v=ver(y,b,w_,t0+PER); c[{1:'확인',0:'틀림!!',None:'모름'}[v]]+=1
    if v==1: ok[key(y,b)]=w_
    print(i,Sy[y],w_,'쓴 말',len(b)-len(pre),{1:'확인',0:'틀림!!',None:'모름'}[v],f'{time.time()-t0:.1f}초',flush=True)
print(dict(c)); w.close()
