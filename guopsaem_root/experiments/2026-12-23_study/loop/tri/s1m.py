"""몽에서 출발한 1단계 작은 판(선택권 상수, 쩍 제외). 몽이 주는 글자마다 값. ban으로 상수에서 뺄 글자를 더 고를 수 있다."""
import sys,itertools,collections; sys.path[:0]=['.','cross','tri']; from hub6 import *; import dumpq; from clo import closure
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; part=int(sys.argv[1]); T=float(sys.argv[2]); ban=sys.argv[3]; end=time.time()+T
val,A,R,G=closure([w for w in W if w not in M|{'꾼둑','둑슨'}],'몽',99,{'꾼':'W','둑':'L'},ban=ban); D=[w for w in W if w not in A]
mw=[w for w in W if w[0]=='몽' and w not in M]; 
if part==0: print('작은 판',len(A),'글자',len([s for s in R if s not in val]),'첫 단어',len([w for w in A if w[0]=='면']),'선택권',{s:e for s,e in G.items() if e>1}); print('몽에서 바로 이기는 상수',[w for w in mw if val.get(w[-1])=='L'])
Z=[]
for w in mw:
    if w in A and w[-1] not in Z: Z.append(w[-1])
C=Climb('./core','LIVE 300000',tt=6); C.vb=0; Z=Z[part::3]; o=[]
for z in Z: r=C.solve2(D,max(0.5,(end-time.time())/(len(Z)-Z.index(z))),y=z); o.append(z+r); print(z,r,flush=True)
dumpq.save(C.L,C.LOG,f'tri/s1m_{part}')
