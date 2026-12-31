"""bench6.py 이름 바탕 초 목록|@글자수 "OPT;.." : 정해진 자리들(번호 목록)을 같은 M 에서 갈라 묻는다. @k 이면 글자마다 가장 깊은 자리 k곳씩(서로 6 넘게 다른 것)을 고른다. env FAM=글자승패,.. BASEB=이 번호부터의 상자는 안 본다(없음)"""
import sys,os,time,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,LM,ZL,OP=sys.argv[1:6]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=[]
if ZL[0]=='@':
    k=int(ZL[1:])
    for f in os.environ['FAM'].split(','):
        Z=[x for x in range(n0) if Y[x]==e.ix[f[0]] and R[x]==int(f[1]=='W') and L[x] and V[x]<0]; Z.sort(key=lambda x:-len(path(x))); T=[]
        for x in Z:
            c=collections.Counter(path(x))
            if all(sum(((c-d)+(d-c)).values())>6 for _,d in T): T.append((x,c))
            if len(T)>=k: break
        S+=[x for x,_ in T]
else: S=[int(t) for t in ZL.split(',')]
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); ok=0; T0=time.time()
for q in OP.split(';'):
    if q: w.write('-20 '+q+'\n')
for x in S:
    u=pre+[int(t) for t in path(x)]; t=time.time(); w.write(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {LM} {20000+int(R[x])}\n"); w.flush(); a=r.readline().split(); ok+=a[0]!='?'
    print(x,e.S[Y[x]]+'LW'[int(R[x])],'쓴',len(u)-len(pre),a[0],f'{time.time()-t:.1f}초',flush=True)
print('##',OP or '지금 방식','푼',ok,'/',len(S),f'{time.time()-T0:.0f}초',flush=True)
