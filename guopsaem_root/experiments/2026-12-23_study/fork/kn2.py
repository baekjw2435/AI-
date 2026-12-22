"""kn2.py name tot t0 target : repeated: ask target, then solve the most re-entered open positions separately"""
import sys; from hub6 import *
name,tot,t,tg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
C=Climb('./core','LIVE 200000',tt=8); L=C.L; G0='꾼둑 둑슨 슨몽 몽탄면'.split(); ONE=[w for w in FW if w!='면회객']
D0=ONE+G0+['험담꾼','긍휼','휼방지쟁']; LONG='쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객'.split()
TG={'R1':(D0+['쟁봉틀','틀톱'],'톱'),'R2':(D0+['쟁봉틀','틀기름','늠름','늠균'],'균'),'Q1':(D0+LONG,'객'),'Q2':(D0+LONG+['균핵균'],'객'),'PR':([w for w in FW if w not in('면회객','면긍')]+G0+['험담꾼'],'면'),'QB':(D0,'쟁')}
u,y=TG[tg]; crit='늠름 톱톱 균탁 꽝꽝 첩첩 탁객 꾼둑꾼둑 뚱보균 틀톱 틀기름 틀가락 균핵균'.split()
for w in crit:
    if w not in u: C.ask(u+[w],y,2)
C.say('one word used:',{w:C.done.get((y,frozenset(u+[w])),'?') for w in crit if w not in u})
L.p.stdin.write('-30 -2\n'); rnd=0; ts=0.15
def knots(k):
    p=L.p; p.stdin.write(f'-32 {k}\n'); p.stdin.flush(); n=int(p.stdout.readline().split()[1]); o=[]
    for _ in range(n):
        a=list(map(int,p.stdout.readline().split())); c=collections.Counter(a[3:]); o.append((a[1],a[2],L.b.S[a[0]],[w for g,m in c.items() for w in L.b.g[g][1][:m]]))
    return o
while time.time()-C.T<tot:
    if rnd and rnd%3==0: L.p.stdin.write('-20 CLEAR 0\n')
    r=C.ask(u,y,min(t,max(1,tot-(time.time()-C.T)))); C.say(tg,r,'%.1fs'%L.sec,'%.0fk'%(L.nodes/1e3),L.nb,L.last.split(' p ')[1].split(' rootbox')[0] if r=='?' else '')
    if r!='?': break
    H=knots(60); H.sort(key=lambda h:-len(h[3])); c=collections.Counter()
    for v,n,yy,w in H:
        if time.time()-C.T>tot: break
        a=C.ask(w,yy,ts); c[a]+=1
    C.say('  knots',dict(c),'max visits',max([h[0] for h in H] or [0])); rnd+=1; t*=1.25; ts*=1.35
C.save(name); C.say('saved',len(C.LOG))
