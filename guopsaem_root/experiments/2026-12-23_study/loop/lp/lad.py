"""~현 23단어 가운데 일부만 살린 판에서 객객 뒤의 객. lad.py 조각 조각수 총초 물음초 첫단어 방식(one|rand:k,k..|but)"""
import sys,time,json,random; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
k,K,T,t,w0,mode=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6]; U0=NM+G+[w0]; B=[w for w in WW if w[-1]=='현' and w not in U0]; t0=time.time(); f=open(f'lp/lad_{w0}.jsonl','a')
if mode=='one': J=[[w] for w in B]
elif mode=='but': J=[[x for x in B if x!=w] for w in B]
else: R=random.Random(mode); J=[sorted(R.sample(B,int(m))) for _ in range(40) for m in mode[5:].split(',')]
C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0
for ks in J[k::K]:
    if time.time()-t0>T: break
    C.L.sett(t); r=C.L.ask2(U0+[w for w in B if w not in ks],w0[-1]); f.write(json.dumps([mode,ks,r,round(C.L.sec,2),C.L.nodes],ensure_ascii=False)+'\n'); f.flush()
