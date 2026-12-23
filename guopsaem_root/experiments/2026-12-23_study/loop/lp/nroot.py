"""'고리=승' 판에서 남은 고리 없는 짧은 순환까지 끝까지 따져 처음 판과 문 뒤 판의 면 예측"""
import sys; sys.path[:0]=['lp','cross']; from naive import *
sys.setrecursionlimit(10000)
def full(used,y):
    v,_,_,ex=pred(used,{}); un=[s for s in Sy if s not in v]; m={}
    def f(s,u):
        if s in v: return v[s]=='W'
        k=(s,u)
        if k not in m:
            m[k]=False
            for w in ex[s]:
                if w not in u and v.get(w[-1])!='W' and not f(w[-1],u|{w}): m[k]=True; break
        return m[k]
    return ('W' if f(y,frozenset()) else 'L'),un,v,ex,f
for nm,u in (('처음 판',[]),('문 뒤',['꾼둑','둑슨','슨몽'])):
    r,un,v,ex,f=full(u,'면'); print(nm,'면 예측',r,'| 닫힘이 못 정한 글자',''.join(un),'| 이 글자들:',' '.join(s+('W' if f(s,frozenset()) else 'L') for s in un),'| 첫 단어별 받은 쪽:',' '.join(w[1:]+':'+(v.get(w[-1]) or ('W' if f(w[-1],frozenset([w])) else 'L')) for w in ex['면']))
print({s:[w for w in OUT if v.get(w[-1])!='W'] for s in '잎혀눙섶' for OUT in [ex[s]]})
