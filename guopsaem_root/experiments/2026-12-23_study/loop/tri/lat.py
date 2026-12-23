"""문이 쓰인 뒤(꾼둑 또는 꾼둑꾼둑 하나·둑슨·슨몽 사용), 몽 진입을 모두 뺀 판 D+에서 면을 받은 쪽의 값. 첫 단어 부분집합별."""
import sys,itertools,collections; sys.path[:0]=['.','cross']; from hub6 import *; import dumpq
g,k,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); W=open('dict.txt').read().split(); E=[w for w in W if w[-1]=='몽']
C=Climb('./core','LIVE 300000',tt=8); C.vb=0; D=E+[g,'둑슨']; A='긍 억 쟁 접시험 혜 착 회객 역첩 겅 대칭 벚 사포구름 플란넬 절정쟁'.split(); end=time.time()+T; st=collections.Counter(); bad={}
for n in range(1,15):
    un=[]
    for X in itertools.combinations(A,n):
        if n>2 and False: continue
        if time.time()>end: break
        # 이미 이기는 부분집합을 품으면 건너뛴다(그 판이 A 승이라고 해서 큰 판도 A 승은 아니지만, 지도용)
        S=['면'+x for x in X]; r=C.ask([w for w in FW if w not in S]+D,'면',2.5 if n<3 else 1.0); st[n,r]+=1
        if r!='L': un.append((''.join(x[0] for x in X),r))
    print(n,{r:c for (m,r),c in st.items() if m==n},' '.join(a+('' if r=='W' else '?') for a,r in un[:60]),flush=True)
    if time.time()>end or n==k: break
dumpq.save(C.L,C.LOG,f'tri/lat_{g}')
