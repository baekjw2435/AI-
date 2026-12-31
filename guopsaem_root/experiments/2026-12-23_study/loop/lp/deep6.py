"""deep6.py 이름 바탕 글자 승패(W/L) 초 몇곳 "OPT;.." : 단어를 가장 많이 쓴 버티는 자리부터(서로 6 넘게 다른 것만) 오래 묻는다. env WD=뒤따를단어들(쉼표) FROM=건너뛸 수"""
import sys,os,time,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,G_,WL,LM,NM,OP=sys.argv[1:8]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); rr=int(WL=='W'); yy=e.ix[G_]
Z=[x for x in range(n0) if Y[x]==yy and R[x]==rr and L[x] and V[x]<0]; Z.sort(key=lambda x:-len(path(x))); S=[]
for x in Z:
    c=collections.Counter(path(x))
    if all(sum(((c-d)+(d-c)).values())>6 for _,d in S): S.append((x,c))
S=S[int(os.environ.get('FROM','0')):][:int(NM)]; print('버티는 자리',len(Z),'고른 것',len(S),flush=True)
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); print(r.readline().strip(),flush=True)
for q in OP.split(';'):
    if q: w.write('-20 '+q+'\n')
for x,c in S:
    u=pre+[int(t) for t in path(x)]; y=yy; n=len(u)-len(pre); r2=rr
    for q in os.environ.get('WD','').split(','):
        if q: g=e.gi[q]; u=u+[g]; y=e.ix[e.g[g][0][-1]]; r2=0
    t=time.time(); w.write(f"-60 {y} {len(u)} {' '.join(map(str,u))} 0 {LM} {20000+r2}\n"); w.flush(); a=r.readline().split(); q=a[a.index('N')+1:] if 'N' in a else ''
    print(x,'쓴',n,e.S[y],'짐작','W' if r2 else 'L','→',a[0],f'{time.time()-t:.1f}초',q,'…'+' '.join(e.g[g][0] for g in path(x)[-6:]),flush=True)
