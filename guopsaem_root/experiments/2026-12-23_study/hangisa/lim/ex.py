# ex.py 판 씨앗 시간(초) 한계(초) : 묶음을 5.9%씩 늘리며 (1) 온전히 풀기 (2) 내 단어를 더해 가며 풀기: 진 길 전체 / 마지막 자리만 / 아무거나 (3) 그 단어를 미리 알 때 를 견준다
from lim import *; import time; kind,sd,LIM,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); D=hangisa() if kind=='han' else gue(); E=len(D.TY); rnd=random.Random(sd*1000+(kind=='gue')); t0=time.time(); out=open(f'ex_{kind}_{sd}.js','w'); SY=[s for s in D.T if len(D.T[s])>=2]; st=E*0.059
def keep(r): return {k:v for k,v in r.items() if k not in('U','err','rc')}
while time.time()-t0<LIM:
    od=list(range(E)); rnd.shuffle(od); s=rnd.choice(SY) if kind=='han' or rnd.random()<.6 else '면'; k=int(0.24*E/st) if kind=='han' else int(0.3*E/st); side=None
    while int(k*st)<=E and time.time()-t0<LIM:
        n=int(k*st); on=set(od[:n]); a=go(D,s,0,[1]*E,on,0,T); R=dict(kind=kind,sd=sd,s=s,n=n,k=k,full=keep(a)); turn=None if a['답']=='모름' else 0 if a['답']=='우리승' else 1
        if a['답']=='죽음': R['err']=a['err']; out.write(json.dumps(R,ensure_ascii=False)+'\n'); break
        if turn is not None and a['자리']<200: k+=1; continue
        if turn==1: R['full_p']=keep(go(D,s,1,[1]*E,on,0,T))
        R['hist']=keep(go(D,s,turn or 0,[1]*E,on,4,T)); R['hist2']=keep(go(D,s,turn or 0,[1]*E,on,5,T))
        for m,nm in ((1,'whole'),(2,'last'),(3,'rand')):
            for t in ((0,1) if turn is None else (turn,)):
                if nm!='whole' and turn is None: continue
                q=go(D,s,t,[0]*E,on,m,T); R[nm+(str(t) if turn is None else '')]=keep(q)
                if m==1 and q['답']=='우리승' and 'U' in q:
                    u=set(q['U']); R['known'+(str(t) if turn is None else '')]=keep(go(D,s,t,[int(j in u) for j in range(E)],on,0,T))
                    if q['증명']<20000 and turn is not None:
                        pf=f'c/p_{kind}_{sd}.txt'; z=go(D,s,t,[int(j in u) for j in range(E)],on,0,T,pf=pf)
                        if z['답']=='우리승' and 'U' in z: cert(D,s,t,on,z['U'],HERE+'/'+pf,f'c/{kind}_{sd}_{s}_{n}.json',f'{kind} {s} {n}')
        R['turn']=turn; out.write(json.dumps(R,ensure_ascii=False)+'\n'); out.flush()
        if turn is None and all(R.get('whole'+x,{}).get('답')!='우리승' for x in '01'): break
        k+=1
