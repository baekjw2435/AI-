"""supr.py 이름 바탕 : 안 풀린 바탕 자리마다, 쓴 단어 모음이 그 자리에 쏙 들어가는(더 적게 쓴) 풀린 자리와 거꾸로 품는(더 많이 쓴) 풀린 자리가 있는지, 가장 가까운 차이가 몇 개인지 센다"""
import sys,os,collections,random; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); random.seed(1)
un=[x for x in range(n0) if L[x] and V[x]<0]; fam=collections.defaultdict(list); [fam[int(Y[x]),int(R[x])].append(x) for x in un]
Va=np.asarray(V[:n0]); Ya=np.asarray(Y[:n0]); Ra=np.asarray(R[:n0]); tot=collections.Counter(); nn=0; W=len(e.g)
rch=np.zeros(n0,bool); st=[int(o.root)]; rch[st[0]]=1      # 바탕 증명에서 닿는 자리만
P=o.ptr; K0=o.kn
fr=np.array(st)
while len(fr):
    z=np.unique(np.concatenate([K0[P[x]:P[x+1]] for x in fr.tolist()]+[np.zeros(0,K0.dtype)])).astype(int); z=z[~rch[z]]; rch[z]=1; fr=z
print('닿는 자리',int(rch.sum()),'안 푼',len(un))
for (y,r),q in sorted(fam.items(),key=lambda t:-len(t[1]))[:14]:
    s=np.nonzero(rch&(Ya==y)&(Ra==r)&(Va>=0))[0]; ns=len(s); s=s if ns<=30000 else np.random.default_rng(2).choice(s,30000,replace=False); u=random.sample(q,min(150,len(q)))
    col={}; 
    def row(x):
        c=collections.Counter(path(int(x))); return [col.setdefault((g,i),len(col)) for g,k in c.items() for i in range(k)]
    rs=[row(x) for x in s]; ru=[row(x) for x in u]; S=np.zeros((len(rs),len(col)),np.float32); U=np.zeros((len(ru),len(col)),np.float32)
    for i,t in enumerate(rs): S[i,t]=1
    for i,t in enumerate(ru): U[i,t]=1
    I=U@S.T; a=U.sum(1)[:,None]-I; b=S.sum(1)[None]-I      # a: y만 쓴 수, b: x만 쓴 수
    f=lambda m,d: np.where(m,d,99).min(1); sub=f(b==0,a); sup=f(a==0,b); any_=(a+b).min(1); H=lambda v: ' '.join(f'{k}:{(v==k).mean():.0%}' for k in (2,3,4,5,6,8,10,12))
    print(e.S[y],'W' if r else 'L','안 푼',len(q),'푼',ns,'| 덜 쓴 푼 자리까지',H(sub),f'없음 {(sub>12).mean():.0%}','| 더 쓴 푼 자리까지',H(sup),f'없음 {(sup>12).mean():.0%}','| 아무',H(any_),flush=True)
