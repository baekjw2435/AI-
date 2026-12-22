import sys; v,D,mA,T=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); sys.argv=['x','1','1']
from trees import *
U0=frozenset('꾼둑 둑슨 슨몽 몽탄면'.split()); CR=frozenset(['벳짚']); t1=time.time()
for d in range(1,D+1):
    cnt=[int(4e6)]; t0=time.time()
    try: t=find(v[-1],U0|{v},CR,CR,d,random.Random(1),cnt,mA)
    except Lim: print(v,d,'한도 %.0fs'%(time.time()-t0)); break
    if t:
        B=set();A=set();words(t,B,A); print(v,'수',d,'잎',leaves(t),'B',len(B),' '.join(sorted(B)),'| A',len(A),' '.join(sorted(A)),'%.1fs'%(time.time()-t0)); break
    if time.time()-t1>T: print(v,d,'시간'); break
else: print(v,'없음',D)
