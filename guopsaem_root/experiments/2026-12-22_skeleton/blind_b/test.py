import random,sys,time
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
    sy=r.sample(SY,k); 
    if r.random()<.5 and '락' not in sy: sy[0]='락'
    if '락' in sy and '낙' not in sy and r.random()<.7: sy[-1]='낙'
    sy=list(dict.fromkeys(sy))
    return [(r.choice(sy),r.choice(sy)) for _ in range(n)],sy
r=random.Random(5); T0=time.time(); ct={k:[0,0] for k in ['steal','R1','cascade','pair','cert','2in','steal_ignoring_dueum','pair_ignoring_dueum','R1_two_in']}; ex={}
def note(k,good,info):
    ct[k][0]+=1
    if not good: 
        ct[k][1]+=1
        if k not in ex or len(info[0])<len(ex[k][0]): ex[k]=info
def cascade(ws,start):
    al=set(range(len(ws))); mvs={s:{i for i in range(len(ws)) if ws[i][0] in starts(s)} for s in SY}
    while True:
        inn={s:{i for i in al if ws[i][1]==s} for s in SY}
        # R2 : words not playable from start nor any syllable with an alive in-word other than itself
        d={i for i in al if not any(i in mvs[s] and (s==start or inn[s]-{i}) for s in SY)}
        if d: al-=d; continue
        hit=None
        for l in al:
            if l not in mvs[ws[l][1]] or l in mvs[start]: continue
            T=[s for s in SY if l in mvs[s]]            # syllables from which the loop is playable
            o={i for i in al if i!=l and ws[i][1] in T}
            if len(o)==1:
                a=next(iter(o)); 
                if ws[a][1]==ws[l][1]: hit=a;break
        if hit is None: return al
        al.discard(hit)
while time.time()-T0<50:
    ws,sy=rnd(r,r.randint(3,9),r.randint(2,6)); win,mv,to=game(ws); n=len(ws)
    U0=sum(1<<i for i in range(n) if r.random()<.15)
    for l in range(n):
        v=to[l]
        if U0>>l&1 or l not in mv[v]: continue
        T=[s for s in SY if l in mv[s]]
        oth=[i for i in range(n) if i!=l and not U0>>i&1 and to[i] in T]
        same=[i for i in range(n) if i!=l and not U0>>i&1 and to[i]==v]
        if not oth: note('steal',win(v,U0),(ws,v,U0,l))
        if not same and ws[l][0]==v: note('steal_ignoring_dueum',win(v,U0),(ws,v,U0,l))
        if len(oth)==1 and ws[l][0]==v: note('2in',win(v,U0),(ws,v,U0,l))
        if len(oth)==1 and to[oth[0]]==v:
            a=oth[0]
            note('R1',win(v,U0|1<<a),(ws,v,U0,l))
            for s in sy:
                if l not in mv[s]: note('R1',win(s,U0)==win(s,U0|1<<a),(ws,s,U0,a))
        if len(oth)==2 and all(to[o]==v for o in oth):
            note('R1_two_in',win(v,U0|1<<oth[0]),(ws,v,U0|1<<oth[0],l))
    for s in sy:
        al=cascade(ws,s); note('cascade',win(s,0)==win(s,sum(1<<i for i in range(n) if i not in al)),(ws,s,sorted(al)))
    for a in range(n):
        for b in range(n):
            if a!=b and not (U0>>a|U0>>b)&1:
                if to[a]==ws[b][0] and to[b]==ws[a][0]:
                    for s in sy: note('pair',win(s,U0)==win(s,U0|1<<a|1<<b),(ws,s,U0,a,b))
                elif ws[b][0] in starts(to[a]) and ws[a][0] in starts(to[b]):
                    for s in sy: note('pair_ignoring_dueum',win(s,U0)==win(s,U0|1<<a|1<<b),(ws,s,U0,a,b))
    # certificate transfer
    def cert(s,U):
        for i in mv[s]:
            if not U>>i&1 and not win(to[i],U|1<<i):
                K,D=cert(to[i],U|1<<i); return K|{i},D-{i}
        K=set();D=set()
        for i in mv[s]:
            if U>>i&1: D.add(i)
            else: k,d=cert(to[i],U|1<<i); K|=k; D|=d-{i}
        return K,D
    s=r.choice(sy);K,D=cert(s,U0)
    for _ in range(6):
        V=sum(1<<i for i in range(n) if i in D or (i not in K and r.random()<.4)); note('cert',win(s,V)==win(s,U0),(ws,s,U0,V))
print('tested/failed',ct)
for k,v in ex.items(): print(k,'smallest failure:',[''.join(w) for w in v[0]],v[1:])
