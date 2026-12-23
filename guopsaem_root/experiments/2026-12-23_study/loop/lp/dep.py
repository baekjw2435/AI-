"""N판 k형의 작은 판들(실제로 둘 수 있는 줄에서 뽑음)에서 글자마다 승패가 몇 단어에 달려 있는가. 표본 모으기"""
import sys,random,time,json; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,Sy,acc,W as WW
U0=NM+G+['꾼둑꾼둑']; rnd=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); out=sys.argv[3]; EX={s:[w for w in WW if s in acc[w] and w not in set(U0)] for s in Sy}
C=Climb('./core','LIVE 300000;NOISE 3',tt=10); C.vb=0; t0=time.time(); f=open(out,'a'); n=u=0
Q=[y for y in '객첩름균락탁겅뚱쇄벽급현촉척덕륜긍득맹창' if y in C.L.b.ix]
while time.time()-t0<T:
    y=rnd.choice(Sy); us=set(); L=rnd.choice([10,20,30,45,60,80])
    for _ in range(L):
        o=[w for w in EX[y] if w not in us]
        if not o: y=rnd.choice(Sy); continue
        w=rnd.choice(o); us.add(w); y=w[-1]
    for z in rnd.sample(Q,6):
        C.L.sett(.25); r=C.L.ask2(U0+sorted(us),z); n+=1; u+=r=='?'; f.write(json.dumps([z,r,sorted(us)],ensure_ascii=False)+'\n')
f.close(); print('물음',n,'모름',u)
