# 작은 마구잡이 사전에서 정의 그대로 센 답과 견준다 (정확히 세는 판, 그리고 잊는 판은 우리 승이 진짜 승인지)
import random,sys; from functools import lru_cache; from fg import *
sys.setrecursionlimit(10000); rnd=random.Random(int(sys.argv[1])); ok=bad=0; fw=fb=0
for it in range(int(sys.argv[2])):
    n=rnd.randint(3,6); L='가나다라마바'[:n]; W={rnd.choice(L)+chr(0xAC00+588*12+i)+rnd.choice(L) for i in range(rnd.randint(4,11))}; T=collections.OrderedDict((a,[w for w in W if w[0]==a]) for a in L)
    if rnd.random()<.5: T[L[0]]=T[L[0]]+T[L[1]]      # 두음 흉내
    DD=A.Dict(T)
    @lru_cache(None)
    def win(s,u): return any(not win(w[-1],u|{w}) for w in DD.T[s] if w not in u)
    ty=DD.TY; s=rnd.choice(L); tr=win(s,frozenset()); 
    for turn in (0,1):
        real=tr if turn==1 else not tr; a=run(s,turn,[1]*len(ty),5,12,DD=DD,ty=ty)[0]; ok+=a==('우리승' if real else '상대승'); bad+=a!=('우리승' if real else '상대승')
        for _ in range(2): a=run(s,turn,[rnd.choice([1,1,0,2]) for _ in ty],5,12,DD=DD,ty=ty)[0]; fw+=a=='우리승'; fb+=a=='우리승' and not real
print('정확한 판 맞음',ok,'틀림',bad,'| 잊는 판 우리 승',fw,'그중 거짓',fb)
