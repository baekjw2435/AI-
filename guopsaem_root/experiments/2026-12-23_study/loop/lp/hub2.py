"""거점 하나(z)를 막은 a형에서, 다른 거점 y의 나가는 단어가 쓰인 경우마다 y의 승패. hub2.py 막을글자들 y 물음초 총초 나눔 몇째"""
import sys,time,itertools; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G,Sy
z,y,q,T,n,k=sys.argv[1].strip('-'),sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); ban=[w for w in WW if w[-1] in z and w not in NM]
B=list(dict.fromkeys(NM+G+ban)); ex=[w for w in WW if y in acc[w] and w not in B]
e=Eng(B,'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); e.sett(q); t0=time.time()
S=[s for r in range(len(ex)+1) for s in itertools.combinations(ex,r)] if len(ex)<=5 else [()]+[(w,) for w in ex]
for s in S[k::n]:
    if time.time()-t0>T: print('시간'); break
    r=e.ask2(list(s),y); print(f'{y} 쓴 것 [{" ".join(s)}] → {r} {e.sec:.1f}초',flush=True)
e.p.kill()
