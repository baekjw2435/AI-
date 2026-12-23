"""a형 판을 바꿔 가며 모든 글자의 승패. nex.py 총초 첫물음초 이름 뺄단어들(쉼표) 막을글자들(그 글자로 끝나는 단어 모두 뺌; - 이면 없음)"""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq
T,t,name,ex,bl=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]; U=NM+G+([] if ex=='-' else ex.split(',')); U+=[w for w in WW if w[-1] in bl and w not in U]; us=set(U)
C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=18); C.vb=0; t0=time.time(); o=collections.Counter(); 
for w in WW:
    if w not in us:
        for y in acc[w]: o[y]+=1
al=set(w[-1] for w in WW if w not in set(NM+G)); Sy=sorted([s for s in al if s in C.L.b.ix],key=lambda s:(o[s],s)); res={}; key=[]
while time.time()-t0<T:
    td=[s for s in Sy if s not in res]
    if not td: break
    for s in td:
        if time.time()-t0>T: break
        C.L.sett(t); r=C.L.ask2(U,s)
        if r!='?': res[s]=r; key.append((C.L.id(),s,U,int(r=='W')))
    print('%5.0f초 물음 %.2f초'%(time.time()-t0,t),'승',sum(r=='W' for r in res.values()),'패',sum(r=='L' for r in res.values()),'모름',len(Sy)-len(res),flush=True); t*=2
print('패:',''.join(s for s in Sy if res.get(s)=='L')); print('모름:',''.join(s for s in Sy if s not in res)); name=='-' or dumpq.save(C.L,key,name)
