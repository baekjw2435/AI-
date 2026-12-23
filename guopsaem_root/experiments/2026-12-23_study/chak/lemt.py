import random,sys; from hub6 import *
C=Climb('./core','LIVE 60000',tt=6); C.vb=0; rng=random.Random(9); G=[l.split() for l in open('ck/n9b.grp')]; Y=open('ck/n9b.syl').read().split(); L=open('ck/lem.cert').read().split('\n')[:-1]; c=collections.Counter(); T=time.time(); g=C.L.b.gi
while time.time()-T<55:
    a=rng.choice(L).partition('|')[0].split(); y=Y[int(a[1])]; r='LW'[int(a[2])]; lo=[0]*len(G); hi=[len(x) for x in G]
    for t in a[4:]:
        k,l,h=map(int,t.split(',')); lo[k]=max(lo[k],l); hi[k]=min(hi[k],h) if h>=0 else hi[k]
    if any(l>h for l,h in zip(lo,hi)): c['빈 상자']+=1; continue
    p=rng.choice([0,.3,.7,1]); u=[]
    for k in range(len(G)):
        n=hi[k] if rng.random()>=p else rng.randint(lo[k],hi[k]); u+=G[k][:len(G[k])-n]
    q=C.ask([w for w in u if w in g],y,.5); c['맞음' if q==r else '모름' if q=='?' else '틀림']+=1
    if q not in('?',r): print('틀림',y,r,q,left(C.L,u))
print(dict(c))
