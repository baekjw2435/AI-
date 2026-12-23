"""a형에서 옛 방법으로 안 풀린 글자들에 새 방법(pn2)을 돌린다: python3 lp/pnu.py 초"""
import sys; sys.path[:0]=['lp','cross']; from pht import *
S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}; K=S0('lp/nk.q'); A=S0('lp/na_1.q'); TL=float(sys.argv[1]); ys=sys.argv[2:] or [y for y in K if y not in A]
R=run('a형 안 풀린 것',NM+G,0,TL,ys,A,56)
c=collections.Counter(r[2] for r in R); print(dict(c)); print('방법으로 안 됨이 확정',[(r[0]+r[1],int(r[4])) for r in R if r[2]=='-2'][:30]); print('시간 넘김 상태 수',[(r[0]+r[1],int(r[4])) for r in R if r[2]=='-1'][:8]); print('증명',[(r[0]+r[1],int(r[4]),r[6]) for r in R if r[2]=='1'])
