import sys; H=sys.argv[1].split(','); K=int(sys.argv[2]); secs=float(sys.argv[3]); cand=sys.argv[4].split(',') if len(sys.argv)>4 else None
from goals import *; from multiprocessing import Pool
def f(r):
    U=set(H)|{r}; W=[w for w in D if w not in U]; v,W,_=reduce(W,r[-1])
    if v!='?': return r,v,'',''
    pr,go=pred(r[-1],U); 
    if pr not in('패',): return r,'예측 '+pr,'',''
    tm=[]
    for k in range(K+1):
        p=plan(W,r[-1],k,secs,1)
        if p=='time': tm.append(k); continue
        if p: g=replay(W,r[-1],p[0],p[1])[0]; return r,f'모자람 {k}',''.join(p[2]),[(y,pred(y,U|V)[0]) for y,V in sorted(g,key=lambda t:len(t[1]))[:6]],f'시간초과 k={tm}'
    return r,f'>{K}',f'시간초과 k={tm}',''
if __name__=='__main__':
    s=H[-1][-1]; R=cand or [w for w in D if w[0] in (s,conv(s)) and w not in H]
    with Pool(3) as p:
        for x in p.imap_unordered(f,R): print(*x,flush=True)
