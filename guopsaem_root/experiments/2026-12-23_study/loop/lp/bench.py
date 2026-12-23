"""scale.py의 정해진 판들을 풀이기·옵션별로 잰다. bench.py 풀이기 옵션 물음초 총초 비율:번호,비율:번호.. [첫단어]"""
import sys,random,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW
exe,opt,t,T,L=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5].split(','); w0=sys.argv[6] if len(sys.argv)>6 else '첩첩'; U0=NM+G+[w0]; AL=sorted(w for w in WW if w not in set(U0)); t0=time.time(); o=[]
for x in L:
    if time.time()-t0>T: o.append(x+' 안 함'); continue
    r,n=x.split(':'); r=float(r); us=random.Random('%s|%s|%d'%(w0,r,int(n))).sample(AL,int(r*len(AL))); C=Climb(exe,'LIVE 300000;NOISE 3;SEED 1;'+opt,tt=18); C.vb=0; C.L.sett(t); q=C.L.ask2(U0+us,w0[-1]); o.append('%s %s %.1f초 %.2fM'%(x,q,C.L.sec,C.L.nodes/1e6)); C.L.p.kill(); C.L.p.wait()
print(exe,opt,'|',' | '.join(o),flush=True)
