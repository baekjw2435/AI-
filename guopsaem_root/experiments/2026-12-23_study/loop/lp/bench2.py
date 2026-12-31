"""bench2.py 이름 바탕 초 번호들(쉼표) 동시수 "설정1" "설정2" … : 지금 M 을 한 번 갈라 얼려 두고(B), 설정×자리마다 B 를 다시 갈라 새 상태에서 묻는다. 설정은 "PNS 0;NEAR 1;NRT 30" 꼴"""
import sys,os,time,collections,threading,queue; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,LM,ZL,K=sys.argv[1:6]; OPS=sys.argv[6:]; LM=float(LM); e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=[int(t) for t in ZL.split(',')]
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'
def pair(tag): os.mkfifo(D+tag+'i'); os.mkfifo(D+tag+'o'); return D+tag+'i',D+tag+'o'
a,b=pair('B'); open(f'lp/{A}.dbg.t','w').write(f'{a} {b}\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); Bw=open(a,'w'); Br=open(b); os.unlink(a); os.unlink(b); print(Br.readline().strip(),flush=True); lk=threading.Lock(); J=queue.Queue(); res={}
for j,op in enumerate(OPS):
    for x in S: J.put((j,x))
def run(k):
    while True:
        try: j,x=J.get_nowait()
        except queue.Empty: return
        with lk:
            a,b=pair(f'{j}_{x}'); Bw.write(f'-70 {a} {b}\n'); Bw.flush(); w=open(a,'w'); r=open(b); os.unlink(a); os.unlink(b); Br.readline()
        r.readline(); u=pre+[int(t) for t in path(x)]
        for q in OPS[j].split(';'):
            if q: w.write('-20 '+q+'\n')
        t=time.time(); w.write(f"-60 {Y[x]} {len(u)} {' '.join(map(str,u))} 0 {LM} {20000+int(R[x])}\n"); w.flush(); q=r.readline().split(); res[j,x]=(q[0],time.time()-t); w.close(); r.close()
        if all((j,z) in res for z in S): print(f'{OPS[j][32:]:<30}',' '.join(f'{res[j,z][0]}{res[j,z][1]:.0f}' for z in S),'| 푼',sum(res[j,z][0]!='?' for z in S),'합',f'{sum(res[j,z][1] for z in S):.0f}초',flush=True)
T=[threading.Thread(target=run,args=(k,)) for k in range(int(K))]; [t.start() for t in T]; [t.join() for t in T]
