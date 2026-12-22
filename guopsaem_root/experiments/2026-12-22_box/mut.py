"""검사기가 틀린 증명서를 걸러내는지: 숫자 하나를 바꾼 증명서 300개"""
import random,sys; sys.dont_write_bytecode=True; from bx import *; from cert import *
from bx import B as Bd
W=pairW({nm(c) for c in '긍,혜,객'.split(',')}); b=Bd(W,'면'); G=[ws for _,ws in b.g]; L=open('c1.txt').read().split('\n'); rng=random.Random(5); rej=acc=0; import time; t=time.time()
while time.time()-t<40 and rej+acc<150:
    M=L[:]; i=rng.randrange(1,len(M)-1); a,_,k=M[i].partition('|'); a=a.split(); kind=rng.randrange(3)
    if kind==0: a[2]=str(1-int(a[2]))                      # 결과 뒤집기
    elif kind==1 and len(a)>4: del a[rng.randrange(4,len(a))]; a[3]=str(len(a)-4)   # 조건 하나 빼기
    else:
        ks=k.split()
        if not ks: continue
        del ks[rng.randrange(len(ks))]; k=' '.join(ks)       # 답 하나 빼기
    M[i]=' '.join(a)+' |'+' '+k; open('cm.txt','w').write('\n'.join(M))
    try: check(W,G,b.S,'cm.txt','면',[],0,conv); acc+=1; print('통과?',kind,i,M[i][:60])
    except AssertionError as e: rej+=1
print('거절',rej,'통과',acc)
