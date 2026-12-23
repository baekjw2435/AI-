"""문이 쓰인 뒤(꾼둑·둑슨·슨몽 사용)의 D판에서 몽 단어들이 주는 글자의 값. 첫 단어 17개는 다 남음(이른 자리)."""
import sys; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
k,n,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); W=open('dict.txt').read().split(); E=[w for w in W if w[-1]=='몽']
C=Climb('./core','LIVE 900000',tt=8); C.vb=0; base=E+['꾼둑','둑슨']; Z=[]
for w in W:
    if w[0]=='몽' and w[-1] not in Z and w[-1]!='몽': Z.append(w[-1])
print(len(Z),''.join(Z)) if k==0 else None
for z in Z[k::n]:
    t=time.time(); r=C.ask(base,z,T); print(z,r,'%.1f'%(time.time()-t),[w for w in W if w[0]=='몽' and w[-1]==z],flush=True)
dumpq.save(C.L,C.LOG,f'tri/t1_{k}')
