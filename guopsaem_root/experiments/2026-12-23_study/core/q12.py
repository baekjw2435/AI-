import sys; from hub6 import *
C=Climb('./core','LIVE 100000',tt=8); L=C.L
PTH='긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객'.split(); G0='둑슨 슨몽 몽탄면 꾼둑'.split(); T4='틀기름 틀톱 틀가락'.split()
for z in ('험담꾼','억지꾼'):
    base=U(['객'],G0+[z]+PTH)
    for ex in ([],['균핵균']):
        for bl in (T4,T4[1:],T4[2:],[]):
            r=C.ask(base+ex+bl,'객',float(sys.argv[1]) if not bl else 6); C.say(z,'Q2' if ex else 'Q1','틀 막음:',' '.join(bl),r,'%.1fs'%L.sec,'%.0fk'%(L.nodes/1e3),L.nb)
C.save('cq6'); C.say('저장',len(C.LOG))
