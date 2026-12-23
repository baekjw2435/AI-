"""진짜 판(가정 없음), 문을 막 지난 뒤(꾼둑 둑슨 슨몽 쓰임) 몽을 받은 쪽. 면 첫 단어를 k개만 남기고 묻는다."""
import sys,time,itertools,random; sys.path[:0]=['.','lp']; from hub6 import *
k,T,t,sd=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); C=Climb('./core','LIVE 100000',tt=8); C.vb=0; t0=time.time(); c=collections.Counter(); D=['꾼둑','둑슨','슨몽']; L=list(itertools.combinations(FW,k)); random.Random(sd).shuffle(L); out=[]
for Y in L:
    if time.time()-t0>T: break
    u=[w for w in FW if w not in Y]+D; r=C.ask(u,'몽',t); r2=C.ask(u,'면',t); c[r,r2]+=1
    if r!='W': out.append(''.join(w[1:]+' ' for w in Y)+r+r2)
print(k,'개 남김: (몽, 면)',dict(c),'/',len(L),'%.0f초'%(time.time()-t0),'몽이 W 아닌 것',out[:25])
