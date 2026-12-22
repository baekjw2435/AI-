"""random legal positions with few outside words left: w1 (worlds) against box14 (no worlds); W/L answers of w1 re-checked by certw.py"""
import sys, random, time, os; from worlds import *; import certw
rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); exe=sys.argv[3] if len(sys.argv)>3 else './w1'
L=start(1,'1 5 1 1',exe=exe,tt=4); G=start(1,'1 5 1 1',exe='./box14',tt=4); WW=setworlds(L)
REG=set('면사포구름 늠름 늠급 늠균 늠쩍 쩍쩍 쩍하면 면벚 벚꽃잎 잎덧거름'.split()); XM=[w for w in F if w[-1]=='면' and w not in REG]
OUT=[w for w in F if w[0]!='면' and w not in REG and w[-1]!='면']; ST=[('면벚 벚꽃잎 잎덧거름 늠름 늠균'),('면벚 벚꽃잎 늠름 늠균'),('면사포구름 늠름 늠균'),('면사포구름 늠름 늠균 늠급'),('면벚 벚꽃잎 잎덧거름 늠름 늠급 늠균'),('면벚 벚꽃잎 늠름 늠급 늠균')]
key=[w for w in OUT if w[0] in '급꾼둑슨몽잎끔뿔균욱늬럼' or w[-1] in '급꾼둑슨몽름잎쩍균끔뿔욱늬']
t=time.time(); n=bad=unk=dis=0; LOG=[]; c={'W':0,'L':0}; hitw=0
while time.time()-t<T:
    st=rng.choice(ST).split(); keep=set(rng.sample(OUT,rng.choice([40,80,150,250,400])))|set(rng.sample(key,rng.choice([10,30,60,100,len(key)])))
    if rng.random()<.5: keep|=set(LINE)|{'꾼둑'}
    if rng.random()<.3: keep-={rng.choice(LINE)}
    U=REM+st+[w for w in OUT if w not in keep]; free=[w for w in keep]
    for _ in range(8):
        y=rng.choice(rng.choice(free)) if rng.random()<.8 else rng.choice('급균꾼몽잎쩍름')
        if y=='면' or y not in L.b.ix: continue
        L.sett(1); a=L.ask2(U,y); G.sett(1); b=G.ask2(U,y); n+=1
        if a=='?' or b=='?': unk+=1
        elif a!=b: bad+=1; print('BAD',y,st,a,b,len(keep),flush=True)
        if a!='?': c[a]+=1; LOG.append((L.id(),y,U,int(a=='W')))
        elif b!='?': dis+=1
p=f'./tw{os.getpid()}.txt'; L.dumpall(p,[q[0] for q in LOG]); print('n',n,'bad',bad,'unk',unk,'w1? box14 ok',dis,c,'boxes',L.nb,G.nb,L.last.split('nodes')[0],flush=True)
t=time.time(); print(certw.check(F,[ws for _,ws in L.b.g],L.b.S,p,None,None,None,conv,LOG,WW),'%.0fs'%(time.time()-t)); os.remove(p)
