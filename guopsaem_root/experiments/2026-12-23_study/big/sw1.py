"""python3 sw1.py 이름 총초 '첫 단어들' t : 단어 하나를 미리 썼을 때 A 패배(L)/승(W)으로 풀리는 단어를 모두 찾는다(진짜 판 바탕)"""
import sys; from hub6 import *; import dumpq
name,tot,X,t=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),float(sys.argv[4])
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; L=C.L; u=U(X); g=[ws for _,ws in L.b.g]
for k in (1,2,3):
    for Y in itertools.combinations(X,k): C.ask(U(Y),t=0.5)
pri='꾼둑 꽝꽝 꽝쇄 둑지꽝 첩첩 춤가락 벅구춤 형틀 균탁 탁객 늠름 뚱보균 톱톱 둑슨 슨몽 몽탄면 객객 균핵균 겅뚱 볕뉘 춤알못'.split(); order=[ws for w in pri for ws in g if w in ws]+[ws for ws in g if ws[0][0]!='면' and not set(ws)&set(pri)]
print('바탕',C.ask(u,t=5),'후보',len(order),flush=True); R={}; last=time.time()
for i,ws in enumerate(order):
    if time.time()-C.T>tot: print('시간 끝',i); break
    r=C.ask(u+[ws[0]],t=t); R[ws[0]]=r
    if r!='?': C.say(i,ws[0]+('(외%d)'%(len(ws)-1) if len(ws)>1 else ''),r,'%.2fs'%L.sec)
    if time.time()-last>300: C.save(name); last=time.time()
C.save(name); print('L:',[w for w in R if R[w]=='L']); print('W:',[w for w in R if R[w]=='W']); print('물음',len(R),collections.Counter(R.values()),'끝')
