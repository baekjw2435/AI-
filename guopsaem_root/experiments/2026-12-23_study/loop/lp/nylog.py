"""nylog.py 이름 바탕 : 물어 본 잎이 풀렸는지를 '남은 말'로 맞히는 작은 로지스틱. 한 곳씩 빼고 재어 (ㄱ) 가까움 비만 (ㄴ) 남은 말만 (ㄷ) 둘 다 를 견주고, 모든 잎의 점수를 lp/이름.nyfs 에 적는다"""
import sys,os,json,collections,re; sys.path[:0]=['.','lp','cross']; import hl
import numpy as np
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); N=len(e.g); S=e.S
def vec(p): v=np.zeros(N); np.add.at(v,np.array([int(t) for t in p]),1); return v
W=sorted({int(m[1]) for m in re.finditer(r' 뉘 1 \d+ \| 잎 훑기 (\d+) (\S)',open('lp/night9.log',errors='replace').read())}); U=[json.loads(l) for l in open(f'lp/{A}.one')]; no=set(open('lp/nyleaf.no').read().split()); tr=collections.Counter(open('lp/nyleaf.try').read().split())
PN={}
for l in open('lp/nyleaf.pn'): q=l.split(); PN.setdefault(q[0],q)           # 첫 물음의 값(풀린 것도 첫 물음에서 안 풀렸으면 있다)
CH='면뻑긍쟁'; U=[d for d in U if any(q[3][0]=='뉘' for q in d[5])]; u=[d for d in U if S[d[1]] in CH and str(d[0]) not in no and d[0] not in W]; asked=[d for d in u if tr[str(d[0])]>0]
ids=W+[d[0] for d in asked]; y=np.array([1]*len(W)+[0]*len(asked)); X=np.array([vec(path(x)) for x in ids]); let=np.array([[S[int(Y[x])]==c for c in CH] for x in ids],float)
sd=X.std(0); k=np.nonzero(sd>0.2)[0]; F=np.hstack([(X[:,k]>0).astype(float),let]); mu=F.mean(0); F-=mu; r=np.array([np.log((int(PN[str(x)][2])+1)/(int(PN[str(x)][1])+1)) if str(x) in PN else np.nan for x in ids]); med=np.nanmedian(r); r0=np.where(np.isnan(r),med,r)
CR=[l.split() for l in open(f'lp/{A}.crits')]; open(f'lp/{A}.cpt.t','w').write(''.join(json.dumps([int(c[0]),int(Y[int(c[0])]),int(R[int(c[0])]),[int(t) for t in path(int(c[0]))]])+'\n' for c in CR if c[1]!='뉘' and int(c[0])<len(Y))); os.replace(f'lp/{A}.cpt.t',f'lp/{A}.cpt')      # 뉘 말고 다른 길목의 자리(nylite.py 가 짧게 묻는다)
def fit(F,y,l2):
    w=np.zeros(F.shape[1]); b=np.log(y.mean()/(1-y.mean()))
    for _ in range(25):
        p=1/(1+np.exp(-(F@w+b))); g=F.T@(p-y)+l2*w; gb=(p-y).sum(); s=p*(1-p); H=(F.T*s)@F+l2*np.eye(len(w)); hb=F.T@s; w_=np.linalg.solve(np.block([[H,hb[:,None]],[hb[None],np.array([[s.sum()+1e-6]])]]),np.append(g,gb)); w=w-w_[:-1]; b=b-w_[-1]
    return w,b
def auc(s,y): a,b=s[y==1],s[y==0]; return ((a[:,None]>b).mean()+0.5*(a[:,None]==b).mean())
print('푼 잎',len(W),'안 풀린 물은 잎',len(asked),'쓰는 말',len(k),'가까움 비 있는 푼 잎',int((~np.isnan(r[:len(W)])).sum()))
ok=~np.isnan(r); print('가까움 비만',round(auc(r[ok],y[ok]),3) if y[ok].sum() else '-','(값 있는 것만)')
best=None
for l2 in (3,10,30):
    s=np.zeros(len(y))
    for f in range(len(y)) if len(y)<120 else range(60):
        t=np.arange(len(y))%60==f if len(y)>=120 else np.arange(len(y))==f
        w,b=fit(F[~t],y[~t],l2); s[t]=F[t]@w+b
    a=auc(s,y); z=s/s.std()+(r0-med)/r0.std(); m=ok; print('l2',l2,'남은 말만',round(a,3),'값 있는 것만: 말',round(auc(s[m],y[m]),3),'합',round(auc(z[m],y[m]),3)); best=max(best or (0,0),(a,l2))
w,b=fit(F,y,best[1]); q=np.argsort(-abs(w[:len(k)]))[:16]; print('쓴 말이면 +:',' | '.join(f'{e.g[k[i]][0]} {w[i]:+.2f}' for i in q),'글자',dict(zip(CH,np.round(w[len(k):],2))))
out=[(x:=d[0],float(np.append((vec(path(x))[k]>0),[S[d[1]]==c for c in CH]).astype(float)@w-mu@w+b)) for d in U if S[d[1]] in CH]; open(f'lp/{A}.nyfs','w').write(''.join(f'{x} {v:.3f}\n' for x,v in out)); print('적음',len(out),'점수 높은 안 물은 잎',sum(v>b+1 and tr[str(x)]==0 for x,v in out))
