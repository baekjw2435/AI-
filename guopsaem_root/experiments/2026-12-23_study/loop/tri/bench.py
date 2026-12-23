"""풀이기 비교: 선택권 상수판(1단계)의 쌍 45개를 새 풀이기 하나로 차례로, 물음당 t초. 옵션별 풀린 수."""
import sys,itertools,time; sys.path[:0]=['.','cross','tri']; from hub6 import *; from clo import closure
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; exe,opt,T,t=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); val,A,R,G=closure([w for w in W if w not in M|{'꾼둑','둑슨'}],'면',99,{'꾼':'W','둑':'L'},ban='쩍'); D=[w for w in W if w not in A]; F1=[w for w in W if w in A and w[0]=='면']
C=Climb(exe,'LIVE 300000;'+opt,tt=6); C.vb=0; t0=time.time(); res={'W':0,'L':0,'?':0}; nn=0; q=[]
for k in (1,2,3):
    for Y in itertools.combinations(F1,k):
        if time.time()-t0>T: break
        r=C.ask(D+[w for w in F1 if w not in Y],'면',t); res[r]+=1; nn+=C.L.nodes
        if r=='?': q.append(''.join(w[1:] for w in Y))
print(opt,'|',res,'노드 %.1fM'%(nn/1e6),'%.0f초'%(time.time()-t0),'안 풀림',q[:14],'마지막',''.join(w[1:] for w in Y),C.L.last.split('guess')[1][:40] if 'guess' in C.L.last else '')
