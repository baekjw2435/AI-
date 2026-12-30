"""chum.py 이름 바탕 : 볕뉘 뒤 뉘 자리 몇 개를 골라 춤으로 넘긴 뒤(뉘뉘를 안 쓴 채/쓴 채) 춤가락·춤꾼·춤알못 다음 자리를 하나씩 물어 누가 이기는지 본다(도는 계산기를 하나 갈라 쓴다)"""
import sys,os,time,random; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); spl=set(d['sx'].tolist()); random.seed(int(os.environ.get('SEED','1')))
F=[x for x in spl if x<n0 and e.S[Y[x]]=='뉘' and R[x]==1 and L[x] and V[x]<0]; F.sort(key=lambda x:len(path(x))); S=[F[int(len(F)*q)] for q in (0.0,0.25,0.5,0.75,0.99)][:int(os.environ.get('NS','5'))]
pre=[e.gi[w] for w in os.environ['PRE'].split(',')]+[g for w in os.environ.get('BLK','').split(',') if w for g in [e.gi[w]] for _ in e.g[g]]
D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg')
w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); T0=time.time(); LM=float(os.environ.get('LIM','2'))
def ask(y,u,l,c):
    w.write(f"-60 {e.ix[y]} {len(u)} {' '.join(map(str,u))} 0 {l} {20000+c}\n"); w.flush(); t=time.time(); a=r.readline().split(); return a[0]+f'({time.time()-t:.1f})'
for x in S:
    u0=pre+[int(t) for t in path(x)]; print(len(path(x)),' '.join(e.g[g][0] for g in path(x))[-150:],flush=True)
    for nm,ad in (('뉘뉘 안 씀',['뉘우춤']),('뉘뉘 씀',['뉘뉘','뉘우춤'])):
        u=u0+[e.gi[t] for t in ad]; c=0 if len(ad)==1 else 1; res=['춤 '+ask('춤',u,LM,c)]
        for t,y in (('춤가락','락'),('춤꾼','꾼'),('춤알못','못')):
            if time.time()-T0<float(os.environ.get('TT','90')): res.append(t+' 받은 쪽 '+ask(y,u+[e.gi[t]],LM,1-c))
        print('   ',nm,' | '.join(res),flush=True)
w.close()
