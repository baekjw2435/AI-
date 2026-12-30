"""gen.py 이름 바탕 글자 승패 : 그 글자의 버티는 뿌리 무리에서, 한 자리 아래의 갈래가 풀린 상자가 같은 무리의 다른 자리(같은 갈래)에도 맞는지, 안 맞으면 어느 조건 때문인지 센다"""
import sys,os,collections,struct,subprocess; import numpy as np; PO_=subprocess.Popen; G_,RR=sys.argv[3],int(sys.argv[4]); sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
subprocess.Popen=PO_; nm=lambda g:e.g[g][0]; cap=[len(g) for g in e.g]; PRE_=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ['BLK'].split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
F=[x for x in spl if x<n0 and e.S[Y[x]]==G_ and R[x]==RR and L[x] and V[x]<0]; fs=set(F); PAR=np.concatenate([o.par,d['xpar']]); U=[collections.Counter(PRE_+path(x)) for x in F]; ix={x:i for i,x in enumerate(F)}
xs=d['xs']; b=open(f'lp/{A}.hd','rb'); m0=struct.unpack('<i',b.read(4))[0]; rr=np.frombuffer(b.read(8*m0),np.int32).reshape(-1,2); assert m0==len(xs); N0=int(o.n) if 0 else None; want={}
for (i,bid),x in zip(rr,xs):
    if x<n0: continue
    y=int(x); s=[]
    while y>=n0: s.append(int(np.concatenate([[0]])[0]) if 0 else int(D[y-n0])); y=int(PAR[y])
    if y in fs: want.setdefault(int(bid),[]).append((int(x),y,s[::-1]))
print('무리',len(F),'무리 아래에서 푼 갈래',sum(map(len,want.values())),'그 뿌리',len({t[1] for q in want.values() for t in q}))
out=subprocess.run(['lp/boxget',f'lp/{A}.hd'],input=' '.join(map(str,want)),capture_output=True,text=True).stdout.split('\n'); cov=[]; why=collections.Counter(); n1=collections.Counter(); one=0; tot=0; sz=[]
for l in out:
    t=list(map(int,l.split()))
    if not t: continue
    c=[(t[j],t[j+1],t[j+2]) for j in range(4,len(t),3)]
    for x,y,s in want[t[0]][:1]:
        k=0; s_=collections.Counter(s); sz.append(len(c))
        for j,u in enumerate(U):
            if F[j]==y: continue
            bad=[(g,'있어야' if cap[g]-u[g]-s_[g]<lb else '써야') for g,lb,ub in c if not lb<=cap[g]-u[g]-s_[g]<=ub]; k+=not bad; tot+=1
            for q in bad: why[q]+=1
            if len(bad)==1: n1[bad[0]]+=1; one+=1
        cov.append((k,len(s),t[2]))
a=np.array(cov); print('상자',len(a),'조건 수',np.percentile(sz,[10,50,90]),'다른 자리에 맞는 비율 평균',(a[:,0]/max(1,len(F)-1)).mean().round(4),'분위',np.percentile(a[:,0],[10,50,90,99])); print('조건 하나만 어긋난 비율',one/max(1,tot))
for k in ('있어야','써야'): print(k,sum(v for (g,z),v in why.items() if z==k)/max(1,tot),[(nm(g),round(v/tot,2)) for (g,z),v in why.most_common(400) if z==k][:22])
print('하나만 어긋날 때',[(nm(g),z,round(v/max(1,one),2)) for (g,z),v in n1.most_common(14)])
