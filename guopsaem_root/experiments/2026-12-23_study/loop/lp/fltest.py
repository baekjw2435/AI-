"""어려운 길(hardl)의 지는 쪽 자리들에서 흐름 판정이 되는지. fltest.py 파일번호 총초"""
import sys,json,time; n=sys.argv[1]; T=float(sys.argv[2]); from hub6 import *; from flow2 import *; from naive import NM,G
L=[json.loads(l) for l in open(f'lp/hardl_{n}.jsonl')]; U0=NM+G; C=Climb('./core','LIVE 300000;NOISE 3',tt=16); C.vb=0; t0=time.time(); seen=set(); c=collections.Counter(); tl=[]
P=[(len(us[:d]),us[:d]) for us,e,tr in L for d in range(1,len(us)+1,2)]; P.sort(key=lambda p:-p[0]); R=random.Random(int(n)); R.shuffle(P)
for d,us in P:
    if time.time()-t0>T: break
    k=(frozenset(us),us[-1][-1])
    if k in seen: continue
    seen.add(k); y=us[-1][-1]; C.L.sett(.3); q=C.L.ask2(U0+us,y); t1=time.time(); f=FL2(U0,us); r=f.lp(y,first=False) if y not in f.c else ('닫힘',[],None); dt=time.time()-t1; b=min(d//8*8,40); c[b,'풀이기 '+q,r[0]]+=1; tl.append(dt)
    if r[0]=='증명': print('  증명',d,y,q,'새 자리' if q=='?' else '',flush=True)
    if r[0]=='샘': c[b,'새는 곳 합']+=len(r[1]); c[b,'새는 자리 수']+=1
for k in sorted(c,key=str): print(k,c[k])
print('한 번 평균 %.2f초'%(sum(tl)/len(tl)))
