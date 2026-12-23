import sys,itertools,collections; sys.path[:0]=['.','cross','tri']; from hub6 import *; import dumpq; from clo import closure
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; mode=sys.argv[1]; T=float(sys.argv[2]); end=time.time()+T
val,A,R,G=closure([w for w in W if w not in M|{'꾼둑','둑슨'}],'면',99,{'꾼':'W','둑':'L'},ban='쩍'); fw=[w for w in A if w[0]=='면']; D=[w for w in W if w not in A and w[0]!='면']; U=lambda X:[w for w in FW if w not in X]+D
C=Climb('./core','LIVE 300000',tt=6); C.vb=0; st=collections.Counter()
if mode=='pairs':
    for n in (1,2,3):
        o=[]
        for X in itertools.combinations(fw,n):
            if time.time()>end: break
            r=C.ask(U(X),'면',1.2); st[n,r]+=1
            if r!='L': o.append('+'.join(w[1:] for w in X)+r)
        print(n,{r:st[n,r] for r in 'LW?'},' '.join(o[:40]),flush=True)
if mode=='first':  # 첫 단어를 모두 남기고 각 첫 단어 뒤 B의 값
    for x in fw: r=C.ask(U([w for w in fw if w!=x]),x[-1],T/len(fw)); print(x,'뒤 받은 쪽',r,flush=True)
if mode=='mong':
    for z in '름형괘척맛윤탁틀혜톡똑': r=C.ask(U(fw),z,T/11); print(z,r,end=' ',flush=True)
dumpq.save(C.L,C.LOG,'tri/s1b_'+mode)
