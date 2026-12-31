"""작은 무작위 사전에서 계산기 셋(bx, big, coreW)의 답을 모든 수를 세어 본 답과 견준다"""
import sys,random,os,tempfile; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from anydict import *; from functools import lru_cache
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); N=int(sys.argv[2]) if len(sys.argv)>2 else 60; c=collections.Counter()
for t in range(N):
    L='가나다라마바사'[:rnd.randint(3,7)]; ws=sorted({rnd.choice(L)+rnd.choice('일이삼')+rnd.choice(L) for _ in range(rnd.randint(4,13))}); H={k:{k}|({rnd.choice(L)} if rnd.random()<.3 else set()) for k in L}; D=Dict({k:[w for w in ws if w[0] in H[k]] for k in L}); assert not D.odd
    @lru_cache(None)
    def win(y,u): return any(w not in u and not win(w[-1],u|{w}) for w in D.T[y])
    U=rnd.sample(ws,rnd.randint(1,3)); f=tempfile.NamedTemporaryFile('w',delete=False); f.write(D.board(U)); f.close()
    for y in L:
        v='W' if win(y,frozenset(U)) else 'L'; k=D.task(y)
        assert ask(build('bx'),f.name,[k],5,LG='12')[k]==v and ask(build('big'),f.name,[k],5,12)[k]==v,(ws,H,U,y,v)
        left=[w for w in ws if w not in U]
        if any(w in left for w in D.T[y]): e=Eng(left,{s:D.H[s] for s in L},5); assert e.ask(y)==v,('coreW',ws,H,U,y,v,e.ask(y)); c['coreW']+=1
        c[v]+=1
    os.unlink(f.name)
print('사전',N,'물음',c['W']+c['L'],dict(c),'모두 맞음')
