import sys; from stair import *; import dumpq; from facts2 import play
L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 60000\n'); LOG=[]
R=[w for w in play('면') if w not in('면벚','면사포구름')]
def ask(line,t=8):
    U=line.split(); s=U[-1][-1] if U else '면'; L.sett(t); r=L.ask2(R+U,s)
    if r!='?': LOG.append((L.id(),s,R+U,int(r=='W')))
    print('B' if len(U)%2 else 'A','at',s,r,'%.1fs'%L.sec,line,flush=True); return r
A1='면사포구름'; A3='면벚 벚꽃잎'
for w in play('잎'):
    ask(A3+' '+w)
for pre in (A1,A3+' 잎덧거름'):
    for w in ('늠균','늠급','늠쩍','늠름'): ask(pre+' '+w,8)
    for w in ('늠균','늠급','늠쩍'): ask(pre+' 늠름 '+w,3)
dumpq.save(L,LOG,'red2')
