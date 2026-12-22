# check by the sink solver: the forced refutation of the return-only strategy
import sys; sys.argv=['x']
from sink import *
def good(y,U): return [w for w in play(y,U) if (w[-1]=='면' or sink(w[-1],U|{w})=='L')]
def run(l):
    h=l.split(); 
    for i,w in enumerate(h):
        U=frozenset(h[:i+1])
        if w[0]=='면' or i%2==0: print('  A',w,'→ B의 막힌 판 이기는 수',good(w[-1],U)); 
        else: assert w in FULLSET
FULLSET=set(F)
for l in ('면사포구름 늠름 늠쩍 쩍하면 면벚','면벚 벚꽃잎 잎덧거름 늠름 늠쩍 쩍하면 면사포구름','면겅 겅겅 겅뚱겅뚱 뚱뚱 뚱그스름 늠름 늠쩍 쩍하면 면벚','면대칭 칭칭 칭겅 겅겅 겅뚱겅뚱 뚱뚱 뚱그스름 늠름 늠쩍 쩍하면 면사포구름','면대칭 칭칭 칭겅 겅겅 겅궤 궤도면 면겅'): print(l); run(l)
