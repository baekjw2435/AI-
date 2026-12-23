"""글자 묶음 여러 개를 차례로 막아 본다. pair.py 조각 조각수 총초 물음초 첫단어 기본글자들 이름"""
import sys,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
k,K,T,t,w0,base,nm_=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7]; U0=NM+G+[w0]; us=set(U0); inn=collections.Counter(w[-1] for w in WW if w not in us); h=collections.Counter(w[-1] for i in (1,2,3) for l in open(f'lp/hardl_{i}.jsonl') for w in json.loads(l)[0])
S=[s for s in sorted(inn,key=lambda s:(-h[s],-inn[s],s)) if s not in base][k::K]; t0=time.time(); f=open(nm_,'a'); dn={json.loads(l)[1] for l in open(nm_)}
for s in S:
    if time.time()-t0>T: break
    if s in dn: continue
    C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; C.L.sett(t); d=[w for w in WW if w not in us and w[-1] in s+base]; q=C.L.ask2(U0+d,w0[-1]); f.write(json.dumps([base,s,len(d),q,round(C.L.sec,2),C.L.nodes],ensure_ascii=False)+'\n'); f.flush(); C.L.p.kill(); C.L.p.wait()
