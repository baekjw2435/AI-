"""a형에서 단어를 무작위로 r 비율만큼 빼고 푸는 시간. scale.py 씨앗 총초 물음초 첫단어 [풀이기] [옵션] [비율,비율..]
판은 (첫단어, 비율, 번호)로만 정해지므로 풀이기·옵션을 바꿔도 같은 판을 잰다. 매 판마다 새 풀이기를 켠다."""
import sys,random,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,Sy,acc,W as WW
sd,T,t,w0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; exe=sys.argv[5] if len(sys.argv)>5 else './core'; opt=sys.argv[6] if len(sys.argv)>6 else ''; RT=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else [.03,.06,.09,.12,.16,.2]
U0=NM+G+[w0]; AL=sorted(w for w in WW if w not in set(U0)); t0=time.time(); f=open(f'lp/scale_{sd}.jsonl','a'); D=collections.defaultdict(list); n=0
while time.time()-t0<T:
    for r in RT:
        if time.time()-t0>T: break
        R=random.Random('%s|%s|%d'%(w0,r,n)); us=R.sample(AL,int(r*len(AL))); C=Climb(exe,'LIVE 300000;NOISE 3;SEED 1;'+opt,tt=18); C.vb=0; C.L.sett(t); q=C.L.ask2(U0+us,w0[-1]); D[r].append((q,round(C.L.sec,2),C.L.nodes,n)); f.write(json.dumps([w0,r,n,q,C.L.sec,C.L.nodes,exe,opt],ensure_ascii=False)+'\n'); f.flush(); C.L.p.kill(); C.L.p.wait()
    n+=1
for r in sorted(D): x=D[r]; print(w0,exe,opt,'뺀 비율',r,'표본',len(x),'풀림',sum(a[0]!='?' for a in x),{k:sum(a[0]==k for a in x) for k in 'WL'},'시간',[(a[3],a[0],a[1]) for a in x])
