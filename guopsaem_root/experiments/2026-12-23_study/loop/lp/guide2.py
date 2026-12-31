"""guide2.py 이름 바탕 전체초 첫한도 : 길잡이 풀이. 뿌리에서 깊이 먼저 내려간다. 우리 차례에는 뉘우춤을 막은 바탕판에서 이기는 답만 따라가고, 상대 차례에는 모든 수를 본다. 바탕이 통하지 않는 '우리가 뉘를 받은 자리'는 그 자리에서 직접 푼다(한도 l초).
아래가 다 풀리면 그 자리를 다시 물어 상자로 굳힌다. 한도 안에 못 푼 자리는 막힘으로 적어 두고 넘어가며, 한 바퀴가 끝나면 한도를 세 배로 늘려 다시 돈다. 답은 모두 풀이기(coreZ)의 상자로만 정한다"""
import sys; A,BN,SEC,L0=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_); SEC=float(SEC); lim=float(L0); import json
sys.setrecursionlimit(20000); nw_=e.gi['뉘우춤']; nu=ix['뉘']; OUT_=[[g for g in range(N) if y in src[g] and to[g]>=0] for y in range(len(Sy))]; pre0=collections.Counter(pre); capl=[c-pre0[g] for g,c in enumerate(cap)]; pl=len(pre); ps=' '.join(map(str,pre)); NQ=[0,0,0,0]; TM_=[0.0]*4; QK=os.environ.get('QK','0.0002')
def batch(Q,k):
    t=time.time(); w.write(''.join(f"-60 {y} {pl+len(v)} {ps} {' '.join(map(str,v))} 0 {QK} 20000\n" for y,v in Q)); w.flush(); R_=[(r.readline().split() or ['!'])[0] for _ in Q]; NQ[k]+=len(Q); TM_[k]+=time.time()-t; return R_
def hard(y,v,l,near,k=2):
    t=time.time(); q=ask(y,pre+list(v),l,near)[0]; NQ[k]+=1; TM_[k]+=time.time()-t; return q
def kids(y,v):
    c=collections.Counter(v); return [g for g in OUT_[y] if c[g]<capl[g]]
def add(v,g): return tuple(sorted(v+(g,)))
BLKD={}; ST=collections.Counter(); LV=[]; T0=time.time(); tl=[T0]; FAIL=[]; DEP=[0]
def say():
    if time.time()-tl[0]>15: tl[0]=time.time(); print(f'{tl[0]-T0:4.0f}초 한도 {lim:g} 뉘 푼 것/본 것 {ST["뉘품"]}/{ST["뉘"]} 푼 자리: 상대 {ST["상대품"]} 우리 {ST["우리품"]} 막힌 자리 {len(BLKD)} 지금 깊이 {DEP[0]} 물음 {NQ} 초 {[round(t) for t in TM_]}',flush=True)
class Stop(Exception): pass
def opp(y,v):      # 상대 차례. 참 = 상대가 짐
    if BLKD.get((y,v),0)>=lim: return False
    if time.time()-T0>SEC: raise Stop
    DEP[0]=len(v); say(); K=[(to[g],add(v,g)) for g in kids(y,v)]; ok=True
    if K:
        a=batch(K,1); un=[k for k,q in zip(K,a) if q!='W']
        if any(q=='L' for q in a): ST['상대가 이김']+=1; BLKD[y,v]=1e9; return False
        un.sort(key=lambda k:len(kids(*k)))
        for i,k in enumerate(un):
            if i and batch([k],1)[0]=='W': continue
            if not us(*k): ok=False
            if not ok and FIRST: break
    if ok:
        q=hard(y,v,0.5,1,3)
        if q=='L': ST['상대품']+=1; return True
        ST['굳히기 실패 '+q]+=1
    BLKD[y,v]=lim; return False
def us(y,v):      # 우리 차례. 참 = 우리가 이김
    if BLKD.get((y,v),0)>=lim: return False
    if time.time()-T0>SEC: raise Stop
    if y==nu:
        ST['뉘']+=1; q=hard(y,v,lim*.6,1)
        if q not in 'LW': q=hard(y,v,lim*.4,0)
        if q=='W': ST['뉘품']+=1; return True
        if q=='L': ST['뉘 짐']+=1
        BLKD[y,v]=1e9 if q=='L' else lim; FAIL.append((v,q)); return False
    K=[(to[g],add(v,g)) for g in kids(y,v)]; b=batch([(a,t+(nw_,)) for a,t in K],0); c=[k for k,q in zip(K,b) if q=='L']; a=batch(c,1) if c else []; ok='L' in a
    if not c: ST['바탕 답 없음']+=1
    if not ok:
        for k,q in sorted(zip(c,a),key=lambda z:len(kids(*z[0]))):
            if q!='W' and opp(*k): ok=True; break
    if ok:
        q=hard(y,v,0.5,1,3)
        if q=='W': ST['우리품']+=1; return True
        ST['굳히기 실패 '+q]+=1
    BLKD[y,v]=lim; return False
FIRST=int(os.environ.get('FIRST','0')); y0=int(Y[o.root])
try:
    while True:
        s0=dict(ST); n_=len(FAIL); a=us(y0,()); print(f'== 한 바퀴 끝 {time.time()-T0:.0f}초 한도 {lim:g} 뿌리',a,'이 바퀴에 못 푼 뉘',len(FAIL)-n_,dict(ST),flush=True)
        if a: break
        lim*=3
except Stop: print('시간 다 씀')
print(dict(ST),'막힌 자리',len(BLKD),'못 푼 뉘',len(set(v for v,_ in FAIL)),'물음',NQ,'초',[round(t) for t in TM_]); json.dump([[list(v),q] for v,q in FAIL],open(f'lp/guide2_{os.getpid()}.json','w')); w.close()
