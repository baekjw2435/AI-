"""cov.py 이름 1 증명서 0 - 바탕 살릴단어 묶음 : 표준입력 자리마다 그 묶음에서 자리를 덮는 상자와 답을 센다"""
import sys,pickle
W=[w for w in sys.argv[7].split(',') if w]; s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert0); cnt={g:len(pf.ws[g]) for g in {gi[w] for w in W}}; pre=collections.Counter(pf.pre); pre.subtract(cnt); av0=cap.copy(); np.subtract.at(av0,list(pre.elements()),1)
sets={'증명서':(pf.Y,pf.R,pf.CS)}
for f in sys.argv[8].split(','): y,r,c,k=pickle.load((open(f'lp/{f}.pkl','rb') if os.path.exists(f'lp/{f}.pkl') else lzma.open(f'lp/{f}.lib.xz'))); sets[f]=(y,r,c)
for l in sys.stdin:
    if not l.strip(): continue
    a=l.split(); y=B.ix[a[0]]; av=av0.copy(); [av.__setitem__(gi[w],av[gi[w]]-1) for w in (a[1].split(',') if len(a)>1 else [])]
    for n,(Y,R,CS) in sets.items():
        o=[]; near=[]
        for i,(yy,r,c) in enumerate(zip(Y,R,CS)):
            if yy!=y: continue
            x=np.frombuffer(c,dtype='<u4'); g=x&0xffff; v=av[g]; bad=(v<(x>>16&255))|(v>(x>>24)); k=int(bad.sum())
            if k==0: o.append('LW'[r])
            elif k==1: near.append(('LW'[r],B.g[int(g[bad][0])][0],int(v[bad][0]),int(x[bad][0]>>16&255),int(x[bad][0]>>24)))
        print(a[0],a[1][-30:] if len(a)>1 else '',n,collections.Counter(o),'하나 어긋남',near[:4])
