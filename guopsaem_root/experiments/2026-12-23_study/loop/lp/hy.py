"""현 자리: 더 뺀 판에서 답별 승패. hy.py 뺀단어,.. 물음초 총초 [앞줄]"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM,G
cut=[w for w in sys.argv[1].split(',') if w!='-']; q,T=float(sys.argv[2]),float(sys.argv[3]); P=(sys.argv[4] if len(sys.argv)>4 else '늠름,늠균,균핵균,균락,락톤,톤팡질팡,팡팡,팡청현').split(','); y=P[-1][-1]
e=Eng(list(dict.fromkeys(NM+G+cut+P)),'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); t0=time.time(); U=list(dict.fromkeys(cut+P)); mv=[w for w in WW if y in acc[w] and w not in U+NM+G]; res={}; t=q
e.sett(q); print(y,'받는 쪽',e.ask2([],y),'%.1f초'%e.sec,flush=True)
while time.time()-t0<T and len(res)<len(mv):
    for w in mv:
        if w in res or time.time()-t0>T: continue
        e.sett(min(t,max(.2,T-(time.time()-t0)))); r=e.ask2([w],w[-1])
        if r!='?': res[w]=r; print(w,'받는 쪽',r,'%.1f'%(time.time()-t0),flush=True)
    t*=2
print('이기는 답',[w for w in mv if res.get(w)=='L'],'지는 답',[w for w in mv if res.get(w)=='W'],'모름',[w for w in mv if w not in res]); e.p.kill()
