import random,sys,time,itertools
from base import conv
from globred import reduce
from functools import lru_cache
POOL='락낙리이가마'
MID='abcdefghijklmnop'
def rnd(r,n,pool,ploop=.15):
    ws=[]
    for i in range(n):
        a=r.choice(pool); b=a if r.random()<ploop else r.choice(pool); ws.append(a+MID[i]+b)
    return ws
class G:
    def __init__(s,ws):
        s.ws=ws; s.n=len(ws); s.memo={}
        s.o={}
    def out(s,x):
        if x not in s.o:
            c=conv(x); s.o[x]=[i for i,w in enumerate(s.ws) if w[0]==x or w[0]==c]
        return s.o[x]
    def win(s,x,U):
        k=(x,U)
        if k in s.memo: return s.memo[k]
        r=False
        for i in s.out(x):
            if not U>>i&1 and not s.win(s.ws[i][-1],U|1<<i): r=True;break
        s.memo[k]=r; return r
def players(ws_start,nodes): # syllables that can ever be received
    return nodes
def main(seed,T):
    r=random.Random(seed); t0=time.time()
    c={k:[0,0] for k in ['L1','L2','red_start','red_moves','red_Lperm','red_Wperm','L5','twin','support','return']}
    drop={}
    def cx(name,ws,x,extra=''):
        if name not in drop or len(drop[name][0])>len(ws): drop[name]=(ws,x,extra)
    while time.time()-t0<T:
        k=r.randint(3,6); pool=r.sample(POOL,k)
        if '락' in pool and '낙' not in pool and r.random()<.6: pool.append('낙')
        ws=rnd(r,r.randint(2,9),pool); g=G(ws); n=g.n
        x=r.choice(pool); nodes=set(w[-1] for w in ws)|{x}
        # L1 at (x, empty)
        lp=[i for i in g.out(x) if ws[i][-1]==x]
        others=[i for i,w in enumerate(ws) if w[-1]==x and i not in lp]
        def excl(i): return all(z==x for z in nodes if z==ws[i][0] or conv(z)==ws[i][0])
        if lp:
            ex=all(excl(i) for i in lp)
            if len(lp)%2==1 and not others and ex:
                c['L1'][0]+=1; c['L1'][1]+=not g.win(x,0)
            elif not g.win(x,0):
                if len(lp)==1 and others and ex: cx('drop (a): another unused word ends in x',ws,x)
                if len(lp)==1 and not others and not ex: cx('drop (b): loop also playable from another syllable',ws,x)
                if len(lp)%2==0 and not others and ex: cx('drop odd number of loops',ws,x)
            # L5 one re-entry
            if len(lp)==1 and ex and len(others)==1 and x not in (ws[others[0]][0],):
                l,u=lp[0],others[0]
                zs=[z for z in nodes if z==ws[u][0] or conv(z)==ws[u][0]]
                if x not in zs:
                    f1=g.win(x,1<<l|1<<u); f2=g.win(x,1<<l)
                    c['L5'][0]+=1; c['L5'][1]+= g.win(x,0)!=(f1 or not f2)
                    if not g.win(x,0): cx('L5 losing case really occurs',ws,x)
            if len(lp)==1 and ex and len(others)==2:
                l=lp[0];f1=g.win(x,1<<l|1<<others[0]|1<<others[1]);f2=g.win(x,1<<l)
                if g.win(x,0)!=(f1 or not f2): cx('L5 formula with two re-entries',ws,x)
        else:
            q=[i for i in g.out(x) if conv(x) and ws[i][-1]==conv(x)]
            if q and not others and len(q)==1 and not any(w[-1]==conv(x) for i,w in enumerate(ws) if i not in q) and not g.win(x,0): cx('loop returns to conv(x) not x',ws,x)
        # reduction from start x
        S,L,Ws,log=reduce(ws,x)
        gi={w:i for i,w in enumerate(ws)}
        if len(S)<n:
            mask=sum(1<<i for i,w in enumerate(ws) if w not in S)
            c['red_start'][0]+=1; c['red_start'][1]+= g.win(x,0)!=g.win(x,mask)
            for i in g.out(x):
                if ws[i] in S:
                    c['red_moves'][0]+=1; c['red_moves'][1]+= g.win(ws[i][-1],1<<i)!=g.win(ws[i][-1],mask|1<<i)
            # permanence: explore states reachable without entering L*/W*
            ends=[l[0] for l in log if l[1]=='del' and 'loop' in l[2]]
            seen=set(); st=[(x,0)] if x not in L and x not in Ws else []
            while st:
                y,U=st.pop()
                if (y,U) in seen: continue
                seen.add((y,U))
                for i in g.out(y):
                    if U>>i&1: continue
                    z=ws[i][-1]; V=U|1<<i; v=g.win(z,V)
                    if ws[i] in ends:
                        c['L2'][0]+=1; c['L2'][1]+= not v
                        if not v: cx('L2FAIL',ws,x,(ws[i],y,[ws[j] for j in range(n) if U>>j&1],log))
                    if z in L: c['red_Lperm'][0]+=1; c['red_Lperm'][1]+=v
                    elif z in Ws:
                        c['red_Wperm'][0]+=1; c['red_Wperm'][1]+= not v
                        if not v: cx('WFAIL',ws,x,(ws[i],y,[ws[j] for j in range(n) if U>>j&1],log))
                    elif ws[i] not in ends: st.append((z,V))
        # twin
        for i,j in itertools.combinations(g.out(x),2):
            if ws[i][0]==ws[j][0] and ws[i][-1]==ws[j][-1]:
                c['twin'][0]+=1; c['twin'][1]+= g.win(ws[i][-1],1<<i)!=g.win(ws[j][-1],1<<j)
            elif ws[i][-1]==ws[j][-1] and g.win(ws[i][-1],1<<i)!=g.win(ws[j][-1],1<<j): cx('twin with different first syllable (x and conv x)',ws,x,ws[i]+' '+ws[j])
        # support: winner's words
        W=g.win(x,0); R=set()
        def strat(y,U,me):
            if me:
                for i in g.out(y):
                    if not U>>i&1 and not g.win(ws[i][-1],U|1<<i): R.add(i); strat(ws[i][-1],U|1<<i,False); return
            else:
                for i in g.out(y):
                    if not U>>i&1: strat(ws[i][-1],U|1<<i,True)
        strat(x,0,W)
        free=[i for i in range(n) if i not in R]
        for _ in range(3):
            U=sum(1<<i for i in free if r.random()<.5)
            c['support'][0]+=1; c['support'][1]+= g.win(x,U)!=W
        for i in R:
            if g.win(x,1<<i)!=W: cx('support: a strategy word already used',ws,x,ws[i])
        # return lemma: s with single exit e:s->m ; p1:m->a ; each exit of a ->b has p:b->s ; entry w other than those
        for s in nodes:
            es=g.out(s)
            if len(es)!=1: continue
            e=es[0]; m=ws[e][-1]
            for w in range(n):
                if ws[w][-1]!=s or w==e: continue
                U=1<<w|1<<e
                for p1 in g.out(m):
                    if U>>p1&1: continue
                    a=ws[p1][-1]; V=U|1<<p1; ok=True
                    for q in g.out(a):
                        if V>>q&1: continue
                        if not any(ws[p][-1]==s and p!=q and not V>>p&1 for p in g.out(ws[q][-1])): ok=False
                    if ok: c['return'][0]+=1; c['return'][1]+= g.win(s,1<<w)
                    else:
                        # would hold if w were still available (w reused)
                        ok2=all(any(ws[p][-1]==s and p!=q and p not in(e,p1) for p in g.out(ws[q][-1])) for q in g.out(a) if not V>>q&1)
                        if ok2 and g.win(s,1<<w): cx('return: closing word is the entry word itself',ws,s,ws[w])
    print('seed',seed,{k:tuple(v) for k,v in c.items()})
    for k,v in drop.items(): print(k,'|',v)
main(int(sys.argv[1]),float(sys.argv[2]))
