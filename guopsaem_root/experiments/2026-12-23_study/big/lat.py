"""python3 lat.py 이름 총초 '미리' '글자들' t목록 최대크기 : 부분집합을 크기순으로, 못 푼 것은 다음 t에서 다시"""
import sys; from hub6 import *; import dumpq
name,tot,D,X=sys.argv[1],float(sys.argv[2]),sys.argv[3].split(),sys.argv[4].split(); TL=[float(x) for x in sys.argv[5].split(',')]; KM=int(sys.argv[6])
C=Climb('./core','LIVE 60000',tt=8); C.vb=0; res={}
for t in TL:
    for k in range(1,KM+1):
        c=collections.Counter(); bad=[]; t0=time.time()
        for Y in itertools.combinations(X,k):
            if time.time()-C.T>tot: break
            r=res.get(Y) or C.ask(U(Y,D),t=t)
            if r!='?': res[Y]=r
            else: bad.append(''.join(Y))
            c[r]+=1
        C.say('t',t,'크기',k,dict(c),'%.0fs'%(time.time()-t0),'상자',C.L.nb,' '.join(bad)[:400])
        C.LOG and C.save(name)
C.say('끝')
