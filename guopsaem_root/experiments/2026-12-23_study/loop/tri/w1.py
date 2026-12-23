"""1단계에서 '면을 받은 쪽이 이긴다'고 놓았을 때(…면 단어는 지는 수라 모두 뺀다): (가) 첫 단어마다 받은 쪽 값 — 하나라도 패면 면=승이 스스로 맞다. (나) 몽이 주는 글자들의 값."""
import sys,collections; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
part=sys.argv[1]; T=float(sys.argv[2]); W=open('dict.txt').read().split(); D=[w for w in W if w[-1] in '몽꾼면']+['둑슨','둑지꽝']; C=Climb('./core','LIVE 300000',tt=6); C.vb=0
from rf import reduce
A,v,S=reduce([w for w in W if w not in set(D)],'면'); print('줄인 판',len(A),'글자',len({s for w in A for s in S[w]}),flush=True)
if part=='x':
    for x in FW: t=time.time(); r=C.solve2(D+[x],T,y=x[-1]); print(x,r,'%.1f'%(time.time()-t),flush=True)
else:
    Z=[]
    for w in W:
        if w[0]=='몽' and w[-1] not in Z and w[-1] not in '몽꾼면': Z.append(w[-1])
    Z=Z[int(part)::2]
    for z in Z: t=time.time(); r=C.solve2(D,T,y=z); print(z,r,'%.1f'%(time.time()-t),flush=True)
dumpq.save(C.L,C.LOG,f'tri/w1_{part}')
