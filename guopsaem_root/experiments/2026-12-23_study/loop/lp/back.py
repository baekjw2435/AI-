"""a형에서 예측대로 둔 대국을 만들고, 깊은 자리부터 거꾸로 풀어 올라가 어디서 막히는지 본다.
지는 쪽(예측)은 끝나지 않는 단어 가운데 아무거나, 이기는 쪽은 예측이 패인 글자로 보낸다. back.py 씨앗 총초 한물음초 첫단어"""
import sys,random,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from acc import EV,NM,G,Sy,acc,W as WW
sd,T,t,w0=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; R=random.Random(sd); U0=NM+G; e=EV(U0,'0'); EX={s:[w for w in WW if s in acc[w] and w not in set(U0)] for s in Sy}; t0=time.time(); f=open(f'lp/back_{sd}.jsonl','a')
def line():
    us=[w0]; y=w0[-1]; v=e(us)
    while len(us)<150:
        o=[w for w in EX[y] if w not in us]
        if not o: break
        if v[y]=='W':
            g=[w for w in o if v[w[-1]]=='L']; g=g or [w for w in o if w[-1]==y]
            if not g: return us,y,'예측 어긋남'
            c=[]
            for w in R.sample(g,min(6,len(g))):
                if e(us+[w])[w[-1]]=='L': c.append(w)
            if not c: return us,y,'예측 어긋남'
            w=R.choice(c)
        else:
            c=[w for w in o if any(x not in us and x!=w for x in EX[w[-1]])]; c2=[w for w in c if not any(not [z for z in EX[x[-1]] if z not in us and z!=x and z!=w] for x in EX[w[-1]] if x not in us and x!=w)]; w=R.choice(c2 or c or o)
        us.append(w); y=w[-1]; v=e(us)
    return us,y,'끝'
n=0
while time.time()-t0<T:
    us,y,why=line(); C=Climb('./core','LIVE 300000;NOISE 3;SEED %d'%(sd+n),tt=16); C.vb=0; best=len(us)+1; tot=0; log=[]
    for d in range(len(us),0,-1):
        if time.time()-t0>T: break
        C.L.sett(t); r=C.L.ask2(U0+us[:d],us[d-1][-1]); tot+=C.L.sec; log.append((d,r,round(C.L.sec,2)))
        if r=='?': break
        best=d
    n+=1; f.write(json.dumps([us,why,best,log],ensure_ascii=False)+'\n'); f.flush(); print(w0,'길이',len(us),why,'| 풀린 가장 얕은 자리',best,'쓴 시간 %.1f'%tot,'마지막 몇 개',log[-6:],flush=True)
    try: C.L.p.kill()
    except Exception: pass
