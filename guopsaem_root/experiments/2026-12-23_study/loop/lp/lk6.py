"""lk6.py 이름 바탕 글자 뒤따를단어들(쉼표) 초 : 버티는 자리 몇 곳에서 그 단어들을 낸 다음 자리의 '남은 답마다' 이기고 지는지 묻는다"""
import sys,os,time,random,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl,eng
A,BN,G_,WD,LM=sys.argv[1:6]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); random.seed(int(os.environ.get('SEED','1'))); cap=[len(g) for g in e.g]; yy=e.ix[G_]; rr=int(os.environ.get('RR','1'))
Z=[x for x in range(n0) if Y[x]==yy and R[x]==rr and L[x] and V[x]<0]; random.shuffle(Z); pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); T0=time.time(); c=collections.defaultdict(lambda:[0,0,0,0.]); ns=0
if os.environ.get('NEAR')=='1': w.write(f'-20 PNS 0\n-20 NEAR 1\n-20 NRT {LM}\n')
for x in Z[:int(os.environ.get('NM','8'))]:
    if time.time()-T0>float(os.environ.get('TT','90')): break
    u=pre+[int(t) for t in path(x)]; y=yy
    for q in WD.split(',') if WD!='-' else []: g=e.gi[q]; u=u+[g]; y=e.ix[e.g[g][0][-1]]
    cu=collections.Counter(u)
    if any(v>cap[g] for g,v in cu.items()): continue
    ns+=1; row=''
    for g,ws in enumerate(e.g):
        if cu[g]>=cap[g] or e.S[y] not in eng.acc[ws[0]]: continue
        t=time.time(); w.write(f"-60 {e.ix[ws[0][-1]]} {len(u)+1} {' '.join(map(str,u+[g]))} 0 {LM} 20000\n"); w.flush(); a=r.readline().split()[0]; q=c[ws[0]]; q[0]+=1; q[1]+=a=='L'; q[2]+=a=='W'; q[3]+=time.time()-t
        if a!='W': row+=f' {ws[0]}:{a}'
    print('자리',ns,'상대가 이기지 않는 답:',row,flush=True)
w.close(); [print('  ',k,'물음',a[0],'이 답으로 이김',a[1],'짐',a[2],'초',round(a[3],1)) for k,a in sorted(c.items(),key=lambda t:-t[1][3])[:14]]
