"""python3 tree.py 총초 잎초 '글자들+쓴단어' ['수순'] : 부분 판 규칙을 쌓은 뒤, 단계별로 어디까지 풀리는지 나무를 그린다.
A 차례: 모든 수를 본다. B 차례: 모든 답을 보고 이기는 답이 있으면 끝, 없으면 가장 유망한 답 몇 개를 더 판다."""
import math; from ask import *
class N:
    def __init__(s,h): s.h=h; s.r='?'; s.p=s.d=9.; s.k=None; s.n=0
def go(q,total,leaf,h0,xa='1 5 1 1',say=True):
    X,e,_=parse(q); L=start(leaf,xa); prep(L,X,e); U=[w for w in FW if w not in X]+e; t0=time.time(); T=lambda: time.time()-t0
    def ev(n):
        n.n+=1; n.r=L.ask2(U+n.h,n.h[-1][-1] if n.h else '면'); p,d=[int(L.last.split(f' {c} ')[1].split()[0]) for c in 'pd']; n.p,n.d=(0,1e9) if n.r=='W' else (1e9,0) if n.r=='L' else (1+math.log2(1+p),1+math.log2(1+d))
    def upd(n):
        if any(k.r=='L' for k in n.k): n.r='W'
        else:
            o=[k for k in n.k if k.r=='?']
            if not o: n.r='L'
            else: n.p=min(k.d for k in o); n.d=sum(k.p for k in o)
        if n.r!='?': n.p,n.d=(0,1e9) if n.r=='W' else (1e9,0)
    def moves(n):
        y=n.h[-1][-1] if n.h else '면'; u=set(U+n.h); o=[]
        for (src,z),ws in L.b.g:
            if L.b.ix[y] in src:
                f=[w for w in ws if w not in u]
                if f: o.append(f[0])
        return o
    root=N(h0); ev(root)
    while root.r=='?' and T()<total:
        path=[root]; n=root
        while n.k: n=min((k for k in n.k if k.r=='?'),key=lambda k:(k.d,k.p)); path.append(n)
        n.k=[N(n.h+[m]) for m in moves(n)]
        for k in n.k:
            ev(k)
            if k.r=='L' or T()>total: break
        for a in reversed(path):
            was=a.r; upd(a)
            if a.r!=was:
                L.ask2(U+a.h,a.h[-1][-1] if a.h else '면')
                if say and len(a.h)<=len(h0)+5: print(f'{T():5.0f}초 ** {" ".join(a.h) or "처음"} → {a.r}',flush=True)
    return root,L,T()
def show(n,ind=0,mx=4):
    for k in sorted(n.k or [],key=lambda k:(k.r!='?',k.d)):
        if k.r=='?': print('  '*ind+k.h[-1],f'{k.p:.0f}/{k.d:.0f}'+('' if k.k else ' (안 폄)')); 
        if k.r=='?' and ind<mx: show(k,ind+1,mx)
    s=[k.h[-1]+k.r for k in (n.k or []) if k.r!='?']
    if s: print('  '*ind+'· 끝난 것:',' '.join(s))
if __name__=='__main__':
    r,L,t=go(sys.argv[3],float(sys.argv[1]),float(sys.argv[2]),sys.argv[4].split() if len(sys.argv)>4 else [])
    print(sys.argv[3],*sys.argv[4:],'→',r.r,'%.0f초'%t,'규칙',L.nb); 
    if r.r=='?': show(r)
