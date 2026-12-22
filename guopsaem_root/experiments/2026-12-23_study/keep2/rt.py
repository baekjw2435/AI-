import sys; from stair import *; import dumpq; from facts2 import play
L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 80000\n'); LOG=[]; t0=time.time()
G='꾼둑 둑슨 슨몽 몽탄면'.split(); RX=lambda X:[w for w in FW if w not in [nm(x) for x in X]]
def ask(U,y,t,tag):
    L.sett(t); r=L.ask2(list(U),y)
    if r!='?': LOG.append((L.id(),y,list(U),int(r=='W')))
    print('%4.0f'%(time.time()-t0),tag,y,r,'%.1fs'%L.sec,L.nb,flush=True); return r
D=RX('객')+G+['험담꾼','긍휼']
print(play('휼'),play('틀'),play('톱'))
ask(D+['휼형','형성면'],'면',5,'휼형 형성면, A at')
D+=['휼방지쟁','쟁봉틀']
seen={}
for w in play('틀'): seen.setdefault(w[-1],w)
for w in seen.values(): ask(D+[w],w[-1],4,'A '+w+' B at')
for w in ('늠균','늠급','늠쩍'): ask(D+['틀기름','늠름',w],w[-1],4,'틀기름 늠름 '+w+' B at')
T=float(sys.argv[1])
for w in play('톱'): ask(D+['틀톱',w],w[-1],3,'R1: B '+w+' A at')
ask(D+['틀톱'],'톱',T,'R1'); ask(D+['틀기름','늠름','늠균'],'균',T,'R2')
dumpq.save(L,LOG,'rt'); print('saved',len(LOG))
