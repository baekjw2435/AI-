import sys; from c2 import *; from dead2 import reduce
D=open('dict.txt').read().split(); mode=sys.argv[1]
if mode=='root':
    W=reduce(D,'면')[1]
    for k in map(int,sys.argv[4:]):
        t=time.time(); p=plan(W,'면',k,float(sys.argv[2]),int(sys.argv[3])); print('모자란 수',k,'가능' if p and p!='time' else ('불가능' if p is None else '시간 초과'),'%.0fs'%(time.time()-t),flush=True)
        if p and p!='time':
            g,n=replay(W,'면',p[0],p[1]); print(' 예약',sorted((y,w) for w,y in p[0]),'고리',p[1],'모자람',p[2],'목표 자리',len(g),'본 자리',n)
            from collections import Counter; print(' ',Counter(y for y,_ in g)); break
else: # A's side: B to move after the first word x is the one to be beaten
    from multiprocessing import Pool
    def f(x):
        W=[w for w in D if w!=x]; v,W,_=reduce(W,x[-1])
        if v!='?': return x,v
        r=[]
        for k in range(0,5):
            p=plan(W,x[-1],k,6,1)
            if p=='time': r.append(f'{k}:시간'); continue
            if p: return x,k,p[2],r
        return x,'>4',r
    with Pool(2) as P:
        for r in P.imap(f,[w for w in D if w[0]=='면' and w not in('면절정쟁','면후란넬')]): print(r,flush=True)
