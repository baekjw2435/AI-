"""차례 구별 + B에게 막은 단어. 글자마다 돌아가며 배우고 바퀴 사이에 목표에 집중한다.
rrot.py 막은단어+..|- 항상뺀단어,.. 총초 시작계단 [씨앗]   계단 k: 균현 덕산현 덕현 팡청현 궐획 중 앞 k개를 되살린 판부터"""
import sys,time; sys.path[:0]=['.','lp']; from role import *
ban=set(sys.argv[1].split('+'))-{'-'}; fix=[w for w in sys.argv[2].split(',') if w not in('','-')]; T=float(sys.argv[3]); k0=int(sys.argv[4]); sd=sys.argv[5] if len(sys.argv)>5 else '1'
H=[w for w in ['균현','덕산현','덕현','팡청현','궐획'] if w not in fix]; t0=time.time(); R=Role('',ban,used0=NM+G+fix,tt=13,live=400000,opts=f'NOISE 3;SEED {sd}'); el=lambda: time.time()-t0
TG=('늠름','첩첩','객객')
for k in range(k0,len(H)+1):
    rm=H[k:]; res={}; tg={}; t=.05; Q=[(y,b) for y in R.ix for b in (0,1)]; print('%4.0f == 뺀 %s 막음 %s'%(el(),','.join(fix+rm) or '-','+'.join(ban)),flush=True)
    while el()<T and len(tg)<3:
        for q in Q:
            if q in res: continue
            if el()>T: break
            r=R.ask(rm,q[0],q[1],t)
            if r!='?': res[q]=r
        for w in TG:
            if w in tg or el()>T: continue
            r=R.ask(rm+[w],w[-1],0,min(t*40,60,max(.1,T-el())))
            if r!='?': tg[w]=r; print('%4.0f   %s %s %.1f초 노드 %dk'%(el(),w,{'B':'B 승(진짜)','A':'깨짐(어림)'}[r],R.sec,R.nodes//1000),flush=True)
        c=collections.Counter(res.values()); print('%4.0f   바퀴 %.2f초 풀림 %d/%d B %d A %d 목표 %s'%(el(),t,len(res),len(Q),c['B'],c['A'],' '.join(w+tg.get(w,'?') for w in TG)),flush=True); t*=2
    print('%4.0f   깨진 받기(B가 받고 짐) %s'%(el(),''.join(y for (y,b),r in res.items() if b and r=='A')),flush=True)
    if 'A' in tg.values() or el()>T: break
