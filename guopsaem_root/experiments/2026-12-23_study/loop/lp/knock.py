"""a형에서 글자 s로 끝나는 단어를 모두 뺀 판(=s에 못 들어감)에서 첫단어 뒤가 풀리는지. knock.py 조각 조각수 총초 물음초 첫단어 [함께 막을 글자들]"""
import sys,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
k,K,T,t,w0=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; more=sys.argv[6] if len(sys.argv)>6 else ''; U0=NM+G+[w0]; us=set(U0)
h=collections.Counter(w[-1] for i in (1,2,3) for l in open(f'lp/hardl_{i}.jsonl') for w in json.loads(l)[0]); inn=collections.Counter(w[-1] for w in WW if w not in us)
S=sorted(inn,key=lambda s:(-h[s],-inn[s],s)); S=[s for s in S if s not in more][k::K]; t0=time.time(); f=open('lp/knock_%s%s.jsonl'%(w0,more),'a')
done={json.loads(l)[0] for l in open(f.name)}
for s in S:
    if s in done: continue
    if time.time()-t0>T: break
    C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; C.L.sett(t); d=[w for w in WW if w not in us and w[-1] in s+more]; q=C.L.ask2(U0+d,w0[-1]); f.write(json.dumps([s,inn[s],h[s],q,round(C.L.sec,2),C.L.nodes],ensure_ascii=False)+'\n'); f.flush(); C.L.p.kill(); C.L.p.wait()
