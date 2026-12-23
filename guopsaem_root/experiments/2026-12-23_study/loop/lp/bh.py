import sys,os,time,json; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G
F=['팡청현','궐획','덕현','덕산현','균현']; T=float(sys.argv[1]); opts=sys.argv[2]; tot=[]
for sd in map(int,sys.argv[3].split(',')):
    e=Eng(NM+G,sys.argv[4] if len(sys.argv)>4 else './lp/coreQ',tt=10,opts=f'LIVE 300000;NOISE 3;SEED {sd};'+opts); r=[]
    for w in ('늠름','첩첩','객객'):
        n=0; t0=time.time()
        while time.time()-t0<T:
            e.sett(min(4,T-(time.time()-t0)+.1)); a=e.ask2(NM+G+F+[w],w[-1]); n+=e.nodes
            if a!='?': break
        r.append(f'{w}{a}{n//1000}k/{time.time()-t0:.1f}초')
    print(opts or '없음','씨앗',sd,' '.join(r),'상자',e.nb,flush=True); e.p.kill()
