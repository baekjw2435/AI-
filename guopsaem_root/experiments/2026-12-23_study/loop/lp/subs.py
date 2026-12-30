"""subs.py 이름 바탕 글자 승패 : 이번에 푼 자리의 상자가 같은 글자의 다른 자리에 맞는 비율을, 쓴 단어 모음이 서로 품는 관계(더 쓴 쪽·덜 쓴 쪽·엇갈림)와 차이별로 센다"""
import sys,os,collections,struct,subprocess; import numpy as np; PO_=subprocess.Popen; G_,RR=sys.argv[3],int(sys.argv[4]); sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
subprocess.Popen=PO_; nm=lambda g:e.g[g][0]; cap=np.array([len(g) for g in e.g]); PRE_=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
xs=d['xs']; b=open(f'lp/{A}.hd','rb'); m0=struct.unpack('<i',b.read(4))[0]; rr=np.frombuffer(b.read(8*m0),np.int32).reshape(-1,2); assert m0==len(xs)
yy=e.ix[G_]; own={int(x):int(q[1]) for q,x in zip(rr,xs) if x<n0 and Y[x]==yy and R[x]==RR and V[x]==RR}; un=[x for x in range(n0) if Y[x]==yy and R[x]==RR and L[x] and V[x]<0]
print('푼 바탕 자리',len(own),'안 푼 자리',len(un))
rng=np.random.default_rng(3); X=list(own); X=list(rng.choice(X,min(len(X),400),replace=False)) if X else []; N=X+un
def used(x):
    a=np.zeros(len(cap),np.int8)
    for g in PRE_+list(path(x)): a[g]+=1
    return a
A_=np.array([used(int(x)) for x in N]); q=collections.defaultdict(list); [q[own[int(x)]].append(i) for i,x in enumerate(X)]
out=subprocess.run(['lp/boxget',f'lp/{A}.hd'],input=' '.join(map(str,q)),capture_output=True,text=True).stdout.split('\n'); C=collections.defaultdict(lambda:[0,0,0.,0.])
for l in out:
    t=list(map(int,l.split()))
    if not t: continue
    c=np.array(t[4:]).reshape(-1,3); g,lb,ub=c.T; fr=cap[g][None]-A_[:,g]; lo=(fr<lb).sum(1); hi=(fr>ub).sum(1)
    for i in q[t[0]]:
        if lo[i] or hi[i]: C['자기에게 안 맞음',0][0]+=1; continue
        df=A_-A_[i]; p=(df>0).sum(1); m=(df<0).sum(1)
        for j in range(len(N)):
            if j==i: continue
            k=('더 쓴 쪽' if not m[j] else '덜 쓴 쪽' if not p[j] else '엇갈림',min(9,int(p[j]+m[j]))); r=C[k]; r[0]+=1; r[1]+=not lo[j] and not hi[j]; r[2]+=lo[j]; r[3]+=hi[j]
for k,r in sorted(C.items(),key=str): print(k,'짝',r[0],'맞음',r[1],f'{r[1]/r[0]:.1%} 있어야 {r[2]/r[0]:.1f} 써야 {r[3]/r[0]:.1f}')
