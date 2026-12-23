import sys; sys.path[:0]=['lp','cross']; from pht import *
S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}; K=S0('lp/nk.q'); A=S0('lp/na_1.q'); D,TL=int(sys.argv[1]),float(sys.argv[2]); e=EX if 0 else None
R=run('a형 안 풀린 글자',NM+G,D,TL,[y for y in K if y not in A],A,105); print('상태 수(많은 순)',sorted([(int(r[4]),r[0]) for r in R if r[2]!='-1'])[-5:]); print('안 풀린 것의 예측','승',sum(r[1]=='W' for r in R),'패',''.join(r[0] for r in R if r[1]=='L'), '끝까지 다 봤는데 실패(시간 남음)',[r[0] for r in R if r[2]=='-1' and float(r[6])<TL*.95][:40]); print(R[:3])
