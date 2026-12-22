import random,time
from test_g import G,rnd,POOL
from base import conv
from globred import reduce
r=random.Random(5); best={}
def cx(k,ws,*e):
    if k not in best or len(best[k][0])>len(ws): best[k]=(ws,)+e
t0=time.time(); L7=[0,0]; L2n=[0,0]
while time.time()-t0<40:
    pool=r.sample(POOL,r.randint(3,6)); ws=rnd(r,r.randint(2,7),pool); g=G(ws); n=len(ws)
    st=r.choice(pool); nodes=set(w[-1] for w in ws)|{st}
    # L2 dropped assumptions: play u into x from start y directly
    for u in g.out(st):
        x=ws[u][-1]
        if x==st: continue
        lp=[i for i in g.out(x) if ws[i][-1]==x]; en=[i for i,w in enumerate(ws) if w[-1]==x and i not in lp]
        if len(lp)==1:
            ex=all(z==x for z in nodes if z==ws[lp[0]][0] or conv(z)==ws[lp[0]][0])
            if len(en)==1 and ex: L2n[0]+=1; L2n[1]+= not g.win(x,1<<u)
            if len(en)==2 and ex and not g.win(x,1<<u): cx('L2 without unique entry: two entry words',ws,st,ws[u])
    # L7 return lemma variants. s receiver just got entry word w (U may already contain more used words)
    for s in nodes:
        for w in range(n):
            if ws[w][-1]!=s: continue
            U=1<<w
            es=[e for e in g.out(s) if not U>>e&1]
            for e in es:
                m=ws[e][-1]
                for p1 in g.out(m):
                    if p1 in (w,e): continue
                    a=ws[p1][-1]; V=U|1<<e|1<<p1
                    qs=[q for q in g.out(a) if not V>>q&1]
                    cov=[any(ws[p][-1]==s and p!=q and not V>>p&1 for p in g.out(ws[q][-1])) for q in qs]
                    if len(es)==1 and all(cov): 
                        L7[0]+=1; L7[1]+=g.win(s,U)
                        if g.win(s,U|1<<p1): cx('L7 first strategy word (role of 몽꾼) already used',ws,s,'entry',ws[w],'used',ws[p1])
                    if len(es)==2 and all(cov) and qs and g.win(s,U): cx('L7 receiver has a second exit',ws,s,'entry',ws[w])
                    if len(es)==1 and qs and any(cov) and not all(cov) and g.win(s,U): cx('L7 one reply at the third syllable not covered',ws,s,'entry',ws[w])
    # reduction with start itself classified: permanence fails
print('L2',L2n,'L7',L7)
for k,v in best.items(): print(k,'|',v)
