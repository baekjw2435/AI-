import sys,itertools,collections; from stair import *; import dumpq; from facts2 import play
L=start(5,'',exe='./core',tt=8); L.p.stdin.write('-20 LIVE 80000\n'); LOG=[]; t0=time.time(); done={}
G='꾼둑 둑슨 슨몽 몽탄면'.split(); GK={'객':['객꾼'],'억':['억지꾼'],'쟁':['쟁기꾼'],'험':['험담꾼'],'긍':['긍휼','휼방지쟁','쟁기꾼'],'혜':['혜휼','휼방지쟁','쟁기꾼']}
RX=lambda X:[w for w in FW if w not in [nm(x) for x in X]]
def ask(U,y='면',t=2):
    U=list(dict.fromkeys(U)); k=(y,frozenset(U))
    if done.get(k,'?')!='?': return done[k]
    L.sett(t); r=L.ask2(U,y); done[k]=r
    if r!='?': LOG.append((L.id(),y,U,int(r=='W')))
    return r
def out(*a): print('%4.0f'%(time.time()-t0),*a,flush=True)
P=lambda z:G+GK[z]
out('{긍험}@객',ask(RX('긍험')+P('객')),'{객험}@긍',ask(RX('객험')+P('긍')),'{객험}+휼형',ask(RX('객험')+['긍휼','휼형','형성면']),'{객험}@각 z',[z+ask(RX('객험')+P(z)) for z in '긍쟁혜억'])
out('첩첩 refutes 면역첩:',collections.Counter(ask([w for w in FW if w not in(nm(a),nm(b))]+['첩첩'],'첩') for a,b in itertools.combinations('긍억쟁험혜객착',2)))
# standard replies after the gate: every x in X loses to r(x)
R={'억':['억패듯','억샛잎'],'쟁':['쟁볕'],'험':['험드럼'],'긍':['긍휼'],'혜':['혜휼']}; c=collections.Counter(); bad=[]
for X in itertools.combinations('긍억쟁험혜',3):
    for z in '긍억쟁험혜':
        if z in X: continue
        ask(RX(X)+P(z),'면',3)
        for x in X:
            D=RX([y for y in X if y!=x])+P(z)
            if R[x][0] in D: c['reply already used']+=1; continue
            v=[ask(D+[r],r[-1],3) for r in R[x]]; k='L' if 'L' in v else v[0]; c[k]+=1
            if v[0]!='L': bad.append((''.join(X)+'@'+z,x,v))
out('standard replies',dict(c),bad)
pr=dict(gg='겅뚱 균탁 꽝꽝 꽝쇄 늠름 둑지꽝 뚱보균 볕뉘 쇄겅 첩첩 춤알못 탁객 톱톱 꾼둑꾼둑 눅눅 뜻밖 핀쌈 형애긍 휼방지쟁'.split(),ce='객첩 균탁 꽂을땜 꽝꽝 늠균 뿍뿍 섭섭 탁객 꾼둑꾼둑 듯샛바름'.split())
for rnd,t in enumerate((.5,2,4)):
    out('객긍@P1(험)',{w:ask(RX('객긍')+P('험')+[w],'면',t) for w in pr['gg']}); out('첩억@P1(험)',{w:ask(RX('첩억')+P('험')+[w],'면',t) for w in pr['ce']})
    out('W:',{(a,w):ask(RX(a)+P('험')+[w],'면',t) for a,w in (('객긍','객객'),('객억','객객'),('첩억','첩첩'),('첩긍','첩첩'))})
    if time.time()-t0>55: break
dumpq.save(L,LOG,'misc'); print('saved',len(LOG))
