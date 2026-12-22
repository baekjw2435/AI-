"""after 긍휼 휼방지쟁 쟁봉틀 (B): A at 틀, full board"""
from rob import *
z=sys.argv[1]; L=mk(certs=['s2']); S=list(L.b.S); T=time.time(); B0=REMX(['객'])+P1(z)+['긍휼','휼방지쟁','쟁봉틀']
def tab(U,y,t,win):
    L.sett(t); o={}
    for w in opts(y,U): o[w]=L.ask2(U+[w],w[-1])
    print('%.0f'%(time.time()-T),'at',y,'|',' '.join(a+':'+b for a,b in o.items() if win is False or b!='W'),flush=True); return o
for tail in ('틀톱','틀시험','틀가락','틀기름','틀기름 늠름','틀기름 늠름 늠균','틀기름 늠름 늠급','틀기름 늠름 늠쩍','틀기름 늠름 늠균 균탁 탁객 객객'):
    U=B0+tail.split(); y=U[-1][-1]; Zz=climb(L,U,S,6,0.3,T+999); L.sett(1); r=L.ask2(U,y); print('##',tail,'open',len(Zz),''.join(Zz)[:60],y,r,'%.0f'%(time.time()-T),flush=True)
    if r=='?': tab(U,y,0.3,len(tail.split())%2==1)
