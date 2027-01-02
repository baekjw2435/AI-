"""hub.py 이름 초 [빌릴 상자,..] : 자리 단위 풀기의 새 틀(비동기). 환경 BASE PRE CLS W(일꾼 4) BLK(없으면 cls.py) RS(일꾼 새로 낳는 간격 초)
- 증명은 큰 계산기 M 하나만 읽고, 일꾼은 M 에서 갈라 낳는다(-70). 상자 메모리를 같이 쓰므로 일꾼이 늘어도 메모리가 거의 안 는다.
- 일꾼은 제가 새로 만든 상자만 적어 내고(-71), M 이 받아들인 뒤(-72) 새 일꾼을 낳는다. 바퀴가 없으므로 느린 자리 하나를 모두가 기다리지 않는다.
- 바탕 증명의 자리마다 아래(자식)가 다 풀리면 차례가 온다. 못 풀면 한도를 늘려 다시 묻는다.
- 한도 XL 초로도 안 풀리는 자리는 펼친다: 상대 차례면 답마다 자리를 만들고, 우리 차례면 조건이 몇 개만 어긋난 상자의 증명을 이 자리에 옮겨 그려(-73) 어긋난 상자만 다시 푼다. 펼친 자리도 같은 규칙을 따른다(되풀이).
lp/이름.hstop 이 있으면 저장하고 멈춤. 뿌리가 풀리면 lp/이름.hdone, 증명은 lp/이름R.ck"""
import faulthandler; faulthandler.register(10,all_threads=False)
import sys,os,time,subprocess,heapq,select,json,signal; import numpy as np
sys.path[:0]=['.','lp','cross']; import eng,nbase,bxf
A=sys.argv[1]; T=float(sys.argv[2]); LENT=[b for b in (sys.argv[3].split(',') if len(sys.argv)>3 else []) if b]; E=os.environ; W=int(E.get('W','4')); RS=float(E.get('RS','25')); BN=E['BASE']; t0=time.time(); L='lp/'; FD=f'/dev/shm/hub_{A}_{os.getpid()}'; os.makedirs(FD,exist_ok=True)
CLS=E['CLS']; BLK=[w for w in (E['BLK'] if 'BLK' in E else subprocess.run(['python3','lp/cls.py',CLS,BN],capture_output=True,text=True,env=E).stdout.strip()).split(',') if w]
def log(*a): s=time.strftime('%H:%M:%S',time.gmtime(time.time()+9*3600))+' '+' '.join(map(str,a)); open(f'{L}{A}.hlog','a').write(s+'\n')
o=nbase.load(f'{L}{BN}.ck'); Zo=open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')
opt="SEMI 0;LIVE 60000;"+Zo+";EXPN 0;EXW 0;LV1 12000000;"+E.get('OP','')
P=subprocess.Popen; eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); mk=lambda: eng.Eng([],E.get('CZ','./lp/coreZ69'),secs=100000,tt=6,opts=opt); e=mk(); M=e.p
SF=f'{L}{A}.hs.npz'; old=np.load(SF,allow_pickle=True) if os.path.exists(SF) else None; ld=[str(x) for x in old['lent']] if old is not None else [BN]+LENT; ld2=[b for b in [BN]+LENT if b not in ld]
allw={e.gi[w] for w in BLK}
for b in ld+ld2: allw|={e.gi[w.split('/')[0]] for l in open(f'{L}{b}.all') for w in l.split()}
def say(s): M.stdin.write(s+'\n'); M.stdin.flush()
say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}"); NB=0
def lend(b):
    global NB
    t,big=bxf.share(b); say(f'-61 {t}'); r=M.stdout.readline().split(); big or os.remove(t); assert r[0]=='R'; NB=int(r[2])
for b in ld: lend(b)
PRE=E['PRE'].split(','); pre=[e.gi[w] for w in PRE]+[g for w in BLK for g in [e.gi[w]] for _ in range(len(e.g[g]))]; av_=[len(g) for g in e.g]
for g in pre: av_[g]-=1
assert min(av_)>=0; nl_=nbase.legal(o,av_)
N0=NB; SG=[str(x) for x in old['seg']] if old is not None and 'seg' in old else [f'{A}.hd'] if old is not None else []; SGB=N0      # 저장본은 조각 여럿이다: 새 조각에는 앞 조각들을 실은 뒤에 생긴 상자만 적는다(앞 조각은 다시 쓰지 않고 메모리에 걸어 둔다)
def segload():
    """조각들을 차례로 싣고 마지막 조각의 답(상자 번호들)을 돌려준다"""
    global NB,SGB
    r=[]
    for f in SG: say(f'-72 {L}{f} {NB}'); r=M.stdout.readline().split(); assert r[0]=='R' and r[1]=='1',(f,r[:3]); NB=int(r[2])
    SGB=NB; return np.array(r[4:],dtype=np.int64)
def segnew(): i=1+max([int(f.rsplit('.hd',1)[1] or 0) for f in SG],default=0); return f'{A}.hd{i}' if SG else f'{A}.hd'
def segsize(): return sum(os.path.getsize(L+f) for f in SG)
n=o.n; VAL=np.full(n,-1,np.int8); ID=np.full(n,-1,np.int64); TR=np.zeros(n,np.float32); FL=0
live=[e.gi[w] for w in E.get('REV','').split(',') if w] or [g for g in sorted({e.gi[w.split('/')[0]] for l in open(f'{L}{BN}.all') for w in l.split()}) if g not in pre]
for g in live: say(f'-20 RVG {g}') if len(live)<40 else None
free=nbase.free(f'{L}{BN}.ck',n,live,[len(e.g[g]) for g in range(len(e.g))]); VAL[free==1]=o.r[free==1]
if old is not None:
    TR[:]=old['tr'][:n]; DX=E.get('DROPX')=='1' or 'ow' not in old; TR[:]=0 if E.get('RTR')=='1' else TR; TR[:]=np.minimum(TR,0.45) if E.get('RTR')=='5' else TR; oids=segload(); assert len(old['xs'])==len(oids)
for b in ld2: lend(b)      # 새로 빌린 상자는 저장 때 함께 적힌다
STAMP=np.zeros(n,np.int32); OWN=np.full(n,-1,np.int32); gen=0
# 부모 쪽 이음(CSR)은 바탕 증명의 것만. 펼친 자리의 이음은 XP 에
src=np.repeat(np.arange(n,dtype=np.int32),np.diff(o.ptr)); od=np.argsort(o.kn,kind='stable'); pp=src[od]; pq=np.zeros(n+1,np.int64); np.add.at(pq,o.kn+1,1); pq=np.cumsum(pq)
CN=n+int(float(E.get('XN','3e6'))); CE=len(o.kn)+4*(CN-n); n0=n; ne=len(o.kn)
ZG=[int(v) for v in np.random.default_rng(7).integers(1,1<<61,len(e.g))]; HK={}; HX={}
def hof(x):      # 쓴 묶음의 모음을 나타내는 수(순서와 상관없다)
    st=[]; h=0; y=x
    while y not in HK and PAR[y]>=0: st.append(y); y=int(PAR[y])
    h=HK.get(y,0)
    for z in reversed(st):
        h=(h+ZG[int(PG[z])])&((1<<62)-1)
        if z>=n0: HK[z]=h
    return h
def gr(a,c,f=0): z=np.full(c,f,a.dtype) if f else np.zeros(c,a.dtype); z[:len(a)]=a; return z
VAL,ID,OWN=(gr(a,CN,-1) for a in (VAL,ID,OWN)); TR,STAMP=(gr(a,CN) for a in (TR,STAMP)); YY,RR,PAR,PG=(gr(a.astype(np.int32),CN) for a in (o.y,o.r,o.par,o.pg)); KS=gr(o.ptr[:-1].astype(np.int32),CN); KL=gr(np.diff(o.ptr).astype(np.int32),CN); KN=gr(o.kn.astype(np.int32),CE); LV=np.zeros(CN,np.int8); NEED=np.zeros(CN,np.int32); BORN=np.zeros(CN,np.int32); SPL=np.zeros(CN,np.int16); ED=np.zeros(CN,np.int16); OV=np.zeros(CN,np.int8); ORC=np.zeros(CN,np.int16); OW=np.zeros(CN,np.int8)
TP=np.zeros(CN,np.int32); TP[o.topo[o.topo>=0]]=np.arange((o.topo>=0).sum(),dtype=np.int32); XP={}; root=int(o.root)
if old is not None and 'xy' in old and not DX:
    m=len(old['xy']); n=n0+m; k2=old['kn2']; KN[ne:ne+len(k2)]=k2; ne+=len(k2)
    for a,q in ((YY,'xy'),(RR,'xr'),(PAR,'xpar'),(PG,'xpg'),(TP,'xtp'),(ED,'xed'),(TR,'xtr')): a[n0:n]=old[q]
    KS[:n0][old['ox']]=old['oks']; KL[:n0][old['ox']]=old['okl']; OV[old['ox']]=1; KS[n0:n]=old['xks']; KL[n0:n]=old['xkl']; SPL[old['sx']]=old['sv']; OW[old['ow']]=1
    sol_=set(old['xs'].tolist()); sp_=set(old['sx'].tolist()); mg_=0; cn_={}
    for x in range(n0,n):
        k=(hof(x),int(YY[x])); z=HX.get(k); sc=2 if x in sol_ else 1 if x in sp_ else 0
        if z is None or sc>cn_[k]: HX[k]=x; cn_[k]=sc
    for j in range(ne-len(k2),ne):
        z=int(KN[j])
        if z>=n0:
            w=HX[hof(z),int(YY[z])]
            if w!=z: KN[j]=w; mg_+=1
    print('하나로 묶은 이음',mg_,'/',len(k2),flush=True)
    for x in list(old['ox'])+list(range(n0,n)):
        for z in KN[KS[x]:KS[x]+KL[x]].tolist(): XP.setdefault(z,[]).append(int(x))
if old is not None:
    xs=old['xs']; q_=xs<n; VAL[xs[q_]]=old['vs'][q_]; ID[xs[q_]]=oids[q_]
def relive():
    LV[:n]=0; r=root
    if VAL[r]>=0: return
    fr=np.array([r]); LV[r]=1
    while len(fr):
        l=KL[fr]; fr=fr[l>0]; l=l[l>0]
        if not len(fr): break
        st=np.repeat(KS[fr]-np.concatenate([[0],np.cumsum(l)[:-1]]),l); k=np.unique(KN[st+np.arange(l.sum())]); k=k[(LV[k]==0)&(VAL[k]<0)]; LV[k]=1; fr=k
def kidsof(fr):
    l=KL[fr]; fr=fr[l>0]; l=l[l>0]
    return np.unique(KN[np.repeat(KS[fr]-np.concatenate([[0],np.cumsum(l)[:-1]]),l)+np.arange(l.sum())]) if len(fr) else fr
def needall():
    global ORC
    l=KL[:n]; c=np.concatenate([[0],np.cumsum((VAL[KN[:ne]]<0).astype(np.int64))]); NEED[:n]=c[KS[:n]+l]-c[KS[:n]]
    for x in np.nonzero(SPL[:n])[0].tolist():
        q=VAL[KN[KS[x]:KS[x]+KL[x]]]; u=int((q<0).sum()); ORC[x]=0
        if (q==0).any() or not u: NEED[x]=0
        elif OW[x]: NEED[x]=1; ORC[x]=u
relive(); needall()
def mv_(a): return memoryview(a).cast('B').cast({'i1':'b','i2':'h','i4':'i','i8':'q','f4':'f'}[a.dtype.str[1:]])
val,ident,tr,stamp,own,need,lv,ks,kl,kn,pq_,pp_,tp,par,pg,oy,orr,born,spl,ed,ov,orc,ow=map(mv_,(VAL,ID,TR,STAMP,OWN,NEED,LV,KS,KL,KN,pq,pp,TP,PAR,PG,YY,RR,BORN,SPL,ED,OV,ORC,OW))
def parents(x):
    if x<n0:
        for j in range(pq_[x],pq_[x+1]):
            p=pp_[j]
            if not ov[p]: yield p
    if x in XP: yield from XP[x]
TI=[float(x) for x in E.get('TI','0.004,0.02,0.1,0.5,2.5,12,60,300').split(',')]; nt=len(TI)
def tier(x):
    t=tr[x]*1.01; i=0
    while i<nt and TI[i]<=t: i+=1
    return i
RK={}
def path(x):
    r=[]
    while par[x]>=0: r.append(pg[x]); x=par[x]
    return r
def rank(x,i):      # 긴 물음은 글자마다 하나씩 돌아가며 한다(닮은 자리는 하나가 풀리면 함께 풀리므로)
    if i<4: return tp[x]
    k=(oy[x],orr[x],i); RK[k]=RK.get(k,0)+1; return RK[k]
Q=[]      # (층, 차례, 자리) 아래가 다 풀린 자리
X0=float(E.get('X0','2.4')); X1=float(E.get('X1','0.06')); I0=next(i for i,t in enumerate(TI) if t>=0.4); busyx=set(); pn={}; PQ=[]; MS={}; YS={}; RT=set(); UA=set(old['ua'].tolist()) if old is not None and 'ua' in old else set(); PNW=int(E.get('PNW','2')); nx_=[0,0,1.0]      # 증명수 탐색: 뿌리(어려운 바탕 자리)마다 나무를 펼친다
for g_,y_,r_ in zip(o.kg[o.ptr[:-1][np.diff(o.ptr)>0]].tolist(),o.y[np.diff(o.ptr)>0].tolist(),o.r[np.diff(o.ptr)>0].tolist()):
    if r_==1: a=MS.setdefault(g_,[0,0]); a[0]+=1; a=YS.setdefault(y_,[0,0]); a[0]+=1
_yt={y:a[0] for y,a in YS.items()}; YS={}      # 바탕 증명에서 그 글자에 그 수를 쓴 비율을 첫 짐작으로
def prior(g):
    y=e.ix.get(e.g[g][0][0],-1); t=_yt.get(y,0); return 2*MS[g][0]/t if g in MS and t else 0.0
MS={g:[4*min(1.0,prior(g)),4.0] for g in MS}
nt_=[0,0]; NM={}; NU=E.get('NU','1')=='1'      # 비슷한 상자와의 어긋남: 자리 -> (어긋남, {수: 어긋남})
PNV=dict(zip(old['pvk'].tolist(),old['pvv'].tolist())) if old is not None and 'pvk' in old else {}; PV0=float(E.get('PV0','3')); PNU=E.get('PNU','1')=='1'; PC0=float(E.get('PC0','0.1')); HW=float(E.get('HW','1')); PW=float(E.get('PW','0.15'))      # 안쪽 탐색이 못 풀고 남긴 증명수
HF={int(a):tuple(b) for a,b in zip(old['hfk'],old['hfv'].tolist())} if old is not None and 'hfk' in old and not DX else {}      # 갈래마다 잰 것: 안쪽 증명수, 원하는 답까지 거리, 반대 답까지 거리
import math
ZE=[[2.6,-2.1,-1.4,0.2]+[0.0]*256,[-0.2,0.35,-0.2,-0.6]+[0.0]*256,[2.8,-1.2,-1.0,0.13]+[0.0]*256,[-1.6,1.25,-0.06,-0.9]+[0.0]*256]
ZT=None; KT=float(E.get('KT','1')); ZK=float(E.get('ZK','1.5')); ZS=float(E.get('ZS','1'))      # 고른 갈래는 운 좋게 싸 보인 것이 섞여 예측보다 덜 맞는다(60%로 본 것이 짧은 물음에서는 25%). 그만큼 낮추고 가파르게 한다
def zcl():      # 식을 다시 맞춘 것이 있으면 읽는다(calfit.py)
    global ZE,ZT
    if os.path.exists(f'{L}{A}.ze.npy'): ZE=np.load(f'{L}{A}.ze.npy').tolist()
    if os.path.exists(f'{L}{A}.zt.npy'): ZT=np.load(f'{L}{A}.zt.npy').tolist()
def fit_(): return subprocess.Popen([sys.executable,'lp/calfit.py',A]+E.get('CALX','gr1' if A!='gr1' else '').split(),stdout=open(f'{L}{A}.zco','w'),stderr=subprocess.STDOUT)
fit_().wait(); zcl()
def eff_(r_,a,w,o_,y_=0):      # (짐 값, 이김 값): 다음 물음에 그 답으로 풀릴 확률의 -ln
    a=math.log1p(min(a,1e3)); f1=FAR*max(0,min(w,30)-6); f2=FAR*max(0,min(o_,30)-6); w=min(w,6.0); o_=min(o_,6.0); q=[]      # 거리 6 이 넘는 갈래는 바라는 답으로 풀린 적이 없다(5300개 가운데 0)
    for c in ZE[2*r_:2*r_+2]: z=c[0]+c[1]*a+c[2]*w+c[3]*o_+c[4+y_]; q.append(min(ZM,math.log1p(math.exp(-z)) if z>-30 else ZM))
    q[0]+=f1; q[1]+=f2; return (q[1],q[0]) if r_ else (q[0],q[1])
def cost_(r_,a,w,o_,y_=0):      # 위의 값에 "실제 답이 그쪽일 확률"의 -ln 을 더한다
    p,q=eff_(r_,a,w,o_,y_)
    if ZT is None: return p,q
    c=ZT[r_]; z=c[0]+c[1]*math.log1p(min(a,1e3))+c[2]*min(w,6)+c[3]*max(0,min(w,30)-6)+c[4]*min(o_,6)+c[5]*max(0,min(o_,30)-6)+c[6+y_]; z=max(-12.0,min(12.0,ZK*(z-ZS))); t=KT*math.log1p(math.exp(-z)); f=KT*math.log1p(math.exp(z))      # t: 주장이 맞다고 볼 때, f: 반대일 때
    return (p+f,q+t) if r_ else (p+t,q+f)
ZM=float(E.get('ZM','12')); FAR=float(E.get('FAR','0.6')); PNV={x:cost_(orr[x],*v[:3],oy[x]) for x,v in HF.items() if val[x]<0}; pL={}; pW={}      # 자리마다 짐을 보이는 데 드는 값, 이김을 보이는 데 드는 값
# 바탕 길잡이: 되살린 말을 아직 쓰지 않은 새 자리를, 그 말을 막은 바탕판에 비춰 본다(M 의 -78, 가진 상자로 덮이는지만 본다). HB[x] = 바탕의 승패(모르면 -1, 볼 수 없으면 -2). 답은 정하지 않고 순서만 정한다
HINT=int(E.get('HINT','1')); HB={}; HBC=float(E.get('HBC','25')); HBL=[float(t) for t in E.get('HBL','0.3,1,3').split(',')]; KHB=[round(0.61+0.01*i,2) for i in range(len(HBL))]; HBG=set(live); HBX=[g for g in live for _ in e.g[g]]; hbp=[0,0.0,0.0]; hbs={}; hbq=[[0,0,0.0] for _ in HBL]
def leaf2(x):      # (짐 값, 이김 값). 다음 물음에 이미 실패한 갈래는 나눠야 하므로 조금 더 비싸다. 바탕에서 반대로 나온 답은 훨씬 비싸게 본다
    if x in PNV: a,b=PNV[x]; c=PC0+(0.5 if tr[x]>=X1*0.98 else 0); a+=c; b+=c
    elif orr[x]: a,b=PC0+3.0,PC0+1.3
    else: a,b=PC0+1.3,PC0+3.0
    h=HB.get(x,-1); return (a,b+HBC) if h==0 else (a+HBC,b) if h==1 else (a,b)
def hbpush(x):
    i=next((i for i,t in enumerate(HBL) if t>tr[x]*1.01),None)
    if i is not None: heapq.heappush(Q,(KHB[i],tp[x],x))
def hints():
    t_=time.time(); b=[]; x=max(hbp[0],n0)
    while x<n and len(b)<300:
        if val[x]<0 and lv[x] and not spl[x] and x not in HB:
            q=path(x)
            if HBG.isdisjoint(q): b.append((x,q))
            else: HB[x]=-2
        x+=1
    hbp[0]=x
    if x>=n and t_-hbp[1]>60: hbp[0]=n0; hbp[1]=t_      # 나중에 산 자리가 된 것까지 다시 훑는다
    if not b: return
    say(f"-78 {len(b)} "+' '.join(f"{oy[x]} {len(pre)+len(q)+len(HBX)} {' '.join(map(str,pre+q+HBX))}" for x,q in b)); r=M.stdout.readline().split(); assert r[0]=='C' and len(r[1])==len(b),r[:1]
    for (x,_),c in zip(b,r[1]):
        h=HB[x]=-1 if c=='?' else int(c); k_='모름' if h<0 else '맞음' if h==orr[x] else '반대'; hbs[k_]=hbs.get(k_,0)+1
        if h>=0:
            upd(x)
            if h==orr[x]: hbpush(x)
    hbp[2]+=time.time()-t_
def leafpn(x): a=leaf2(x); pL[x],pW[x]=a; return min(a)
DOM={}; LSZ={}; NRT=set(); ldm=[0.0]; SZM=float(E.get('SZM','40')); RTT={}; CLT=float(E.get('CLT','900')); fixd=[0]; UPN=int(float(E.get('UPN','3500'))); UPF=int(E.get('UPF','150')); UPOK=[0,0]
def mid(x): return spl[x] or UPOK[0] and x<n0 and need[x]>0      # 아래 답들로 값을 셈하는 자리
def upd(x0,up=True):      # 받는 쪽이 이기려면 지는 답 하나, 지려면 모든 답이 이김이어야 한다
    st_=[x0]
    while st_:
        x=st_.pop()
        if val[x]>=0: a=b=0.0
        elif spl[x]:
            q=[z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0] if need[x] else ()
            if need[x] and (not q or any(val[kn[j]]==0 for j in range(ks[x],ks[x]+kl[x]))): need[x]=0; orc[x]=0; q=(); heapq.heappush(Q,(-2,tp[x],x))      # 아래로 답이 정해졌는데 셈이 어긋나 남아 있던 자리
            if q: a=sum(pW.get(z,1.5) for z in q); b=min(pL.get(z,1.5) for z in q)
            else: a=b=0.02
        elif UPOK[0] and x<n0 and need[x]>0:      # 바탕의 중간 자리: 바탕에 있는 답들만 안다
            q=[z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0]; a=sum(pW.get(z,1.5) for z in q)+(3 if orr[x] else 0); b=min(pL.get(z,1.5) for z in q) if q else 0.02
        else: a,b=leaf2(x)
        w=(pL.get(x),pW.get(x)); pL[x]=a; pW[x]=b; pn[x]=v=min(a,b)
        if x<n0 and val[x]<0 and x in RT: heapq.heappush(PQ,(v-LSZ.get(x,0.),x))
        if not up or w[0] is not None and abs(w[0]-a)<1e-9 and abs(w[1]-b)<1e-9: continue
        if x<n0 and not UPOK[0]: st_.extend({p for p in parents(x) if lv[p] and val[p]<0 and spl[p]}); continue      # 나눈 위 자리까지만 올린다
        if x<n0: st_.extend({p for p in parents(x) if lv[p] and val[p]<0 and mid(p)}); continue
        st_.extend(set(XP.get(x,()))or(par[x],))
def note(x,ok):
    a=MS.setdefault(pg[x],[0.4,4]) if orr[x]==0 else YS.setdefault(oy[x],[2,4]); a[0]=a[0]*0.98+ok; a[1]=a[1]*0.98+1
def root_(x):
    if x in RT: return
    RT.add(x); upd(x)
    for p in list(parents(x)):      # 위 자리는 다른 수로 풀릴 수도 있다
        if 0 and val[p]<0 and lv[p] and p not in UA: UA.add(p); heapq.heappush(Q,(I0+1.5,tp[p],p))
def desc(x,g=None):      # g: 보이려는 답(1 이김, 0 짐). 없으면 싼 쪽
    if val[x]>=0 or x in busyx: return None
    if not mid(x): return x if x>=n0 or x in RT or tr[x]>=0.4 else None      # 바탕 자리는 제 차례의 물음이 끝난 것만
    if need[x]==0: return None
    if g is None: g=int(pW.get(x,1.5)<=pL.get(x,1.5))
    P_=pL if g else pW; q=sorted((P_.get(z,1.5),z) for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0)
    if not q: return None
    if g:
        m=None
        for v,z in q:
            if spl[z] and need[z]==0: continue      # 정해졌는데 굳지 않은 자리에 걸려 다른 답까지 못 보는 일이 없게 한다
            if m is None: m=v
            if v>4*m+0.2: break
            r=desc(z,0)
            if r is not None: return r
        return None
    for v,z in reversed(q):
        r=desc(z,1)
        if r is not None: return r
    return None
lwy=[0]
def why():
    if time.time()-lwy[0]<20: return
    lwy[0]=time.time(); c={}; a=sorted(((pn[x],x) for x in RT if val[x]<0 and lv[x]))[:4000]
    def go(x,d,sh,g=None):
        if val[x]>=0: return 'v'
        if x in busyx: return 'busy'
        if not mid(x): return 'leaf'
        if need[x]==0: return f'need0(tr{tr[x]:.2f})'
        q=[z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0]
        if not q: return f'nokid(ow{ow[x]},need{need[x]},orc{orc[x]})'
        if d>60: return 'deep'
        g=int(pW.get(x,1.5)<=pL.get(x,1.5)) if g is None else g; r=[go(z,d+1,sh,1-g) for z in (sorted(q,key=lambda z:pL.get(z,1.5))[:1] if g else q)]; return 'leaf' if 'leaf' in r else r[0]
    for v,x in a: k=go(x,0,0); c[k]=c.get(k,0)+1
    log('  막힘 살핌',c,'PQ',len(PQ),'Q',len(Q),'미룸',len(deferred),'바쁨',len(busyx),'일꾼',[(len(k.out),len(k.H),len(k.new),k.gen==gen) for k in kids])
GRP=E.get('GRP','1')=='1'; ACT={}
def leaves(x):
    s=[x]; sn=set()
    while s and len(sn)<1500:
        y=s.pop()
        if val[y]>=0 or y in sn or y<n0 and not spl[y]: continue
        sn.add(y)
        if spl[y]: s+=[z for z in (kn[j] for j in range(ks[y],ks[y]+kl[y]))]
        else: yield y
AGo=set(); AGr=[0,0,150]
def again(x):      # 뿌리 하나가 풀리면 같은 무리의 나머지에 바로 대 본다. 갈래는 뿌리마다 AGr[2] 개까지만(성공률을 보고 늘리고 줄인다)
    if AGr[0]>=2000: AGr[2]=min(1500,AGr[2]*2) if AGr[1]>0.03*AGr[0] else max(10,AGr[2]//2) if AGr[1]<0.01*AGr[0] else AGr[2]; log('  닮은 뿌리의 갈래: 푼 것/물은 것',AGr[1],AGr[0],'뿌리마다',AGr[2]); AGr[:2]=[0,0]
    for y in [y for y in RT if oy[y]==oy[x]][:12]:
        if y!=x and oy[y]==oy[x] and orr[y]==orr[x] and val[y]<0 and lv[y]:
            heapq.heappush(Q,(I0+1.5,tp[y],y))
            if spl[y]:
                q=[z for z in leaves(y) if z not in busyx and z not in AGo]; q=rnd.sample(q,AGr[2]) if len(q)>AGr[2] else q; AGo.update(q); [heapq.heappush(Q,(-1,tp[z],z)) for z in q]
    ACT.pop((oy[x],orr[x]),None)
PK2=[0,0,{},time.time()]
FOC=E.get('FOC','1')=='1'; FMX=int(E.get('FMX','700')); FLV=[float(t) for t in E.get('FLV','0.5,2').split(',')]; KFO=[round(0.65+0.01*i,2) for i in range(len(FLV))]; fo=dict(x=-1,s=set(),b=[],t=0.0,t0=0.0,n=0,e=0,st=[[0,0,0.0] for _ in FLV],done=[])
def under(x,cap=10**9):
    s=[x]; sn={x}
    while s and len(sn)<cap:
        y=s.pop()
        for j in range(ks[y],ks[y]+kl[y]):
            z=kn[j]
            if val[z]<0 and z not in sn: sn.add(z); s.append(z)
    return sn
FTM=float(E.get('FTM','180')); fcd={}; crn=[0,0,0.0]
def crits():
    """길목: 바탕의 답만 따라갈 때 뿌리를 풀려면 꼭 뚫어야 하는 자리. 우리 차례는 바탕의 답 하나(걸린 길목이 가장 적은 것), 상대 차례는 모두. 더 내려갈 바탕 자식이 없는 자리가 길목이다"""
    ny=e.ix.get('뉘',-1); w={}; st=[(root,0)]
    def ch(x): return [z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0 and z<n0]
    while st:
        x,f=st.pop()
        if x in w and not f: continue
        k=() if oy[x]==ny and orr[x]==1 else ch(x)
        if not k: w[x]=1; continue
        if not f:
            w[x]=1; st.append((x,1)); st.extend((z,0) for z in k if z not in w); continue
        w[x]=min(w[z] for z in k) if orr[x] else min(10**9,sum(w[z] for z in k))
    c=set(); sn={root}; s=[root]
    while s:
        x=s.pop(); k=() if oy[x]==ny and orr[x]==1 else ch(x)
        if not k: c.add(x); continue
        for z in ([min(k,key=lambda z:w[z])] if orr[x] else k):
            if z not in sn: sn.add(z); s.append(z)
    crn[:]=[len(c),sum(oy[x]==ny for x in c),time.time()]; return c
def unit(c):      # 길목에서 위로, 외길인 동안 올라간다(쟁첩처럼 길목을 피하는 답까지 함께 보려고)
    x=c
    while True:
        q=[p for p in parents(x) if p<n0 and val[p]<0 and lv[p]]
        if len(q)!=1 or q[0]==root or len(under(q[0],FMX+1))>FMX: return x
        x=q[0]
def focus():
    """한 곳 모으기: 맨 위에서 내려가며, 상대 차례에서는 남은 자리가 가장 적은 답을, 우리 차례에서는 바탕의 답(없으면 가장 싼 답)을 따라가 FMX 자리 이하인 곳을 고른다. 그 아래의 일만 먼저 한다.
    증명은 상대의 답을 모두 막아야 끝나므로 순서는 자유다. 작은 가지부터 끝내면 그 상자를 다른 가지가 빌려 쓰고, 길목 하나에 드는 값도 잴 수 있다"""
    nw=time.time()
    if nw-fo['t']<4: return
    fo['t']=nw; x=fo['x']
    if not FOC or not os.path.exists(f'{L}{A}.foc'):
        if fo['s']: fo.update(x=-1,s=set(),b=[]); busyf.clear()
        if nw-crn[2]>300: c=crits(); q=sorted(pn.get(z,9.) for z in c); log('  길목',crn[0],'(뉘',str(crn[1])+')','싼 길목의 값',[round(v,2) for v in q[:8]],'가운데',round(q[len(q)//2],2) if q else '')
        return
    if x>=0 and val[x]<0 and lv[x] and nw-fo['t0']>FTM*2**fcd.get(x,0): fcd[x]=fcd.get(x,0)+1; log('  모은 곳을 넘김',' '.join(e.g[g][0] for g in path(x))[-60:],f"{nw-fo['t0']:.0f}초",'값',round(pn.get(x,-1),2)); x=-1
    if x>=0 and (val[x]>=0 or not lv[x]):
        log('  !! 모은 곳이 '+(f'풀림 {"LW"[val[x]]}' if val[x]>=0 else '필요 없어짐'),' '.join(e.g[g][0] for g in path(x)),f"{nw-fo['t0']:.0f}초",'고른 수',fo['n']); fo['done'].append(x); x=-1
    if x<0:
        c=crits(); u={unit(z) for z in c}
        if not u: return
        x=min(u,key=lambda z:(fcd.get(z,0),pn.get(z,9.)+.004*len(under(z,FMX+1)))); fo['u']=len(u)
        fo.update(x=x,t0=nw,n=0,e=0,st=[[0,0,0.0] for _ in FLV]); log('  길목',crn[0],'(뉘',str(crn[1])+')','묶음',fo['u'],'넘긴 곳',len(fcd),'한 곳 모으기: 고른 곳',' '.join(e.g[g][0] for g in path(x)))
    f=fo['s']=under(x); fo['b']=[z for z in f if z<n0]
    for i,t in enumerate(FLV):      # 잎을 짧은 시간부터 차례로 올려 묻는다
        c=[z for z in f if val[z]<0 and not mid(z) and z not in busyx and z not in busyf and tr[z]<t*0.99]
        if not c: continue
        c.sort(key=lambda z:pn.get(z,9.))
        for z in c[:max(0,24-len(busyf))]: busyf[z]=i; heapq.heappush(Q,(KFO[i],pn.get(z,9.),z))
        break
    for z in [z for z in busyf if val[z]>=0 or not lv[z] or tr[z]>=FLV[busyf[z]]*0.99 or z not in f]: busyf.pop(z,None)
    if nw-fo.get('l',0)>60:
        fo['l']=nw; lf=[z for z in f if not mid(z)]; log('  한 곳 모으기:',' '.join(e.g[g][0] for g in path(x))[-60:],'산 자리',len(f),'바탕',len(fo['b']),'잎',len(lf),'고른 수',fo['n'],'빈손',fo['e'],'잎 물은 것·푼 것·초',*(f'{t:g}:{a}/{b}/{c:.0f}' for t,(a,b,c) in zip(FLV,fo['st'])),'값',round(pn.get(x,-1),2),f"{nw-fo['t0']:.0f}초",'끝낸 곳',len(fo['done']))
busyf={}
def dead(x,g=None):      # desc 가 빈손으로 돌아온 까닭
    for _ in range(80):
        if val[x]>=0: return '풀림'
        if x in busyx: return '바쁨'
        if not mid(x): return '새 잎' if x>=n0 else '바탕 잎(뿌리)' if x in RT else f'바탕 잎(뿌리 아님, 물은 {tr[x]:.1f}초)'
        if need[x]==0: return f'정해졌는데 안 굳음'
        g=int(pW.get(x,1.5)<=pL.get(x,1.5)) if g is None else g; P_=pL if g else pW; q=sorted((P_.get(z,1.5),z) for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0)
        if not q: return '산 자식 없음'
        x=q[0 if g else -1][1]; g=1-g
    return '깊음'
def pick():
    """먼저 닮은 무리마다 하나씩만 본다. 무리의 대표가 길이 막혀 있으면 그 무리가 통째로 서 버리므로, 빈손이면 무리 규칙 없이 한 번 더 본다"""
    if fo['s']:
        for x in sorted((x for x in fo['b'] if val[x]<0 and lv[x] and need[x]>0),key=lambda x:pn.get(x,9.)):
            r=desc(x)
            if r is not None: fo['n']+=1; return r
        fo['e']+=1
    r=pick_(GRP)
    if r is None and GRP and RT:
        for a in {a for a in ACT.values() if a is not None and val[a]<0 and lv[a] and a in RT}: w=dead(a); PK2[2][w]=PK2[2].get(w,0)+1
        ACT.clear(); r=pick_(False); PK2[r is None]+=1
        if time.time()-PK2[3]>60: PK2[3]=time.time(); log('  무리 규칙 없이 다시 고름: 찾은 것',PK2[0],'못 찾은 것',PK2[1],'대표가 막힌 까닭',dict(sorted(PK2[2].items(),key=lambda t:-t[1])[:6])); PK2[2].clear()
    return r
def pick_(GRP):
    keep=[]; r=None; seen=set()
    while PQ and len(keep)<3000:
        v,x=heapq.heappop(PQ)
        if x in seen or val[x]>=0 or x not in RT or pn.get(x,1e9)-LSZ.get(x,0.)!=v: continue
        seen.add(x); keep.append((v,x))
        if not lv[x]: keep.pop(); continue
        if GRP:      # 닮은 뿌리(받은 글자와 승패가 같음)는 한 번에 하나만 푼다
            g=(oy[x],orr[x]); a=ACT.get(g)
            if a is not None and a!=x and val[a]<0 and lv[a] and a in RT and pn.get(a,9)<=1.5*pn[x]+0.5: continue      # 훨씬 싼 뿌리가 있으면 그쪽으로 옮긴다
            ACT[g]=x
        r=desc(x)
        if r is not None: break
    for q in keep: heapq.heappush(PQ,q)
    return r
EV=[]; mrg=[0,0]; CAL=[]; M0=float(E.get('M0','0.012'))      # 갈래를 재는 시간
nosp=[0]
def split(x):
    """자리 하나를 모든 다음 수로 나눈다"""
    global nexp
    u=pre+path(x); c={}
    for g in u: c[g]=c.get(g,0)+1
    y=e.S[oy[x]]; gs=[g for g in OUT.get(y,()) if c.get(g,0)<len(e.g[g])]
    if not gs:
        tr[x]=max(tr[x],0.1); nosp[0]+=1
        if nosp[0]%200==1: log('  낼 단어가 없어 못 나눈 자리',nosp[0],x,x<n0,oy[x],orr[x],round(tr[x],2))
        return False
    h0=hof(x); zs=[]; be={int(o.kg[j]):kn[j] for j in range(ks[x],ks[x]+kl[x]) if val[kn[j]]<0} if x<n0 and not ov[x] else {}
    for g in gs:
        if g in be: zs.append(be[g]); continue      # 바탕에 있던 답은 그 자리를 그대로 쓴다
        k=((h0+ZG[g])&((1<<62)-1),e.ix[e.g[g][0][-1]]); z=HX.get(k); mrg[1]+=1
        if z is None:
            z=node(k[1],1-orr[x],x,g,x); HX[k]=z; HK[z]=k[0]; born[z]=0; pn[z]=leafpn(z); heapq.heappush(Q,(-1,tp[z],z))
        else:
            mrg[0]+=1; z in pL or pn.__setitem__(z,leafpn(z)); s_=[z]
            while s_:
                y_=s_.pop()
                if val[y_]>=0 or lv[y_] and y_!=z: continue
                if lv[y_] and y_==z: break
                lv[y_]=1
                if spl[y_]: s_+=[kn[j] for j in range(ks[y_],ks[y_]+kl[y_])]
                elif y_ not in busyx: heapq.heappush(Q,(-1,tp[y_],y_))
        zs.append(z)
    if x<n0: ov[x]=1
    newkids(x,zs); spl[x]=1; nexp+=1
    u_=sum(val[z]<0 for z in zs); dn=any(val[z]==0 for z in zs) or not u_
    if orr[x]: ow[x]=1; orc[x]=u_; need[x]=1
    if dn: need[x]=0; orc[x]=0; heapq.heappush(Q,(-2,tp[x],x))
    upd(x); return True
fxk=[0,0,0]
def exact(x,g,h0):      # x 에서 g 를 낸 뒤의 판(쓴 단어까지 그대로)인 자리. 없으면 만든다
    k=((h0+ZG[g])&((1<<62)-1),e.ix[e.g[g][0][-1]]); z=HX.get(k)
    if z is None:
        z=node(k[1],1-orr[x],x,g,x); HX[k]=z; HK[z]=k[0]; born[z]=0; pn[z]=leafpn(z); heapq.heappush(Q,(-1,tp[z],z)); return z
    z in pL or pn.__setitem__(z,leafpn(z)); s_=[z]
    while s_:
        y_=s_.pop()
        if val[y_]>=0 or lv[y_]: continue
        lv[y_]=1
        if spl[y_]: s_+=[kn[j] for j in range(ks[y_],ks[y_]+kl[y_])]
        elif y_ not in busyx: heapq.heappush(Q,(-1,tp[y_],y_))
    return z
def fixkids(xs):
    """나눈 바탕 자리는 바탕의 자식 자리를 그대로 빌려 쓴다. 그런데 바탕 증명은 쓴 단어가 조금 다른 판들이 한 자식을 함께 쓰므로, 그 자식이 풀려도 이 판에서는 그 상자가 통하지 않을 수 있다.
    그러면 아래가 다 풀렸는데 굳지 않는 자리가 되어 탐색이 멈춘다. 빌려 쓴 풀린 자식마다 이 판의 다음 자리를 상자로 확인해서, 통하지 않으면 꼭 맞는 새 자리로 바꾼다"""
    b=[]
    for x in xs:
        if x>=n0 or not spl[x] or val[x]>=0: continue
        gk={}; [gk.setdefault(int(o.kn[j]),[]).append(int(o.kg[j])) for j in range(int(o.ptr[x]),int(o.ptr[x+1]))]; u=pre+path(x)      # 한 자식으로 가는 단어가 둘 이상일 수 있다
        for j in range(ks[x],ks[x]+kl[x]):
            z=kn[j]
            if z<n0 and gk.get(z):
                g=gk[z].pop(0)
                if val[z]>=0 and own[z]<0: b.append((x,j,z,g,u))
    for i in range(0,len(b),200):
        q=b[i:i+200]; say(f"-78 {len(q)} "+' '.join(f"{oy[z]} {len(u)+1} {' '.join(map(str,u))} {g}" for x,j,z,g,u in q)); r=M.stdout.readline().split(); assert r[0]=='C' and len(r[1])==len(q)
        for (x,j,z,g,u),c in zip(q,r[1]):
            fxk[0]+=1
            if c==str(val[z]): continue
            z2=exact(x,g,hof(x)); kn[j]=z2; XP.setdefault(z2,[]).append(x); fxk[1]+=1; fxs.add(x)
    for x in list(fxs):
        zs=[kn[j] for j in range(ks[x],ks[x]+kl[x])]; u_=sum(val[z]<0 for z in zs); need[x]=u_
        if ow[x] or orr[x]: ow[x]=1; orc[x]=u_; need[x]=1
        if any(val[z]==0 for z in zs) or not u_: need[x]=0; orc[x]=0
        elif x in pL: fxk[2]+=1
        upd(x)
    if fxs: log('  빌려 쓴 자식 바로잡기: 살핀 자식',fxk[0],'바꾼 것',fxk[1],'다시 열린 자리',fxk[2]); fxs.clear()
fxs=set()
OUT={}
for g_ in range(len(e.g)):
    for y_ in eng.acc[e.g[g_][0]]: OUT.setdefault(y_,[]).append(g_)
def domsz():
    """산 바탕 자리마다, 그 자리가 풀리면 함께 사라지는 산 자리의 수(지배 나무에서 밑에 달린 수)를 센다. 많이 사라지는 자리는 다른 답을 펼쳐 답마다 따로 묻고(chlong), 뿌리는 (값 - ln 수)가 작은 것부터 푼다"""
    ldm[0]=time.time(); b=np.nonzero((LV[:n0]==1)&(VAL[:n0]<0))[0].tolist()
    if val[root]>=0 or not b or UPN and len(b)<=UPN: return
    pa={x:[] for x in b}; ch={}
    for x in b:
        q=ch[x]=[z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if z in pa]
        for z in q: pa[z].append(x)
    ind={x:len(q) for x,q in pa.items()}; qu=[root]; od=[]
    while qu:
        x=qu.pop(); od.append(x)
        for z in ch[x]:
            ind[z]-=1
            if not ind[z]: qu.append(z)
    ix={x:i for i,x in enumerate(od)}; im={root:root}
    for x in od[1:]:
        d_=None
        for p in pa[x]:
            if p not in im: continue
            if d_ is None: d_=p; continue
            a=p
            while a!=d_:
                while ix[a]>ix[d_]: a=im[a]
                while ix[d_]>ix[a]: d_=im[d_]
        im[x]=d_
    sz=dict.fromkeys(od,1)
    for x in reversed(od[1:]): sz[im[x]]+=sz[x]
    DOM.clear(); DOM.update(sz); LSZ.clear(); LSZ.update((x,round(math.log(v),4)) for x,v in sz.items() if v>1); k_=0
    for x in sorted((x for x in od if sz[x]>=SZM and orr[x]==1 and not spl[x] and need[x]>0),key=lambda x:-sz[x])[:40]: k_+=split(x)!=False
    NRT.clear(); NRT.update(x for x in od if sz[x]>=SZM and orr[x]==1 and spl[x])
    for x in NRT: RT.discard(x)
    PQ[:]=[(pn[x]-LSZ.get(x,0.),x) for x in RT if val[x]<0 and x in pn]; heapq.heapify(PQ)
    log('  함께 사라지는 수: 많은 자리',len(NRT),'새로 펼친 것',k_,'뿌리',len(RT),f'{time.time()-ldm[0]:.1f}초')
DLG=E.get('DLG','0')=='1'
def openup():
    """버티는 자리를 정면으로만 풀지 않는다: 그 위에서 이겨야 하는 쪽 차례의 바탕 자리를 모든 수로 나눠, 다른 수로 이기는 길을 함께 찾는다"""
    b=np.nonzero((LV[:n0]==1)&(VAL[:n0]<0))[0]
    if not UPN or len(b)>UPN:
        if not UPF or UPOK[0]: return
        # 바탕의 답이 깨진 자리(아래 답은 다 풀렸는데 새 수 때문에 안 덮이는 것)의 바로 위에서 다른 수를 펼친다. 깨진 자리의 답을 따로 증명하지 않고 위 자리에서 싼 길을 고른다
        c=[]
        for x in b.tolist():
            if orr[x]!=1 or spl[x] or need[x]<=0: continue
            q=[z for z in (kn[j] for j in range(ks[x],ks[x]+kl[x])) if val[z]<0]
            if q and all(need[z]==0 or z in RT or spl[z] for z in q): c.append(x)
        rnd.shuffle(c); k_=0; d_=0; r_=0; u_=0; now_=time.time()
        # 오르기: CLT 초 넘게 안 풀리는 뿌리는 그 위에서 이겨야 하는 쪽 차례의 자리까지 올라가 모든 답을 펼친다(쟁볕 말고 쟁첩으로 이기는 자리가 54개 가운데 13개였다)
        S_=[x for x in RT if x<n0 and val[x]<0 and lv[x] and spl[x] and need[x]>0]
        t_0=now_
        for x in S_: RTT.setdefault(x,t_0)
        S_=[x for x in S_ if now_-RTT[x]>CLT]; rnd.shuffle(S_)
        for x in S_:
            if u_>=UPF: break
            RTT[x]=now_
            for p in [x] if orr[x]==0 else [p for p in list(parents(x)) if lv[p] and val[p]<0]:
                q=[z for z in list(parents(p)) if lv[z] and val[z]<0 and orr[z]==1]
                if not q: continue
                if not spl[p] and need[p]>0 and split(p): RT.add(p); upd(p); RTT[p]=now_
                for z in q:
                    if not spl[z] and need[z]>0 and split(z): RT.add(z); RTT[z]=now_; u_+=1; upd(z)
        for x in c[:UPF]:
            if split(x): RT.add(x); k_+=1; upd(x)
        for x in b.tolist():
            if not spl[x]: continue
            q=[p for p in parents(x) if lv[p] and val[p]<0]; a=bool(q) and all(spl[p] for p in q)
            a=a and DLG      # 위에 맡기면, 거의 다 나뉜 뒤에는 모두 맨 위로 떠넘겨지고 맨 위(NRT)는 목록에서 빠져 고를 것이 없어진다. 그래서 버티는 자리를 모두 뿌리로 두고 싼 것부터 고른다
            if a and x in RT: RT.discard(x); d_+=1; [upd(p) for p in q]
            elif not a and x not in RT and x not in NRT: RT.add(x); upd(x); r_+=1
        if NRst:
            a={}
            for (d,i_),q in NRst.items(): b=a.setdefault((ncl(d),i_),[0,0,0.0]); b[0]+=q[0]; b[1]+=q[1]; b[2]+=q[2]
            log('  배워서 묻기: 기록',len(NRlog),'묻는 중',len(NRo),'(이웃 거리,초) 푼 것/물은 것·초',' '.join(f'({("4","6","8","멂")[b]},{NRL[c]:g}) {q[1]}/{q[0]}·{q[2]:.0f}' for (b,c),q in sorted(a.items())),'| 방식별: 증명수',f'{NMS[0][1]}/{NMS[0][0]}·{NMS[0][2]:.0f}초','이웃',f'{NMS[1][1]}/{NMS[1][0]}·{NMS[1][2]:.0f}초')
            if NRM[0] is not None:
                b,mf,md,mn,mg_=NRM; o_=np.argsort(-mf); w_=lambda k: e.S[k//2]+'LW'[k%2]+f'{mf[k]:.1f}'; log('    기본 확률',' '.join(f'{t:.2f}' for t in b),'글자 배수 큰 것',' '.join(map(w_,o_[:8])),'작은 것',' '.join(map(w_,o_[::-1][:8])),'깊이(4개씩)',' '.join(f'{t:.1f}' for t in md),'거리',' '.join(f'{t:.1f}' for t in mn),'이웃 실패(0,1,2+)',' '.join(f'{t:.1f}' for t in mg_),'첫머리',f'{NRV[-1][0]:.4f}' if NRV else '-')
        if k_ or d_ or r_ or u_ or CHo: log('  깨진 자리 위 열기',k_,'/',len(c),'오르기',u_,'/',len(S_),'답마다 묻기',CHr[1],'/',CHr[0],'위에 맡긴 것',d_,'되돌린 것',r_,'뿌리',len(RT))
        return
    if not UPOK[0]: [RT.add(x) for x in b.tolist() if spl[x]]
    b=b[np.argsort(TP[b])].tolist()
    if not UPOK[0]: UPOK[0]=1; [upd(x,False) for x in b]
    c=[x for x in b if orr[x]==1 and need[x]>0 and not spl[x]]; rnd.shuffle(c)
    for x in c[:int(E.get('UPT','60'))]:
        if split(x): RT.add(x); UPOK[1]+=1; upd(x)
    if c: log('  위쪽 자리 열기',min(len(c),60),'/',len(c),'모두 연 것',UPOK[1],'바탕',len(b))
def push(x):
    if spl[x]: heapq.heappush(Q,(-2,tp[x],x)); return
    i=tier(x)
    if x>=n0: return
    j=next((j for j,t in enumerate(LS) if t>tr[x]*1.01),None)
    if j is None: root_(x); return
    if tr[x]>=0.4: longq(x,j); return
    heapq.heappush(Q,(i,rank(x,i),x))
rd=np.nonzero((LV[:n]==1)&(NEED[:n]==0))[0]
rl=[x for x in np.nonzero((LV[:n]==1)&(SPL[:n]>0))[0].tolist()]
for x in np.nonzero((np.arange(n)>=n0)&(VAL[:n]<0)&(SPL[:n]==0))[0].tolist(): pn[x]=leafpn(x)
for x in sorted(rl,key=lambda x:-ed[x]):
    pn.setdefault(x,1.0)
if PNU:
    for x in np.nonzero((np.arange(n)>=n0)&(VAL[:n]<0)&(SPL[:n]==0)&(LV[:n]==1))[0].tolist(): x not in PNV and heapq.heappush(Q,(-2,tp[x],x))
for x in sorted(rl,key=lambda x:-ed[x]): x<n0 and val[x]<0 and RT.add(x); upd(x)
LS=[float(x) for x in E.get('LS','2,6').split(',')]; KL_={0.5:float(E.get('TL','0.2'))}; [KL_.__setitem__(round(I0+0.1*(i+1),1),t) for i,t in enumerate(LS)]; KK=sorted(KL_)[1:]
HT=np.zeros(CN,np.int32); t_=np.nonzero((LV[:n0]==1)&(VAL[:n0]<0))[0]
for x in t_[np.argsort(TP[t_])].tolist():
    for p_ in parents(x): HT[p_]=max(HT[p_],HT[x]+1)
hb=lambda x: min(7,int(HT[x]).bit_length()) if x<n0 else 0
EB=[[1.0,2.0,0,0,0.0] for _ in range(8)]; TB=set(); rnd=__import__('random').Random(7)      # 높이 묶음마다 5초 물음의 성공률
Q2=[]      # 바닥 자리의 긴 물음(둘째 단계부터): 일꾼 하나가 먼저 맡는다
def longq(x,j=0): heapq.heappush(Q2 if j else Q,(KK[j],hb(x)*4+rnd.random()*6,x))
KL_.update(zip(KHB,HBL)); KL_.update(zip(KFO,FLV))
TL=float(E.get('TL','0.2')); TDT={root}; RQ={}; td_=[0,0]      # 위에서 아래로: 뿌리부터 묻고, 못 푼 자리만 바탕 증명의 자식으로 내려간다
def tdp(x):
    if need[x]==0: push(x)
    else: RQ[x]=need[x]; heapq.heappush(Q,(0.5,tp[x],x))
def tdopen(x):
    for z in [kn[j] for j in range(ks[x],ks[x]+kl[x])]:
        if z<n0 and val[z]<0 and z not in TDT: TDT.add(z); tdp(z)      # 새로 나눈 갈래는 훑지 않는다
    x in tdo or tdo.add(x)
tdo=set()
if old is not None and 'tdo' in old:
    tdo={x for x in old['tdo'].tolist() if x<n0}; TB=set(old['tdb'].tolist()); TDT|=tdo
    for x in list(tdo): tdopen(x)
else: tdp(root)
for x in list(TDT):
    if x in tdo and val[x]<0: RQ[x]=need[x]; need[x]==0 and push(x)
log('시작 바탕',BN,'살림',CLS,'막음',len(BLK),'빌림',','.join(ld+ld2)[:150],f'상자 {NB} 자리 {n} 갈 수 있는 것 {nl_} 그대로 쓰는 것 {int(free.sum())} 남은 것 {int(LV.sum())} 위에서 시작, 바로 할 것 {len(Q)+len(RT)} 읽기 {time.time()-t0:.0f}초')
class Kid: pass
def pvl():
    if E.get('PV') and os.path.exists(E['PV']): say('-75 '+E['PV']); log('배운 확률',M.stdout.readline().strip())
PB=[segsize()]; SGC=segnew()      # 새 상자가 차지한 크기: 계산기의 칸(8.4GB)이 차기 전에 새로 낳는다
NBx=0; NBr=[0]
def idx():      # 상자 색인을 (다시) 만든다
    global NBx
    f=E.get('PV','')+'.ur'
    if os.path.exists(f): say(f'-76 {f} 1000 48'); NBx=NB; log('색인',M.stdout.readline().strip())
    if E.get('TST'):      # 색인으로 잰 거리가 하나씩 센 거리와 같은지 견준다
        import random; r_=random.Random(1); o_=[x for x in range(n0,len(val)) if val[x]<0]; bad=0; ts=[0,0]; n_=0
        for x in r_.sample(o_,min(len(o_),int(E['TST']))):
            u=pre+path(x); say(f"-79 {oy[x]} {len(u)} {' '.join(map(str,u))}"); q=M.stdout.readline().split(); n_+=1
            for k in (0,6): bad+=q[k+1]!=q[k+2]; ts[0]+=float(q[k+3]); ts[1]+=float(q[k+4])
        log('거리 시험',n_,'다른 것',bad,'옛/새 초',round(ts[0]/max(n_,1),5),round(ts[1]/max(n_,1),5))
pvp=None
def pvt():      # 저장할 때마다 새로 푼 자리까지 넣어 다시 배운다
    global pvp
    if E.get('PV') and pvp is None: pvp=subprocess.Popen(['nice','-n','5',sys.executable,'lp/pv.py',A,BN,E['PV'],'8000'],env=dict(E,OPENBLAS_NUM_THREADS='1',BLK=','.join(BLK)),stdout=open(f'{L}{A}.pvo','w'),stderr=subprocess.STDOUT)
HI=float(E.get('HI','4')); TM=[0.0]*6; kids=[]; ser=0; pvl(); idx()
def spawn():
    global ser
    t_=time.time(); ser+=1; k=Kid(); a,b=f'{FD}/{ser}i',f'{FD}/{ser}o'; os.mkfifo(a); os.mkfifo(b); say(f'-70 {a} {b}'); r=M.stdout.readline().split(); assert r[0]=='K',r; k.pid=int(r[1]); k.w=open(a,'w'); k.r=open(b,'rb',buffering=0); os.unlink(a); os.unlink(b); k.buf=b''; k.out=[]; k.new=[]; k.ext=set(); k.gen=gen; k.base=int(r[2]); k.t=time.time(); k.H=[]; k.n=ser; k.wait=None; k.hi=False
    while b'\n' not in k.buf: k.buf+=os.read(k.r.fileno(),4096)
    k.buf=k.buf.split(b'\n',1)[1]; kids.append(k); TM[0]+=1; TM[1]+=time.time()-t_; return k
def kill(k):
    try: os.kill(k.pid,9)
    except OSError: pass
    k.w.close(); k.r.close(); kids.remove(k)
def vis(k,x):      # 자식의 증명을 이 일꾼이 볼 수 있는가
    if spl[x]:      # 나눈 자리: 받는 쪽이 지는 답이 하나라도 보이면 충분하고, 아니면 나온 답이 모두 보여야 한다
        a=True
        for j in range(ks[x],ks[x]+kl[x]):
            z=kn[j]
            if val[z]<0: continue
            if own[z]==k.n or (own[z]<0 and stamp[z]<=k.gen):
                if val[z]==0: return True
            else: a=False
        return a
    if k.gen<born[x]: return False
    for j in range(ks[x],ks[x]+kl[x]):
        z=kn[j]
        if val[z]<0 or not (own[z]==k.n or (own[z]<0 and stamp[z]<=k.gen)): return False
    return True
cnt=[0]*(nt+1); ncov=0; flips=0; busy=0.0; deferred=[]; LQ={}; LR={}; 
def cover(k,x,v,i):
    global ncov,flips
    val[x]=v; ident[x]=i; own[x]=k.n; k.new.append(x); ncov+=1; flips+=v!=orr[x]
    if x>=n0: EV.append((x,v,int(spl[x]),int(time.time()-t1))+(tuple(int(round(min(t_,1e4)*1000)) for t_ in HF[x]) if x in HF else (-1,-1,-1,-1)))      # 풀린 자리 기록(값 매기기 시험용)
    if x in HF: CAL.append((orr[x],)+tuple(HF[x])+(int(v==orr[x]),oy[x],tr[x]))      # 잰 값과 실제 답을 모아 둔다
    if x<n0 and spl[x]: GD.setdefault((oy[x],orr[x]),time.time())
    for p in list(parents(x)):
        if need[p]<=0: continue
        if spl[p] and not ow[p] and v==0: need[p]=1      # 상대가 이기는 답이 나왔다
        if orc[p]:      # 우리 차례에서 수를 몇 개 골라 펼친 자리: 하나라도 상대가 지면 풀린 것, 모두 이기면 다른 수를 봐야 한다
            if need[p]==0: continue
            orc[p]-=1
            if v==1 and orc[p]>0: continue
            need[p]=1; orc[p]=0
        need[p]-=1
        if val[p]<0 and p in RQ and 0<need[p]<=RQ[p]*0.5: RQ[p]=need[p]; heapq.heappush(Q,(0.5,tp[p],p))
        if need[p]==0 and val[p]<0 and lv[p] and (p in TDT or p>=n0):
            (heapq.heappush(k.H,(-2 if spl[p] else tier(p) if tier(p)<I0-0 and tr[p]<X0 else -1,tp[p],p)) if vis(k,p) else deferred.append(p))
def cover2(k,x,v,i):
    cover(k,x,v,i)
    if x>=n0: [upd(p) for p in (set(XP.get(x,()))or(par[x],))]
    else:
        if x in RT: RT.discard(x); nx_[0]+=1; GRP and again(x)
        if spl[x] and NRL: NRw.append(x)      # 나눠서 풀린 자리도 이웃으로 번진다
        if UPOK[0]: [upd(p) for p in list(parents(x)) if lv[p] and val[p]<0 and mid(p)]
SWP=float(E.get('SWP','480')); SWc={}; SWn=[[0,0],[0,0],[0,0],[0,0]]; SWk=[4000,600,300]; LQS=set(); lsw=time.time()
def sweep():
    """그 사이 쌓인 상자로 못 풀던 자리를 짧게(TL초) 다시 묻는다: 0 아직 안 연 바탕 자리, 1 연 바탕 자리, 2 나눈 자리. 성공률이 좋은 종류만 다음에 더 묻는다"""
    global lsw
    if CHw: log('  답마다 성공률:',' '.join(f'{e.S[y]}-{e.g[g][0]}({"큰 "*B_}{CHL[i]:g}초 {b}/{a})' for (y,g,i,B_),(a,b) in sorted(CHw.items(),key=lambda t:-t[1][1])[:14]))
    lsw=time.time(); t=[]
    for c in range(3):
        a,b=SWn[c]
        if a>=60: SWk[c]=min(6000,SWk[c]*2) if b>0.05*a else max(150,SWk[c]//2) if b<0.02*a else SWk[c]
        SWn[c][:]=[0,0]; t.append(f'{b}/{a}')
    t.append('닮은 자리 '+'/'.join(map(str,SWn[3][::-1]))); SWn[3][:]=[0,0]
    g=lambda x: x<n0 and val[x]<0 and lv[x] and need[x]>0 and not spl[x]
    z=[[x for x in TDT if x not in tdo and g(x)],[x for x in tdo if g(x)],np.nonzero((LV[:n]==1)&(VAL[:n]<0)&(NEED[:n]>0)&(SPL[:n]>0))[0].tolist()]; m=[]
    for c in range(3):
        q=z[c] if len(z[c])<=SWk[c] else rnd.sample(z[c],SWk[c]); m.append(f'{len(q)}/{len(z[c])}')
        for x in q: SWc[x]=c; heapq.heappush(Q,(0.5,tp[x],x))
    log('  다시 훑기: 지난번 푼 것/물은 것(안 연·연·나눈)',*t,'이번에 물을 것',*m)
NRS=float(E.get('NRS','0.05')); NRO=E.get('NRO','DN 100000000;NDN 100000000;MOB 2;EPS 1.6'); NRZ=E.get('NRZ','DN 300000;NDN 300000;MOB 1;EPS 1.25');      # 긴 물음은 직접 찾기의 한도를 풀어 준다(30만에서 끊기면 처음부터 다시 하게 된다)
NMs={}; NMS=[[0,0,0.0],[0,0,0.0]]      # 긴 물음의 방식별(증명수 찾기, 이웃 증명 따라 걷기) 물은 수·푼 수·초
def ask(k,x,l):
    if l>=1: LQS.discard(x)
    nr_=NRL and (l>=1 and (x in NRo or rnd.random()<NRP) or 0.05<l<1 and rnd.random()<NRS); (NRm.add if nr_ else NRm.discard)(x)
    if nr_: k.w.write(f'-20 PNS 0\n-20 NEAR 1\n-20 NRT {min(l,4)}\n'+(''.join(f'-20 {q}\n' for q in NRO.split(';')) if l>=1 else ''))
    u=pre+path(x); k.w.write(f"-60 {oy[x]} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+orr[x]}\n"); nr_ and k.w.write('-20 PNS 1\n-20 NEAR 0\n'+(''.join(f'-20 {q}\n' for q in NRZ.split(';')) if l>=1 else '')); k.out.append((x,l,time.time()))
nopick=[0]; SKP=float(E.get('SKP','0.04')); nlow=[0,0]
def low(x):
    if x<n0 or x not in PNV: return False
    if x not in HF: return False
    a,b=eff_(orr[x],*HF[x][:3],oy[x]); r=math.exp(-a)+math.exp(-b)<SKP and rnd.random()>0.06; nlow[r]+=1; return r
def feed(k):
    nopick[0]=0
    s=0; fp=bool(RT) and k.n%PNW==0
    while k.wait is None:
        c=len(k.out); ex=sum(q[1] for q in k.out)
        if c>=60 or ex>0.25: break
        q=None
        while k.H and (val[k.H[0][2]]>=0 or not lv[k.H[0][2]]): heapq.heappop(k.H)
        while Q and (val[Q[0][2]]>=0 or not lv[Q[0][2]]): heapq.heappop(Q)
        while Q2 and (val[Q2[0][2]]>=0 or not lv[Q2[0][2]]): heapq.heappop(Q2)
        if Q2 and not c and not (RT and k is kids[0] and len(kids)>1 and not nopick[0]) and (not Q and not k.H or k.n%4==2 and (not k.H or k.H[0][0]>=0)): q=heapq.heappop(Q2)      # 뿌리(나눠 푸는 자리)가 있으면 첫 일꾼은 그쪽만 본다
        if q is not None: pass
        elif k.H and (not Q or k.H[0][0]<=Q[0][0]): q=heapq.heappop(k.H)
        elif Q and not (fp and not c and Q[0][0]>0.9):      # 나누기를 맡은 일꾼도 짧은 물음(0.5 훑기, 0.61~ 길잡이)은 먼저 한다
           
            if Q[0][0]<=0:      # 처음 훑기: 이어진 자리를 한 덩어리로 맡아야 아래위가 한 일꾼 안에서 이어진다
                for _ in range(400):
                    if not Q or Q[0][0]>0: break
                    z=heapq.heappop(Q); (heapq.heappush(k.H,z) if val[z[2]]<0 and vis(k,z[2]) else deferred.append(z[2]) if val[z[2]]<0 else None)
                if not k.H: break
                continue
            q=heapq.heappop(Q)
            if q[0]==int(q[0]) and not vis(k,q[2]): deferred.append(q[2]); continue
        if q is None:
            if c: break
            if deferred and time.time()-k.t>HI and (k.new or k.gen<gen): k.hi=True; break
            for _ in range(12):
                x=pick()
                if x is None or tr[x]<X1*0.98 and not low(x): break      # 풀릴 가망이 거의 없는 갈래는 묻지 않고 바로 나눈다
                if not split(x): x=None; break
                x=None
                if len(Q)>40: break
            if x is None:
                if RT and Q2 and k is kids[0] and not nopick[0]: nopick[0]=1; continue      # 나눌 것이 없으면 긴 물음을 돕는다
                if fp: fp=False; continue
                if Q: continue
                why()
                if k.gen<gen or k.new: k.hi=time.time()-k.t>HI
                break
            busyx.add(x); ask(k,x,X1); s=1; break
        l=KL_[q[0]] if q[0] in KL_ else 0.003 if q[0]==-1 else M0 if q[0]==-2 else TI[q[0]] if q[0]==int(q[0]) else TI[int(q[0]-0.5)]/8
        if q[0] in KCH and all(val[p_]>=0 for p_ in parents(q[2])): CHo.pop(q[2],None); continue
        if q[0]>=0 and q[0]!=0.5 and need[q[2]]==0 and l<=tr[q[2]]*1.001: continue
        if q[0]==int(q[0]) and need[q[2]]: continue
        if c and l>0.25: heapq.heappush(Q2 if q[0] in KK[1:] else k.H,q); break
        if l>=2.4 and (k.new or k.ext) or l>0.04 and deferred and time.time()-k.t>HI and (k.new or k.gen<gen): heapq.heappush(Q2 if q[0] in KK[1:] else Q,q); k.hi=True; break
        ask(k,q[2],l); s=1
    if s: k.w.flush()
def reply(k,ln):
    global gen
    r=ln.split()
    if k.wait=='D': k.wait='R'; return
    x,l,t=k.out.pop(0)
    q=LQ.setdefault(l,[0,0,0,0.0]); q[r[0] not in (b'W',b'L')]+=1; q[2]+=len(r)-6 if len(r)>6 and l>=0.09 else 0; q[3]+=float(r[3][:-3]) if l<0.4 and r[3][:-3] else time.time()-t
    ok=r[0] in (b'W',b'L')
    if x in CHo and l>=CHL[CHo[x][0]]*0.99:
        i_,k_=CHo.pop(x); chq[1]+=l; chq[2]=chq[2]*.98+1; chq[3]=chq[3]*.98+(r[0]==b'L')
        for a_ in (CHw.setdefault(k_,[0,0]),CHc.setdefault((i_,k_[3]),[0,0])): a_[0]+=1; a_[1]+=r[0]==b'L'
        CHr[0]+=1; CHr[1]+=r[0]==b'L'
    if l in HBL and x>=n0 and HB.get(x)==orr[x]: q=hbq[HBL.index(l)]; q[0]+=1; q[1]+=ok; q[2]+=time.time()-t
    if x in glo and l>=GLV[glo[x]]*0.99: q=gls[glo.pop(x)]; q[0]+=1; q[3]+=time.time()-t; ok and (q.__setitem__(1,q[1]+1) if int(r[0]==b'W')==orr[x] else q.__setitem__(2,q[2]+1))
    if x in busyf and l>=FLV[busyf[x]]*0.99: q=fo['st'][busyf.pop(x)]; q[0]+=1; q[1]+=ok; q[2]+=time.time()-t
    if x in AGo and l<0.0035: AGo.discard(x); AGr[0]+=1; AGr[1]+=ok
    if l>=1 and x in RLo: RLo.discard(x); RLr[0]+=1; RLr[1]+=ok
    if 0.05<l<1: q=NMs.setdefault((l,x in NRm,x<n0),[0,0,0.0]); q[0]+=1; q[1]+=ok; q[2]+=float(r[3][:-3]) if r[3][:-3] else 0
    if l>=1: q=NMS[x in NRm]; q[0]+=1; q[1]+=ok; q[2]+=time.time()-t
    if x in NRo and l>=NRL[NRo[x][0]]*0.99:
        i_,d_=NRo.pop(x); q=NRst.setdefault((d_,i_),[0,0,0.0]); q[0]+=1; q[1]+=ok; q[2]+=time.time()-t
        NRlog.append((oy[x]*2+orr[x],min(11,dpt(x)//4),d_,i_,int(ok),round(time.time()-t,1),min(2,NF.get((x,i_),0))))
        if not ok:
            NRs[x]=i_+1
            for y_ in nearby(x,4):
                for j_ in range(i_+1): NF[y_,j_]=NF.get((y_,j_),0)+1      # 이웃이 이 시간에 못 풀었다
    if ok and l>=0.05 and val[x]<0: NRw.append(x)
    pk=x in busyx; busyx.discard(x)
    if SWc and l<=TL*1.01 and x in SWc:
        y_=SWc.pop(x); c_=SWn[y_]; c_[0]+=1; c_[1]+=ok
        if y_==3: c_=GS.setdefault((oy[x],orr[x]),[0,0,40]); c_[0]+=1; c_[1]+=ok
    if x>=n0 and not spl[x] and val[x]<0 and (ok or l>=X1*0.98): note(x,ok and int(r[0]==b'W')==orr[x])
    if ok and l>0.2 and x in UA: nx_[2]=nx_[2]*0.98+0.02
    if ok and x in TDT and need[x]:
        td_[0]+=1
        if l>=1 and x not in tdo: b_=EB[hb(x)]; b_[0]=b_[0]*0.97+1; b_[1]=b_[1]*0.97+1; b_[2]+=1; b_[4]+=time.time()-t
    if ok: val[x]<0 and cover2(k,x,int(r[0]==b'W'),int(r[2])); cnt[min(nt,tier(x))]+=1
    elif val[x]<0:
        if l>=0.09: k.ext.update(map(int,r[6:r.index(b'N')] if b'N' in r else r[6:]))
        if need[x]:
            if x in UA: nx_[2]*=0.98
            if spl[x]:
                if l>=0.4: tr[x]=max(tr[x],l)
                return
            if x in TDT and x not in tdo:
                b_=EB[hb(x)]
                if l>=1: b_[0]*=0.97; b_[1]=b_[1]*0.97+1; b_[3]+=1; b_[4]+=time.time()-t; TB.add(x)
                if l<1 and x not in TB and (b_[0]/b_[1]>float(E.get('PM','0.15')) or rnd.random()<0.07):
                    if x not in LQS: LQS.add(x); longq(x)
                else: td_[1]+=1; tdopen(x)
            return
        tr[x]=max(tr[x],l)
        if b'N' in r:
            q=r[r.index(b'N')+1:]
            if x in HF and x>=n0 and HF[x][3]<0.03 and l>=X1*0.98: CAL.append((orr[x],)+tuple(HF[x])+(-1,oy[x],l))      # 다음 물음에 못 풂
            if q[1]==b'-1' and len(q)>3: HF[x]=(min(float(q[0]),1e3),float(q[2]),float(q[3]),l)
            if q[1]==b'-1': PNV[x]=cost_(orr[x],float(q[0]),float(q[2]),float(q[3]),oy[x]); nt_[0]+=1      # 가장 가까운 증명까지의 거리 + 안쪽 탐색이 남긴 증명수
        if b'N' in r and q[1]!=b'-1':
            g={int(q[2+2*i]):float(q[3+2*i]) for i in range(int(q[1]))}; NM[x]=(min(g.values()) if orr[x] and g else 40.0 if orr[x] else min(40.0,float(q[0])),g if orr[x] else None); nt_[int(q[-1])]+=1
        if spl[x]: l<2.4 and heapq.heappush(Q,(I0 if l<0.4 else I0+1,tp[x],x))
        elif x<n0:
            i=tier(x)
            if tr[x]>=0.4: push(x)
            else: heapq.heappush(Q if i>=2 else k.H,(i,rank(x,i),x))
        else:
            if PNU and x not in PNV and spl[par[x]]: heapq.heappush(Q,(-2,tp[x],x))
            upd(x)
            if HB.get(x)==orr[x]: hbpush(x)
XL=float(E.get('XL','2.4')); XA=int(E.get('XA','6')); XD=int(E.get('XD','8')); XC=int(float(E.get('XC','120000'))); XO=float(E.get('XO','10')); orx=set(); hard=set(); act={}; nexp=nexpd=0; lrc=time.time(); rcg=0; skipx={}; nog={}
for x in rd.tolist():
    if TR[x]>=0.4: hard.add(x)
def newkids(x,zs):
    global ne
    ks[x]=ne; kl[x]=len(zs)
    for z in zs: kn[ne]=z; ne+=1; XP.setdefault(z,[]).append(x)
    need[x]=sum(val[z]<0 for z in zs)
def node(y,r,pa,g,like,box=-1):
    global n
    x=n; n+=1; oy[x]=y; orr[x]=r; par[x]=pa; pg[x]=g; tp[x]=tp[like]; ed[x]=ed[like]+1; born[x]=gen; lv[x]=1; stamp[x]=gen; ks[x]=ne; kl[x]=0
    if box>=0: val[x]=r; ident[x]=box
    return x
RLs=set(); RLo=set(); RLr=[0,0]; RLt=[0.0,1]; RLM=float(E.get('RLM','0.03'))
def rootlong():
    """나눈 뿌리를 통째로 LS[0] 초씩 한 번 묻는다(나누기만 한 뿌리는 긴 물음을 받은 적이 없었다). 한 바퀴의 성공률이 RLM 을 넘으면 4분 뒤 다시, 아니면 40분 뒤 다시"""
    now_=time.time(); [RLo.discard(x) for x in list(RLo) if val[x]>=0 or not lv[x]]
    if len(RLo)>=24: return
    q=[x for x in (fo['b'] if fo['s'] else RT) if x<n0 and val[x]<0 and lv[x] and spl[x] and need[x]>0 and x not in RLs and x not in RLo and (RLt[1]>1 or tr[x]<LS[0]*0.99)]
    if not q:
        if RLo or now_-RLt[0]<(240 if RLr[1]>RLM*max(RLr[0],1) else 2400): return
        if RLr[0] or RLt[0]: log('  뿌리 통째로 묻기: 지난 바퀴에 푼 것/물은 것',RLr[1],'/',RLr[0],'새 바퀴',RLt[1]+1)
        RLt[0]=now_; RLt[1]+=1; RLs.clear(); RLr[:]=[0,0]; return
    if not RLt[0]: RLt[0]=now_
    q.sort(key=lambda x:pn.get(x,9.))
    for x in q[:40-len(RLo)]: RLs.add(x); RLo.add(x); longq(x)
CHo={}; CHr=[0,0,0]; CHL=[float(x) for x in E.get('CHL','0.5,2,6,20,60').split(',')]; CHM=float(E.get('CHM','0.02')); CHw={}; CHc={}; KCH=[round(I0+1.05+0.01*i,2) for i in range(len(CHL))]; KL_.update(zip(KCH,CHL)); lch=[0.0,2.0]; chq=[time.time(),0.0,0.0,0.0]      # 처음 켠 때, 쓴 초, 최근 물은 수, 최근 푼 수
if os.path.exists(f'{L}{A}.chw'):      # 답마다의 성공률은 다시 켜도 잊지 않는다
    for k,v in json.load(open(f'{L}{A}.chw')):
        CHw[tuple(k)]=v; u_=CHc.setdefault((k[2],k[3]),[0,0]); u_[0]+=v[0]; u_[1]+=v[1]
def chlong():
    """이겨야 하는 쪽 차례의 나눈 뿌리는 답마다 따로 묻는다. 뿌리를 통째로 물으면 답들에 힘이 흩어져 쟁첩처럼 0.5초면 풀리는 답도 놓친다.
    (받은 글자, 답)마다 성공률을 배워 잘 되는 답부터 묻고, 0.5초에 잘 풀리던 답은 남은 자리를 2초씩 다시 묻는다. 성공률이 CHM 아래인 답은 그만 묻는다"""
    for z in [z for z in CHo if val[z]>=0 or not lv[z]]: del CHo[z]
    if len(CHo)>=40 or time.time()-lch[0]<lch[1]: return
    if chq[1]>60+(.3 if NRG else .12)*W*(time.time()-chq[0]) and chq[3]<.03*chq[2]: return      # 잘 안 풀리면 일꾼 시간의 12% 까지만 쓴다
    t_=time.time(); c=[]; m={}; ou={}
    for z,(i,k_) in CHo.items(): ou[k_]=ou.get(k_,0)+1
    # 뿌리만이 아니라 그 아래에 나눠 둔 바탕 자리까지 본다(쟁 자리는 위로 오른 뒤 뿌리에서 빠져 있었다)
    for x in np.nonzero((LV[:n0]==1)&(VAL[:n0]<0)&(SPL[:n0]>0)&(NEED[:n0]>0)&(RR[:n0]==1))[0].tolist():
        if fo['s'] and x not in fo['s']: continue
        y=oy[x]; d_=DOM.get(x,1); B_=int(d_>=SZM); V_=(100+d_)*(6 if x in gset[0] else 1)      # 길목을 피하는 답은 더 오래(20초, 60초) 물어볼 값어치가 있다
        for j in range(ks[x],ks[x]+kl[x]):
            z=kn[j]
            if z<n0 or val[z]>=0 or z in CHo: continue      # 이미 나눈 답도 통째로 물어본다(쟁첩은 대개 먼저 나뉘어 있었다)
            i=next((i for i,t in enumerate(CHL) if tr[z]<t*0.99),None)
            if i is None: continue
            a=CHw.get((y,pg[z],i,B_)); b=CHw.get((y,pg[z],i-1,B_),(0,0)) if i else None
            u_=CHc.get((i,B_),(0,0))
            if u_[0]>=150 and u_[1]<0.004*u_[0] and not a: continue      # 이 무리는 물어도 안 풀린다: 새 답은 그만 묻는다
            g_=.005 if b is None else .7*b[1]/max(b[0],1);      # 처음 보는 답은 1%로 본다(쟁첩 같은 몇 답만 잘 풀린다)
            r=(a[1]+8*g_)/(a[0]+8) if a else g_; k_=(y,pg[z],i,B_); m[k_]=m.get(k_,0)+1
            c.append((r,V_/(CHL[i]*.8),pL.get(z,9.),z,i,k_))
    q=[]
    for r,w_,v,z,i,k_ in c:      # 아직 몇 번 안 물어본 답은 걸린 자리가 많을수록 먼저 시험한다
        a=CHw.get(k_,(0,0)); o_=a[0]+ou.get(k_,0); r=(r+(2e-4*m[k_] if o_<8 else 0))*w_
        if r>1: q.append((-r,v,z,i,o_<8,k_))
    q.sort(key=lambda t:t[:2]); g_=[]
    for t in q:
        if len(g_)+len(CHo)>=80: break
        if t[4]:
            if ou.get(t[5],0)>=8: continue
            ou[t[5]]=ou.get(t[5],0)+1
        g_.append(t)
    lch[0]=time.time(); lch[1]=max(2.0,8*(lch[0]-t_))
    for r,_,z,i,_,k_ in g_: CHo[z]=(i,k_); CHr[2]+=1; heapq.heappush(Q,(KCH[i],CHr[2],z))
# 번지기: 어떤 자리가 풀리면, 받은 글자와 승패가 같고 쓴 단어가 몇 개만 다른 버티는 자리에 그 증명을 따라 걸어 본다(-20 NEAR 1). 풀린 이웃이 4 이내인 20곳에서 6초에 8곳이 풀렸다(증명수 찾기는 3곳)
NRL=[float(x) for x in E.get('NRL','2,6,20,60').split(',') if x]; NDM=int(E.get('NDM','8')); NRP=float(E.get('NRP','0.95')); NRc=float(E.get('NRC','60')); NRC2=float(E.get('NRC2','600')); NRn=int(E.get('NRn','2')); NRo={}; NRs={}; NRd={}; NRq=[]; NRm=set(); NRw=[]; NRst={}; KNR=[round(I0+1.01+0.01*i,2) for i in range(len(NRL))]; KL_.update(zip(KNR,NRL)); COL={}; NC=1200; VF={}; tvf=[0.0]
def uv(x):      # 쓴 단어 묶음의 모음(두 번 쓴 묶음은 칸이 둘)
    c={}; r=[]
    for g in path(x): c[g]=c.get(g,0)+1; r.append(COL.setdefault((g,c[g]),len(COL)))
    return [i for i in r if i<NC]
def nrscore_(d,i): a=NRst.get((d,i),(0,0,0.0)); return (a[1]+4*(0.4 if d<=4 else 0.15 if d<=6 else 0.08)*0.6**i)/(a[2]+4*0.75*NRL[i])      # 초마다 풀릴 것으로 보는 수
def vfam():
    """버티는 바탕 자리들을 (글자, 승패) 무리로 묶고 쓴 단어 모음을 표로 만든다"""
    tvf[0]=time.time(); q={}
    for x in np.nonzero((LV[:n0]==1)&(VAL[:n0]<0)&(NEED[:n0]>0))[0].tolist(): q.setdefault((oy[x],orr[x]),[]).append(x)
    VF.clear()
    for k,xs_ in q.items():
        a=np.zeros((len(xs_),NC),np.float32)
        for i,x in enumerate(xs_): a[i,uv(x)]=1
        VF[k]=(xs_,a,a.sum(1))
def wave(x):      # 답이 바탕과 달라진 자리라도 이웃 역시 달라지기 쉬우므로 바탕의 승패로 무리를 찾는다
    f=VF.get((oy[x],orr[x]))
    if f is None: return 0
    u=uv(x); d=f[2]+len(u)-2*f[1][:,u].sum(1); c_=0
    for i in np.nonzero(d<=NDM)[0].tolist():
        y=f[0][i]; v=int(d[i])
        if y==x or val[y]>=0: continue
        if v<=NRd.get(y,99): NRs[y]=max(0,NRs.get(y,0)-1)      # 더 가깝거나 같은 이웃이 새로 풀리면 한 단계 낮춰 다시 묻는다
        NRd[y]=min(v,NRd.get(y,99)); c_+=1
    return c_
DPT={}; NRlog=[]; NRM=[None]*5; tnr=[0.0,0.0]; NRV=[]; P0=[0.05,0.06,0.15,0.2]
def dpt(x):
    if x not in DPT: DPT[x]=len(path(x))
    return DPT[x]
def ncl(d): return 0 if d<=4 else 1 if d<=6 else 2 if d<=8 else 3
def nrfit():
    """물어본 기록에서 풀릴 확률을 배운다: 시간별 기본 확률 x 글자 배수 x 쓴 단어 수 배수 x 풀린 이웃까지의 거리 배수(모두 모자란 기록은 1 쪽으로 당긴다)"""
    a=np.array([tuple(t[:5])+(t[6] if len(t)>6 else 0,) for t in NRlog[-6000:]],float).reshape(-1,6); nl=len(NRL); lv_=a[:,3].astype(int); ok=a[:,4]
    b=np.array([(ok[lv_==i].sum()+12*P0[min(i,3)])/((lv_==i).sum()+12) for i in range(nl)]); F=[a[:,0].astype(int),a[:,1].astype(int),np.array([ncl(d) for d in a[:,2]],int),a[:,5].astype(int)]; Z_=[2*len(e.S),12,4,3]; PR=[np.ones(Z_[0]),np.array([.03,.03,.05,.08,.15,.3,.5,.9,1.5,2.2,2.6,2.6]),np.array([1.6,1.2,1,.9]),np.array([1.1,.7,.4])]; KS_=[1.5,2.5,8,4]; M_=[z.copy() for z in PR]      # 첫 짐작: 단어를 많이 쓴 자리일수록 잘 풀린다
    for _ in range(8):
        for f in range(4):
            q=b[lv_]
            for h in range(4):
                if h!=f: q=q*M_[h][F[h]]
            M_[f]=(np.bincount(F[f],ok,Z_[f])+KS_[f]*PR[f])/(np.bincount(F[f],np.minimum(q,0.95),Z_[f])+KS_[f])
    NRM[:]=[b]+M_
NRG=int(E.get('NRG','0')); gset=[set(),0.0]
def goal():      # 길목과 그 위 세 수까지의 바탕 자리(길목을 피하는 답이 있는 자리까지)
    c=crits(); g=set(c); f=list(c)
    for _ in range(3): f=[p for x in f for p in parents(x) if p<n0 and p not in g and val[p]<0 and lv[p] and p!=root]; g.update(f)
    gset[:]=[g,time.time()]; log('  길목',crn[0],'(뉘',str(crn[1])+')','긴 물음의 과녁',len(g),'60초로 안 물은 것',sum(NRs.get(x,0)<=3 for x in g))
GLW=int(E.get('GLW','0')); GLV=[float(t) for t in E.get('GLV','6,20,60').split(',')]; KGL=[round(I0+1.2+0.01*i,2) for i in range(len(GLV))]; KL_.update(zip(KGL,GLV)); glo={}; gls=[[0,0,0,0.0] for _ in GLV]; gll=[0.0,0.0,[]]
def lakpairs():
    """길목 '우리 뉘'마다 뒤따르는 두 락 자리: 뉘우춤 → 춤가락 → 우리 락, 뉘뉘 → 뉘우춤 → 춤가락 → 상대 락. 둘 중 하나만 바라는 답으로 풀리면 길목이 풀린다"""
    ny,ch,lk=e.ix['뉘'],e.ix['춤'],e.ix['락']; r=[]
    for c in [x for x in gset[0] if x<n0 and oy[x]==ny and orr[x]==1 and val[x]<0 and lv[x]]:
        s=[(c,0)]; sn=set()
        while s:
            x,d=s.pop()
            for j in range(ks[x],ks[x]+kl[x]):
                z=kn[j]
                if val[z]>=0 or z in sn: continue
                sn.add(z)
                if oy[z]==lk: r.append((z,c))
                elif d<5 and oy[z] in (ny,ch): s.append((z,d+1))
    return r
def glfeed():
    if not GLW: return
    nw=time.time()
    for x in [x for x in glo if val[x]>=0 or not lv[x]]: del glo[x]
    if nw-gll[0]>60 and gset[0]:
        gll[0]=nw; q=lakpairs(); m={}
        for z,c in q: m[z]=m.get(z,0)+1
        gll[2]=[(i,-dpt(z),z) for z in m for i in [next((i for i,t in enumerate(GLV) if tr[z]<t*0.99),None)] if i is not None]; gll[2].sort(reverse=True)
        if nw-gll[1]>240: gll[1]=nw; log('  길목 뒤의 락 자리',len(m),'물을 것',len(gll[2]),'한도별 물은 것·바라던 답·반대 답·초',*(f'{t:g}:{a}/{b}/{c_}/{d:.0f}' for t,(a,b,c_,d) in zip(GLV,gls)))
    while gll[2] and len(glo)<GLW:
        i,_,z=gll[2].pop()
        if val[z]>=0 or not lv[z] or z in glo or tr[z]>=GLV[i]*0.99: continue
        glo[z]=i; heapq.heappush(Q,(KGL[i],-dpt(z),z))
def nrrank():
    """못 푼 바탕 자리마다 (값 x 풀릴 확률 / 걸리는 시간)이 가장 큰 시간을 고르고, 큰 것부터 늘어놓는다"""
    z=np.nonzero((LV[:n0]==1)&(VAL[:n0]<0)&(NEED[:n0]>0))[0]; z=z[[t in fo['s'] for t in z.tolist()]] if fo['s'] else z
    if NRG and not fo['s']:
        if time.time()-gset[1]>180: goal()
        z=z[[t in gset[0] for t in z.tolist()]]
    zl=z.tolist(); b,mf,md,mn,mg_=NRM; nl=len(NRL)
    if not zl: NRV.clear(); return
    f=YY[z]*2+RR[z]; d=np.array([min(11,dpt(x)//4) for x in zl]); c=np.array([ncl(NRd.get(x,99)) for x in zl]); s0=np.array([NRs.get(x,0) for x in zl]); v=np.minimum(2.5,1+0.25*np.log(np.array([max(1,DOM.get(x,1)) for x in zl],float))) if DOM else np.ones(len(zl))
    m=mf[f]*md[d]*mn[c]; best=np.zeros(len(zl)); bi=np.full(len(zl),-1)
    for i in range(nl):
        p_=np.minimum(0.9,b[i]*m*mg_[np.array([min(2,NF.get((x,i),0)) for x in zl])]); g=np.where(s0<=i,v*p_/(NRL[i]*(1-0.6*p_)),0); u=g>best; best[u]=g[u]; bi[u]=i
    o_=np.argsort(-best)[:400][::-1]; NRV[:]=[(float(best[k]),zl[k],int(bi[k])) for k in o_ if bi[k]>=0]
NF={}
def nearby(x,dm):
    f=VF.get((oy[x],orr[x]))
    if f is None: return []
    u=uv(x); d=f[2]+len(u)-2*f[1][:,u].sum(1); return [f[0][i] for i in np.nonzero(d<=dm)[0].tolist() if f[0][i]!=x]
NRW=int(E.get('NRW','2'))      # 한꺼번에 묻는 긴 물음의 수
def nrfeed():
    nw=time.time()
    if not VF or nw-tvf[0]>120: vfam()
    while NRw: wave(NRw.pop())
    for y in [y for y in NRo if val[y]>=0 or not lv[y] or need[y]<=0]: del NRo[y]
    if nw-tnr[0]>30 or NRM[0] is None: nrfit(); tnr[0]=nw
    if nw-tnr[1]>5 or not NRV: nrrank(); tnr[1]=nw
    while NRV and len(NRo)<NRW:
        s_,y,i=NRV.pop()
        if val[y]>=0 or not lv[y] or need[y]<=0 or y in NRo or NRs.get(y,0)>i: continue
        c_=set(NRo)
        if c_ and any(oy[z]==oy[y] and orr[z]==orr[y] for z in c_) and c_ & set(nearby(y,6)): continue      # 거의 같은 자리를 지금 묻고 있으면 그 답을 기다린다
        NRo[y]=(i,NRd.get(y,99)); heapq.heappush(Q,(KNR[i],-s_,y))
def nrinit():      # 켤 때: 지금까지 애써 푼 자리들에서 번지기를 시작한다
    vfam(); c_=0; f_=f'{L}{A}.nrb'
    if os.path.exists(f_):      # 지난번에 물어본 것을 이어받는다
        a=json.load(open(f_)); NRs.update({int(k):v for k,v in a[0].items()}); NRd.update({int(k):v for k,v in a[1].items()}); NF.update({(q_[0],q_[1]):q_[2] for q_ in a[2] if len(q_)==3}); NRlog.extend(tuple(t) for t in (a[3] if len(a)>3 else []))
        log('번지기 이어받음: 물어본 자리',len(NRs),'가까운 자리',len(NRd),'기다림',len(NRq)); return
    q=[int(x) for x in old['xs'] if TR[int(x)]>=0.25] if old is not None else []; q=q if len(q)<8000 else rnd.sample(q,8000); t_=time.time()
    for x in q: c_+=wave(x)
    log('번지기 시작: 푼 자리',len(q),f'{time.time()-t_:.0f}초 가까운 자리',len(NRd),'거리별',sorted(((d,sum(v==d for v in NRd.values())) for d in set(NRd.values()))))
LZ={}; GD={}; GL={}; GS={}
def harder():
    """상자가 늘었으면 어려운 뿌리들을 빠르게 다시 물어 본다"""
    if NRL: nrfeed()
    glfeed()
    if CHM<1 and len(NRo)<2: chlong()
    if RLM<1 and len(CHo)<20 and len(NRo)<2: rootlong()
    global lrc,rcg
    nw_=time.time()
    for g_ in [g_ for g_,t_ in GD.items() if nw_-t_>15 and nw_-GL.get(g_,0)>60]:      # 닮은 자리(글자와 승패가 같음)가 풀렸으면 나머지도 짧게 다시 묻는다
        GD.pop(g_); GL[g_]=nw_; q=[x for x in np.nonzero((LV[:n0]==1)&(VAL[:n0]<0)&(SPL[:n0]>0)&(NEED[:n0]>0))[0].tolist() if (oy[x],orr[x])==g_]
        c_=GS.setdefault(g_,[0,0,40])      # 물은 것, 푼 것, 이번에 물을 수: 5% 넘게 풀리면 두 배, 2% 못 되면 반(적어도 10)
        if c_[0]>=10: c_[2]=min(800,c_[2]*2) if c_[1]>0.05*c_[0] else max(10,c_[2]//2) if c_[1]<0.02*c_[0] else c_[2]; c_[0]=c_[1]=0
        for x in rnd.sample(q,min(len(q),c_[2])): SWc[x]=3; heapq.heappush(Q,(0.5,tp[x],x))
    if RT and gen>rcg and time.time()-lrc>max(20,0.03*len(RT)):
        rcg=gen; lrc=time.time()
        for x in list(RT):
            if val[x]>=0 or not lv[x]: RT.discard(x)
            elif not spl[x]: heapq.heappush(Q,(-1,tp[x],x))
def recycle(k):
    """제가 만든 상자를 M 에 넘기고 새 일꾼으로 바꾼다"""
    global gen,NB
    t_=time.time()
    if k.new or k.ext:
        al=[ident[x] for x in k.new]; al+=sorted(k.ext-set(al)); f=f'{FD}/d{k.n}'; k.w.write(f"-71 {f} {k.base} {len(al)} {' '.join(map(str,al))}\n"); k.w.flush(); b=b''
        while b'\n' not in b:
            c=os.read(k.r.fileno(),4096)
            if not c: raise RuntimeError('일꾼이 죽음')
            b+=c
        TM[2]+=time.time()-t_; t_=time.time(); say(f'-72 {f} {k.base}'); r=M.stdout.readline().split(); TM[3]+=time.time()-t_; TM[4]+=os.path.getsize(f)/1e6; TM[5]+=len(al); PB[0]+=os.path.getsize(f); os.remove(f); ok=r[0]=='R' and r[1]=='1' and int(r[3])==len(al); assert ok,r[:4]; NB=int(r[2]); gen+=1
        for x,i in zip(k.new,r[4:]): ident[x]=int(i); own[x]=-1; stamp[x]=gen
    for q in k.H: heapq.heappush(Q,q)
    kill(k)
def drop(k):      # 죽은 일꾼: 그 일꾼만 알던 결과를 물린다
    for x in k.new: val[x]=-1; ident[x]=-1; own[x]=-1
    needall()
    for q in k.out: busyx.discard(q[0])
    for x in k.new+[q[0] for q in k.out]+[q[2] for q in k.H]:
        if val[x]<0 and need[x]==0: push(x)
    kill(k); log('일꾼이 죽어서 결과',len(k.new),'개를 물림')
def undefer():
    global deferred
    d=deferred; deferred=[]
    for x in d: val[x]<0 and lv[x] and need[x]==0 and push(x)
def avail(): return int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])/1e6
def rebirth():
    """쓸모없는 상자가 쌓이면 저장한 것만 가지고 M 을 새로 낳는다"""
    global M,NB,gen,ld2
    global SGC
    r=save(); SG.append(SGC); SGC=segnew(); M.kill(); M.wait(); M=mk().p; say(f"-63 {len(allw)} {' '.join(map(str,sorted(allw)))}"); [lend(b) for b in ld]; assert NB==N0,(NB,N0); q=segload(); PB[0]=segsize(); pvl(); idx(); xs=np.load(SF)['xs']; assert len(xs)==len(q); ID[:]=-1; ID[xs]=q; NBr[0]=NB; log('M 새로 낳음',r,f'상자 {NB} 조각 {len(SG)} 남은 메모리 {avail():.1f}GB')
def save(fin=False):
    global LV
    relive(); kk=np.nonzero(LV[:n])[0]; fr=kidsof(kk) if len(kk) else np.array([root]); fr=fr[(VAL[fr]>=0)&(ID[fr]>=0)&(OWN[fr]<0)]; f=L+SGC
    say(f"-71 {f}.t {SGB} {len(fr)} {' '.join(map(str,ID[fr]))}"); M.stdout.readline(); ox=np.nonzero(OV[:n0])[0]; sx=np.nonzero(SPL[:n])[0]; np.savez(f'{L}{A}.hs.t.npz',hfk=np.array(list(HF),np.int64),hfv=np.array(list(HF.values()),np.float32).reshape(len(HF),-1),pvk=np.array([z for z in PNV if val[z]<0],np.int64),pvv=np.array([leaf2(z) for z in PNV if val[z]<0],np.float64).reshape(-1,2),tr=TR[:n],xy=YY[n0:n],xr=RR[n0:n],xpar=PAR[n0:n],xpg=PG[n0:n],xtp=TP[n0:n],xed=ED[n0:n],xtr=TR[n0:n],xks=KS[n0:n],xkl=KL[n0:n],kn2=KN[len(o.kn):ne],ox=ox,oks=KS[ox],okl=KL[ox],sx=sx,sv=SPL[sx],ow=np.nonzero(OW[:n])[0],tdo=np.array(sorted(tdo),dtype=np.int64),tdb=np.array(sorted(TB),dtype=np.int64),ua=np.array(sorted(UA),dtype=np.int64),xs=fr,vs=VAL[fr],lent=np.array(ld),seg=np.array(SG+[SGC])); os.replace(f+'.t',f); os.replace(f'{L}{A}.hs.t.npz',SF); return len(kk),len(fr),os.path.getsize(f)/1e6
def stat(tag=''):
    c={}; 
    ys={}
    for x in np.nonzero((LV[:n]==1)&(VAL[:n]<0)&(NEED[:n]==0))[0].tolist():
        if tr[x]>=XL: ys[e.S[oy[x]]]=ys.get(e.S[oy[x]],0)+1
        k=round(float(TR[x]),3); c[k]=c.get(k,0)+1
    HINT and log('  바탕 길잡이: 비춰 본 것',hbs,f'{hbp[2]:.0f}초','한도별 물은 것·푼 것·초',*(f'{t:g}:{a}/{b}/{c:.0f}' for t,(a,b,c) in zip(HBL,hbq)))
    nl=int(((LV[:n]==1)&(VAL[:n]<0)).sum()); log('  바로잡은 자리',fixd[0],'물은 것·바로 나눈 것',*nlow,'일꾼 갈이: 번·낳기 초·내보내기 초·받기 초·MB·상자',*(round(v,1) for v in TM),f'지난 {time.time()-t0:.0f}초'); log(tag,f'{time.time()-t0:.0f}초 남은 {nl} (바탕 {int(((LV[:n0]==1)&(VAL[:n0]<0)).sum())}) 새로 {ncov} 뒤집힘 {flips} 아래가 풀린 것 {sum(c.values())} 한도별 {sorted(c.items())} 나눔 {nexp} 겹침 {mrg[0]}/{mrg[1]} 뿌리 {len(RT)}(본 자리 {len(TDT)} 산 {sum(val[x]<0 and lv[x] for x in TDT)} 연 {len(tdo)}, 위에서 푼 {td_[0]} 못 푼 {td_[1]}; 높이별 5초 {' '.join(f'{b[2]}·{b[3]}·{b[4]:.0f}' for b in EB)}) (푼 {nx_[0]}, 비슷 {nt_[0]}·{nt_[1]}, 위 {nx_[2]:.2f}) 뒤집힐 쪽 {sum(pn.get(x,9)<9 and (pW.get(x,1)<=pL.get(x,1))!=bool(orr[x]) for x in RT if val[x]<0)} 증명수 {' '.join(f'{v:.0f}' for v in np.percentile([pn[x] for x in RT] or [0],[0,10,50,90]))} 더한 자리 {n-n0} 어려운 글자 {' '.join(f'{a}{b}' for a,b in sorted(ys.items(),key=lambda q:-q[1])[:9])} 상자 {NB} 긴 물음(푼·못푼·중간·초) {' '.join(f'{a}:{b[0]}·{b[1]}·{b[2]}·{b[3]:.0f}' for a,b in sorted(LQ.items()))} 일꾼 쓰임 {busy/max(1e-9,W*(time.time()-t1)):.2f}'); return nl
NRL and nrinit(); NBr[0]=NB; t1=time.time(); ls=t1; lsv=t1; lt=t1; SV=float(E.get('SV','300')); bg=0; lrb=lh=lw=t1
try:
    while VAL[root]<0 and time.time()-t0<T and not os.path.exists(f'{L}{A}.hstop'):
        nw=time.time(); busy+=(nw-lt)*sum(bool(k.out) for k in kids); lt=nw
        if nw-lw>5:
            lw=nw
            try: W=int(open(f'{L}{A}.hw').read())
            except (OSError,ValueError): pass
        while not bg and len(kids)<W: undefer(); spawn()      # 새로 낳기로 했으면 일꾼을 더 뽑지 않는다
        for k in list(kids) if not bg else ():
            if not k.out and len(kids)>W: recycle(k); continue
            if not k.out and not k.H and not Q and not Q2 and not RT and (k.new or k.ext or k.gen<gen) : recycle(k); continue
            if not k.out and nw-k.t>RS and (k.new or k.ext or k.gen<gen or deferred): recycle(k); continue
            if k.hi:
                if not k.out: recycle(k)
            elif nw-k.t<=RS or not (k.new or k.ext or k.gen<gen): feed(k)
        if nw-lh>1: harder(); lh=nw
        if HINT and not bg: hints()
        if not bg: focus()
        if not Q and not Q2 and not RT and not any(k.out or k.H or k.new for k in kids) and not deferred: log('더 할 것이 없음'); break
        R=[k.r for k in kids if k.out]
        if R:
            for r in select.select(R,[],[],0.2)[0]:
                k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
                if not c: drop(k); continue
                k.buf+=c; *z,k.buf=k.buf.split(b'\n')
                for l_ in z: reply(k,l_)
        else: time.sleep(0.02)
        if nw-ls>float(E.get('ST','30')):
            relive(); z_=np.nonzero((LV[:n]==1)&(VAL[:n]<0)&(NEED[:n]==0)&(SPL[:n]>0))[0].tolist(); fixd[0]=len(z_); not bg and z_ and fixkids(z_); z_=[x for x in z_ if need[x]==0]; [heapq.heappush(Q,(-2,tp[x],x)) for x in z_]      # 답이 정해졌는데 남은 자리(길이 끊겼다가 다시 이어진 것)는 다시 묻는다
            z_=[x for x in np.nonzero((LV[:n0]==1)&(VAL[:n0]<0)&(NEED[:n0]==0)&(SPL[:n0]==0))[0].tolist() if x in TDT and x not in busyx]; y_=[x for x in z_ if nw-LZ.get(x,-1e9)>240]      # 아래가 다 풀렸는데 아무도 묻지 않는 바탕 자리(길이 끊겼을 때 풀린 것): 다시 묻는다
            for x in y_: LZ[x]=nw; heapq.heappush(Q,(-2,tp[x],x)); push(x)
            if y_: log('  아래가 다 풀린 바탕 자리',len(z_),'다시 묻는 것',len(y_),'연 것',sum(x in tdo for x in y_))
            openup(); stat(); ls=time.time()
            if ls-ldm[0]>300 and not bg: domsz()
            if NRd: json.dump([{k:v for k,v in NRs.items() if val[k]<0},{k:v for k,v in NRd.items() if val[k]<0},[[a_,b_,c_] for (a_,b_),c_ in NF.items() if val[a_]<0],NRlog[-6000:]],open(f'{L}{A}.nrb.t','w')); os.replace(f'{L}{A}.nrb.t',f'{L}{A}.nrb')
            if CHw: json.dump([[list(k),v] for k,v in CHw.items()],open(f'{L}{A}.chw.t','w')); os.replace(f'{L}{A}.chw.t',f'{L}{A}.chw')
            if SWP and ls-lsw>SWP and not bg: sweep()
        if os.path.exists(f'{L}{A}.dbg') and not bg:      # 살펴보기용으로 M 을 하나 갈라 준다: 파일에 적힌 두 파이프로 말을 주고받는다
            a_,b_=open(f'{L}{A}.dbg').read().split(); os.replace(f'{L}{A}.dbg',f'{L}{A}.dbg.old'); say(f'-70 {a_} {b_}'); log('살펴보기',M.stdout.readline().strip())
        if os.path.exists(f'{L}{A}.add') and not bg:      # 밖에서(kpn) 푼 상자를 받는다: 줄마다 '상자파일 갈라질 때의 상자 수'
            for q_ in open(f'{L}{A}.add').read().split('\n'):
                if q_.strip():
                    f_,b_=q_.split(); say(f'-72 {f_} {b_}'); r_=M.stdout.readline().split()
                    if r_[:2]==['R','1']: NB=int(r_[2]); gen+=1
                    x=int(''.join(c for c in f_.rsplit('kpnbox',1)[-1] if c.isdigit()) or -1); v_='-'      # 파일 이름의 자리: M 에게 가진 상자로 덮이는지 확인하고(-78) 바로 풀린 것으로 적는다
                    if r_[:2]==['R','1'] and 0<=x<n and len(r_)==5 and int(r_[4])>=0 and val[x]<0:
                        u=pre+path(x); say(f"-78 1 {oy[x]} {len(u)} {' '.join(map(str,u))}"); v_=M.stdout.readline().split()[1]
                        if v_ in '01':
                            z_=type('Z',(),{})(); z_.n=-7; z_.gen=gen; z_.H=[]; z_.new=[]; cover2(z_,x,int(v_),int(r_[4])); own[x]=-1; stamp[x]=gen; [heapq.heappush(Q,q) for q in z_.H]
                    log('  넘겨받은 자리',x,'산 자리' if 0<=x<n and lv[x] else '죽은 자리','덮는 상자의 답',v_)
                    log('밖에서 푼 상자 받기',f_,r_[:4])
            os.replace(f'{L}{A}.add',f'{L}{A}.add.old'); [setattr(k,'hi',True) for k in kids]; sweep(); [heapq.heappush(Q,(0.5,tp[x],x)) for x in crits() if x<n0 and val[x]<0 and lv[x] and need[x]>0]
        if nw-lsv>SV:
            log('저장',*save()); lsv=time.time(); pvt()
            if EV: np.array(EV,np.int32).tofile(open(f'{L}{A}.ev2','ab')); EV.clear()
            if CAL: open(f'{L}{A}.cal','a').write(''.join(' '.join(f'{v:.4g}' for v in c)+'\n' for c in CAL)); CAL.clear(); zcl(); fit_()
        if pvp is not None and pvp.poll() is not None: pvp=None; pvl(); due=NB>1.12*NBx; T=0 if due and time.time()-t0>0.4*T else T; due and T and idx(); log('정리할 때가 되어 저장하고 새로 켬' if not T else '다시 배움',open(f'{L}{A}.pvo').read()[:60].split(chr(10))[0])
        if NB-N0>1500000 and nw-lrb>240 and (av_:=avail())<float(E.get('MB','3.2'))-(1.0 if pvp is not None else 0) and (NB>1.15*NBr[0] or av_<2.5 and NB>float(E.get('NBG','1.05'))*NBr[0]) or PB[0]>float(E.get('PBM','40e9')): bg=1      # 버릴 상자가 쌓였을 때만 새로 낳는다. 아니면 비지도 않으면서 5분마다 헛돈다. 한도(14.3GB)는 기계 전체(16GB)보다 작아 여유가 1.7GB쯤 남아 보일 때 이미 꺼진다: 2.5GB 아래면 그래도 새로 낳는다
        if bg:      # 모두 넘긴 다음 새로 낳는다
            for k in list(kids):
                if not k.out: recycle(k)
            if not kids: rebirth(); bg=0; lrb=lsv=time.time()
            else:
                for r in select.select([k.r for k in kids],[],[],0.5)[0]:
                    k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
                    if not c: drop(k); continue
                    k.buf+=c; *z,k.buf=k.buf.split(b'\n')
                    for l_ in z: reply(k,l_)
            continue
    for k in list(kids): (recycle(k) if not k.out else kill(k) if not k.new else None)
    te=time.time()
    while kids and time.time()-te<320:      # 하던 것을 마치고 넘긴다
        for r in select.select([k.r for k in kids],[],[],0.5)[0]:
            k=next(z for z in kids if z.r is r); c=os.read(r.fileno(),65536)
            if not c: drop(k); continue
            k.buf+=c; *z,k.buf=k.buf.split(b'\n')
            for l_ in z: reply(k,l_)
        for k in list(kids):
            if not k.out: recycle(k)
            elif max(q[1] for q in k.out)>5 and not k.new: kill(k)
    if VAL[root]>=0:
        say(f'-64 {L}{A}R.ck 1 {ID[root]}'); M.stdout.readline(); open(f'{L}{A}R.all','w').write('\n'.join('/'.join(e.g[g]) for g in sorted(allw))); open(f'{L}{A}.hdone','w').write('WL'[1-VAL[root]] if 0 else 'LW'[VAL[root]]); log('!!! 뿌리가 풀림','LW'[VAL[root]],f'{time.time()-t0:.0f}초',f'{os.path.getsize(f"{L}{A}R.ck")/1e6:.0f}MB')
    else: stat('끝'); log('저장',*save())
finally:
    for k in list(kids): kill(k)
    M.kill(); subprocess.run(['rm','-rf',FD])
