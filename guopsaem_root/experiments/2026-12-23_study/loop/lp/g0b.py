"""G0(면으로 가는 단어를 모두 뺀 판)에서, 규칙이 깨진 뒤 A가 실제로 고르는 갈림길의 값"""
import sys,time; sys.path[:0]=['lp']; from exp import *
B=board(); Sy,ix,g,A=B; D=Duo(B,25,int(sys.argv[2]),1,0); u0=[w for w in A if w[-1]=='면' or w[0]=='면']; t=float(sys.argv[1])
for q in sys.argv[3].split(';'):
    p=q.split(); r=D.ask(u0+p,p[-1][-1],t); print(q,'→',p[-1][-1],'받은 쪽',r,D.last[2:60],flush=True)
