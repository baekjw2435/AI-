"""면대칭 뒤: 칭의 출구별 예측값과, 각 출구 뒤에 A가 이기는 답(예측)"""
import sys; sys.path[:0]=['lp','cross']; from viol import *
u=['면대칭']; b=Bd(u); r,bad,h=b.solve(); print('면대칭 뒤 칭',r['칭'],'지는 고리',bad,h)
for w in b.ex['칭']:
    b2=Bd(u+[w]); r2,bad2,h2=b2.solve(); print(w,'→',w[-1],r2[w[-1]],'지는 고리',''.join(bad2),'| A의 답',[x for x in b2.ex[w[-1]] if r2[x[-1]]=='L'][:8] if r2[w[-1]]=='W' else '')
