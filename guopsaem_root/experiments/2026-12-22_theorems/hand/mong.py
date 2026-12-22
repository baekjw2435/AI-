from core import *
F=load('full'); lab,C,log=core(F,'면')
live=[w for w in C if w[-1]=='몽' and w[0]!='몽']; print('live doors of 몽',live)
alld=[w for w in F if w[-1]=='몽' and w[0]!='몽' and w!='슨몽']; print('all doors',len(alld),alld)
for D in (live,alld):
    D=[w for w in D if w!='슨몽']; L=[w for w in F if w not in D]; lab,C,log=core(L,'면'); S={w[0] for w in L}
    print('full minus',len(D),'->',len(L),'words; label 면',lab.get('면'),'꾼',lab.get('꾼'),'core',len(C),'#W',sum(v=='W' for v in lab.values()),'#L',sum(v=='L' for v in lab.values()),'L:',[s for s in lab if lab[s]=='L'][:60])
    e=[w for w in C if w[0]=='면']; print(' exits of 면 left',e, 'live syllables',len({w[-1] for w in C}))
