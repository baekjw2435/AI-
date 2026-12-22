from crit2 import *
L=start(1.0,'1 5 1 1'); t=time.time()
for q in sys.argv[1:]:
    a,_,e=q.partition('+'); X=[nm(c) for c in a.split(',')]; e=[w for w in e.split(',') if w]
    for x in X: L.ask2([w for w in FW if w!=x]+e,'면')
    r=crit(L,X,e); print(q,'→', (f'증명에 쓴 단어 {r[0]}개, 급소: '+' '.join(w+(':?' if v=='?' else '') for w,v in r[1].items())) if r else L.last[:1]+' (급소 못 구함)','%.0f초'%(time.time()-t),flush=True)
