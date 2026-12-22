from functools import lru_cache
from g import conv
SY=['락','낙','륜','윤','가','다','마']
def starts(s): return (s,conv(s))
def game(ws):
    n=len(ws); mv={s:[i for i in range(n) if ws[i][0] in starts(s)] for s in SY}; to=[w[1] for w in ws]
    @lru_cache(None)
    def win(s,U): return any(not U>>i&1 and not win(to[i],U|1<<i) for i in mv[s])
    return win,mv,to
def rnd(r,n,k):
    sy=r.sample(SY,k)
    if r.random()<.5 and '락' not in sy: sy[0]='락'
    if '락' in sy and '낙' not in sy and r.random()<.7: sy[-1]='낙'
    sy=list(dict.fromkeys(sy))
    return [(r.choice(sy),r.choice(sy)) for _ in range(n)],sy
