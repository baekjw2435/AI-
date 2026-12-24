# 구간 상태 탐색: lb=확실히 남은 수, ub=남아 있을 수 있는 수. 이기는 쪽은 lb>=1 인 단어만, 지는 쪽은 ub>=1 인 단어 모두. True면 상자가 보편적으로 참
from base import *
import sys
sys.setrecursionlimit(100000)
class P:
    def __init__(S,lb,ub=None,rule=None,maxn=200000):
        S.l0=[0]*NG; S.u0=[len(x) for x in g]
        for w,c in lb.items(): S.l0[gi[w]]=c
        for w,c in (ub or {}).items(): S.u0[gi[w]]=c
        S.rule=rule or {}; S.memo={}; S.maxn=maxn; S.cut=False
    def go(S,s,v,used=()):
        # used: 정렬된 (묶음) 튜플
        key=(s,v,used)
        if key in S.memo: return S.memo[key]
        if len(S.memo)>S.maxn: S.cut=True; return False
        r0=S.rule.get(s)
        if r0 is not None:
            q=r0(v,used)
            if q is not None: S.memo[key]=q; return q
        S.memo[key]=False
        c=collections.Counter(used)
        if v=='W':
            r=False
            for k in OUT[s]:
                if S.l0[k]-c[k]>=1 and S.go(dst[k],'L',tuple(sorted(used+(k,)))): r=True; S.why=(s,k); break
        else:
            r=True
            for k in OUT[s]:
                if S.u0[k]-c[k]>=1 and not S.go(dst[k],'W',tuple(sorted(used+(k,)))): r=False; S.fail=(SL[s],g[k],[g[x][0] for x in used]); break
        S.memo[key]=r; return r
if __name__=='__main__':
    KQ=[w for w in '멩꽝 푼체꽝 학산꽝 꿍꽝 또꼬냥꽝'.split()]
    G0={'꾼둑':2,'둑슨':1,'못둑':1,'몽둥이춤':1}
    w1={ix['꽝']:lambda v,u:v=='W'}      # 세계 1 (또는 꽝=W): 꽝을 받으면 W
    def t(lb,ub,rule,s,v):
        p=P(lb,ub,rule); r=p.go(ix[s],v); print(s,v,lb,ub,'->',r,'' if r else getattr(p,'fail',None),'노드',len(p.memo),'끊김' if p.cut else '')
    for s,v in (('꾼','L'),('둑','W'),('슨','L')): t(G0,{'춤가락':0},w1,s,v)
    print('조건 하나씩 빼기')
    for d in G0:
        x=dict(G0); x[d]-=1
        t(x,{'춤가락':0},w1,'꾼','L')
    t(G0,{},w1,'꾼','L')
    print('못둑이 쓰인 뒤의 둑'); t({**G0,'못둑':0},{'춤가락':0,'못둑':0},w1,'둑','W')
    print('세계 2, 둑지꽝 남음: 꾼 L'); w2={ix['꽝']:lambda v,u:v=='L'}
    t({'둑지꽝':1},{},w2,'꾼','L'); t({'둑지꽝':1},{},w2,'둑','W')
