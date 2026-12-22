"""python3 pairs.py exe 옵션 총초 이름 '겅,벚;겅,사' t목록   두 단어 판: 꾼둑 두 장 쓴 판 → 한 장 → 처음, 길목(면을 받는 국면) 짧게"""
import sys; from hub6 import *
exe,opt,tot,name=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; PR=[tuple(x.split(',')) for x in sys.argv[5].split(';')]; TL=[float(x) for x in sys.argv[6].split(',')]
C=Climb(exe,opt,tt=8); K0,K1,K2=[],['꾼둑'],['꾼둑','꾼둑꾼둑']; CX=[K2,K1,K0]; G1=['꾼둑','둑슨','슨몽','몽탄면']
for X in PR:
    for x in X:
        for D in CX+[G1]: C.ask(U([x],D),t=1)
C.say('준비',C.L.nb,len(C.LOG),collections.Counter(C.done.values()))
for i,t in enumerate(TL):
    for X in PR:
        for D in CX:
            u=U(X,D)
            if time.time()-C.T>tot or ('면',frozenset(u)) in C.done: continue
            r=C.ask(u,t=t); C.say(''.join(X),' '.join(D),r,'%.1fs'%C.L.sec,'%.0fk'%(C.L.nodes/1e3),'상자',C.L.nb,C.L.last.split(' p ')[1].split(' rootbox')[0] if r=='?' else '')
            if r=='?':
                c=collections.Counter(); hs=[(nleft(C.L,v),-n,v) for n,v in C.hubs(24)]; hs.sort(key=lambda a:a[:2])
                for m,n,v in hs: 
                    if set(v)!=set(u): c[(m,C.ask(v,t=0.5*1.5**i))]+=1
                C.say('   길목',dict(c))
            else: C.hubs(0)
    if time.time()-C.T>tot: break
    C.save(name)
C.save(name); C.say('저장',len(C.LOG),collections.Counter((q[1],q[3]) for q in C.LOG)); 
for X in PR: print(X,[C.done.get(('면',frozenset(U(X,D))),'?') for D in (K0,K1,K2)])
