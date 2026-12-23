"""1단계 판 D1: 문을 한 번 쓴 뒤. 가정(정리 Z): 꾼=승, 둑=패. 그래서 '…꾼' 단어는 지는 수라 모두 빼고, 둑은 나갈 단어를 빼서 패로 만든다. 몽 진입은 모두 뺀다."""
import sys,itertools,collections; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
name,T,what=sys.argv[1],float(sys.argv[2]),sys.argv[3]; W=open('dict.txt').read().split(); D=[w for w in W if w[-1] in '몽꾼']+['둑슨','둑지꽝']
C=Climb('./core','LIVE 300000',tt=8); C.vb=0; end=time.time()+T; A='긍 억 쟁 접시험 혜 착 회객 역첩 겅 대칭 벚 사포구름 플란넬 후란넬 절정쟁 벨벳 흉'.split()
if what=='climb':
    for n in range(1,18):
        S=['면'+x for x in A[:n]]; t=time.time(); r=C.solve2([w for w in FW if w not in S]+D,min(25,max(1,end-time.time()))); print(n,A[n-1],r,'%.1f'%(time.time()-t),C.L.nb,flush=True)
        if time.time()>end: break
if what=='pairs':
    st=collections.Counter()
    for n in (1,2,3):
        for X in itertools.combinations(A[:12],n):
            if time.time()>end: break
            S=['면'+x for x in X]; r=C.ask([w for w in FW if w not in S]+D,'면',2); st[n,r]+=1
            if r!='L': print(n,X,r,flush=True)
    print(dict(st))
if what=='mong':
    Z=[]
    for w in W:
        if w[0]=='몽' and w[-1] not in Z and w[-1] not in '몽꾼': Z.append(w[-1])
    for z in Z:
        r=C.ask(D,z,max(0.5,min(2.2,end-time.time()))); print(z+':'+r,end=' ',flush=True)
dumpq.save(C.L,C.LOG,'tri/'+name)
