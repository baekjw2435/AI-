"""선택권 상수(쩍 제외)를 넣은 1단계 작은 판에서 첫 단어 묶음별 면의 값."""
import sys,itertools,collections; sys.path[:0]=['.','cross','tri']; from hub6 import *; import dumpq; from clo import closure
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; mode=sys.argv[1]; T=float(sys.argv[2])
val,A,R,G=closure([w for w in W if w not in M|{'꾼둑','둑슨'}],'면',99,{'꾼':'W','둑':'L'},ban='쩍'); fw=[w for w in A if w[0]=='면']; print('작은 판',len(A),'글자',len([s for s in R if s not in val]),'첫 단어',[w[1:] for w in fw],flush=True)
if mode=='info': print('선택권',G); print('승',''.join(s for s in val if val[s]=='W')); print('패',''.join(s for s in val if val[s]=='L'))
D=[w for w in W if w not in A]; C=Climb('./core','LIVE 300000',tt=6); C.vb=0; end=time.time()+T; st=collections.Counter()
Q=[(n,X) for n in range(1,len(fw)+1) for X in itertools.combinations(fw,n)]
if mode=='full': Q=[(len(fw),tuple(fw))]+[(len(fw)-1,tuple(w for w in fw if w!=x)) for x in fw]
W2=[]
for n,X in Q:
    if time.time()>end: print('시간'); break
    r=C.solve2([w for w in FW if w not in X]+[w for w in D if w[0]!='면'],min(end-time.time(),25 if mode=='full' else 2.5)); st[n,r]+=1
    if r!='L' or mode=='full': W2.append((n,r,' '.join(w[1:] for w in X)))
    if mode=='full': print(n,r,'빠진 것',[w[1:] for w in fw if w not in X],flush=True)
print(dict(sorted(st.items()))); 
for x in W2[:30]: print(x)
dumpq.save(C.L,C.LOG,'tri/s1star_'+mode)
