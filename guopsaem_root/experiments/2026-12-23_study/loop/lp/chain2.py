"""되살리기 계단: a형에서 단어를 뺀 판을 풀고, 배운 상자를 간직한 채 단어를 하나씩 되살린다.
chain.py 이름 "빼는단어들(되살릴 차례대로)" 단마다초,.. LIVE [넘어갈 비율] """
import sys,time,os; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq,json
name,rm,Ts,live=sys.argv[1],[w for w in sys.argv[2].split(',') if w],[float(x) for x in sys.argv[3].split(',')],int(sys.argv[4]); go=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
C=Climb('./core',f'LIVE {live};NOISE 3;SEED 1;'+os.environ.get('OPT',''),tt=14); C.vb=0; u0=NM+G; o=collections.Counter(y for w in WW if w not in set(u0) for y in acc[w]); T0=time.time(); TG=['객객','첩첩','늠름']
def mem(): 
    try: return int([l for l in open(f'/proc/{C.L.p.pid}/status') if l.startswith('VmRSS')][0].split()[1])>>20
    except Exception: return -1
hist={}
for k in range(len(Ts)):
    cut=rm[k:]; U=u0+cut; Sy=sorted({w[-1] for w in WW if w not in set(U)}&set(C.L.b.ix),key=lambda s:(o[s],s)); Q=[(s,()) for s in Sy]+[(w[-1],(w,)) for w in TG]; res={}; ids=[]; t0=time.time(); t=.05; last=0
    # 앞 단에서 쉽게 풀린 글자부터
    pr=hist.get(k-1,{}); Q.sort(key=lambda q:pr.get(q,9e9))
    sec={}
    while time.time()-t0<Ts[k] and len(res)<len(Q)*go:
        for q in Q:
            if q in res or time.time()-t0>Ts[k]: continue
            C.L.sett(min(t,Ts[k]-(time.time()-t0)+.1)); r=C.L.ask2(U+list(q[1]),q[0])
            if r!='?': res[q]=r; sec[q]=time.time()-t0; ids.append((C.L.id(),q[0],U+list(q[1]),int(r=='W')))
        print('%5.0f'%(time.time()-T0),'뺀 단어',len(cut),'%.0f초 물음 %.2f초'%(time.time()-t0,t),'풀림 %d/%d'%(len(res),len(Q)),'승',sum(v=='W' for v in res.values()),'목표',''.join(res.get((w[-1],(w,)),'?') for w in TG),'상자',C.L.nb,'메모리 %dG'%mem(),flush=True); t*=2
    hist[k]=sec; json.dump({' '.join(q[1])+'>'+q[0]:v for q,v in res.items()},open(f'lp/{name}_{len(cut)}.json','w'),ensure_ascii=False)
    print('== 뺀',','.join(cut),'| 모름',' '.join(''.join(q[1])+q[0] for q in Q if q not in res)[:300],flush=True)
    p=f'lp/{name}_{len(cut)}'; 
    if os.path.exists(p+'.cert'): os.remove(p+'.cert')
    os.mkfifo(p+'.cert'); x=__import__('subprocess').Popen(f'xz -T1 -1 -c < {p}.cert > {p}.cert.xz',shell=True); dumpq.save(C.L,ids,p); x.wait(); os.remove(p+'.cert')
