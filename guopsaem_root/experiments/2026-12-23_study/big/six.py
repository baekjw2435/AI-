import sys,os; from pos import *
name,tot=sys.argv[1],float(sys.argv[2]); C=Climb('./hd2','LIVE 1200000',tt=6); C.vb=0; L=C.L; dl=lambda: tot-(time.time()-C.T); g=L.b.gi
for c in sys.argv[3].split(): L.p.stdin.write(f'-11 {c}.cert\n'); L.p.stdin.flush(); C.say('load',c,L.p.stdout.readline().strip())
DOOR='꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝 멩꽝 푼체꽝 학산꽝'.split(); DG=sorted({g[w] for w in DOOR}); L.p.stdin.write(f"-9 {len(DG)} {' '.join(map(str,DG))}\n")
R=['면흉','면벨벳','면플란넬','면후란넬','면절정쟁']; A5=[nm(c) for c in '긍억쟁험혜']; key=[]
def q(tag,keep,ws,y,t):
    u=[w for w in FW if w not in keep]+ws; r=C.ask(u,y,min(t,max(.3,dl()))); a=L.last.split(' p ')[1].split(); C.say(tag,r,'%.1fs'%L.sec,a[0]+'/'+a[2] if r=='?' else '',L.nb)
    if r!='?': key.append((L.id(),y,list(u),int(r=='W')))
    return r
q('A5',A5,[],'면',5)
for x in R: q('A5+'+x,A5+[x],[],'면',12)
q('A5+R',A5+R,[],'면',25)
for w in '착샷 착즙'.split(): q('6: 착 '+w,A5,['면착',w],w[-1],20)
q('6: 착',A5,['면착'],'착',10); q('six',A5+['면착'],[],'면',10)
import dumpq; dumpq.save(L,key,name); C.say('saved',len(key))
