"""글자를 여러 개 한꺼번에 막은 판. knock2.py 씨앗 총초 물음초 첫단어 : k개를 무작위로(자주 나온 40글자 중) 막는다"""
import sys,time,json,random; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
sd,T,t,w0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; U0=NM+G+[w0]; us=set(U0); R=random.Random(sd)
h=collections.Counter(w[-1] for i in (1,2,3) for l in open(f'lp/hardl_{i}.jsonl') for w in json.loads(l)[0]); S=[s for s,_ in h.most_common(40)]; t0=time.time(); f=open(f'lp/knock2_{w0}.jsonl','a')
while time.time()-t0<T:
    k=R.choice([2,4,6,8,12]); B=sorted(R.sample(S,k)); C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; C.L.sett(t); d=[w for w in WW if w not in us and w[-1] in B]; q=C.L.ask2(U0+d,w0[-1]); f.write(json.dumps([k,''.join(B),len(d),q,round(C.L.sec,2),C.L.nodes],ensure_ascii=False)+'\n'); f.flush(); C.L.p.kill(); C.L.p.wait()
