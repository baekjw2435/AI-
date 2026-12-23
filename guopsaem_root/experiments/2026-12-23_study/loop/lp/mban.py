"""여러 글자를 함께 막은 a형: 몇 글자 풀리나. mban.py 판당초 나눔 몇째 묶음.. (묶음=막을 글자들[/쓴단어,..])"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G,Sy
T=float(sys.argv[1]); n,k=int(sys.argv[2]),int(sys.argv[3])
for g in sys.argv[4:][k::n]:
    z,_,c=g.partition('/'); ban=[w for w in WW if w[-1] in z and w not in NM and w!='셸락']+[w for w in c.split(',') if w]
    e=Eng(list(dict.fromkeys(NM+G+ban)),'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); t0=time.time(); left=[s for s in Sy if s!='면']; t=.02; V={}
    while left and time.time()-t0<T:
        r2=[]
        for s in left:
            if time.time()-t0>T: r2.append(s); continue
            e.sett(t); r=e.ask2([],s)
            if r=='?': r2.append(s)
            else: V[s]=r
        left=r2; t*=2.5
    e.p.kill(); print(g,'풀림',len(V),'승',sum(r=='W' for r in V.values()),'%.0f초'%(time.time()-t0),'못 푼',''.join(left)[:70],'| 락 톤 창 팡 현 획:',*[V.get(s,'?') for s in '락톤창팡현획'],flush=True)
