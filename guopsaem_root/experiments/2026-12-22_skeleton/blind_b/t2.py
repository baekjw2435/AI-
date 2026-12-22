import random,time,sys
from test_core import *
from casc2 import cascade2
r=random.Random(int(sys.argv[1])); T0=time.time(); n1=dec=bad=badr=0; ex=None
while time.time()-T0<30:
    ws,sy=rnd(r,r.randint(3,11),r.randint(2,7)); win,mv,to=game(ws)
    for s in sy:
        x,al,st=cascade2(dict(enumerate(ws)),s,starts); n1+=1
        if x: 
            dec+=1
            if (x=='W')!=win(s,0): bad+=1; ex=min([ex,(ws,s,x)],key=lambda e:len(e[0])) if ex else (ws,s,x)
        elif win(s,0)!=win(s,sum(1<<i for i in range(len(ws)) if i not in al)): badr+=1; ex=ex or (ws,s,'residual')
print('starts tested',n1,'decided by the cascade',dec,'wrong decisions',bad,'undecided but residual outcome differs',badr,ex)
