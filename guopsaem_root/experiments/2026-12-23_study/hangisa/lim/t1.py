# 작은 마구잡이 사전: 내 단어만 제한한 판의 답을 정의대로 센 답과 견준다. 그리고 더하기 방식(1,2,3)이 낸 승리가 진짜 승인지 본다
from lim import *; from functools import lru_cache
sys.setrecursionlimit(20000); rnd=random.Random(int(sys.argv[1])); ok=bad=sw=sf=0; am=collections.Counter()
for it in range(int(sys.argv[2])):
    n=rnd.randint(3,6); L='가나다라마바'[:n]; W={rnd.choice(L)+chr(0xAC00+588*12+i)+rnd.choice(L) for i in range(rnd.randint(4,11))}; T=collections.OrderedDict((a,[w for w in sorted(W) if w[0]==a]) for a in L)
    if rnd.random()<.5: T[L[0]]=T[L[0]]+T[L[1]]
    D=A.Dict(T); TY=D.TY; G={w:j for j,k in enumerate(TY) for w in D.G[k]}
    def pw(al):
        @lru_cache(None)
        def win(s,u,t): # 우리가 이기나
            m=[w for w in D.T.get(s,[]) if w not in u and (t==0 or G[w] in al)]
            return any(win(w[-1],u|{w},0) for w in m) if t else all(win(w[-1],u|{w},1) for w in m)
        return win
    s=rnd.choice(L); E=len(TY)
    for t in (0,1):
        al={j for j in range(E) if rnd.random()<.6}; real=pw(al)(s,frozenset(),t); r=go(D,s,t,[int(j in al) for j in range(E)],None,0,5,12); g=r['답']==('우리승' if real else '상대승'); ok+=g; bad+=not g; sw+=real; full=pw(set(range(E)))(s,frozenset(),t); sf+=real and not full
        m=rnd.choice((1,2,3,4,5)); r=go(D,s,t,[int(m>3)]*E,None,m,5,12); am[m,r['답'],full]+=1
        if r['답']=='우리승' and 'U' in r: am['그 단어만으로도 정의대로 승',pw(set(r['U']))(s,frozenset(),t)]+=1
print('제한한 판 맞음',ok,'틀림',bad,'| 제한하고 이긴 것',sw,'그중 진짜 판에서 지는 것',sf,'| 더하기',dict(am))
