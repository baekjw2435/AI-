# ex2.py 판 씨앗 시간 : 이기는 단어를 미리 알려 주고 지울 수 있는 만큼 지운 판(가장 유리한 조건)이 커질 때 얼마나 느는가. 여러 개씩 더하기(방식 6)의 모든 시간도 잰다
from lim2 import *; import time; kind,sd,LIM=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); D=hangisa() if kind=='han' else gue(); E=len(D.TY); rnd=random.Random(sd*1000+7+(kind=='gue')); r2=random.Random(5); t0=time.time(); out=open(f'em_{kind}_{sd}.js','w'); SY=[s for s in D.T if len(D.T[s])>=2]; st=E*0.059
def keep(r): return {k:v for k,v in r.items() if k not in('U','err','rc')}
while time.time()-t0<LIM:
    od=list(range(E)); rnd.shuffle(od); s=rnd.choice(SY) if kind=='han' or rnd.random()<.6 else '면'; k=int(0.24*E/st) if kind=='han' else int(0.3*E/st)
    while int(k*st)<=E and time.time()-t0<LIM:
        n=int(k*st); on=set(od[:n]); a=go(D,s,0,[1]*E,on,0,6); 
        if a['답'] in('모름','죽음'): break
        turn=0 if a['답']=='우리승' else 1
        if a['자리']<200: k+=1; continue
        h=go(D,s,turn,[1]*E,on,4,6)
        if 'U' not in h: break
        U=set(h['U']); base=go(D,s,turn,[int(j in U) for j in range(E)],on,0,6); R=dict(kind=kind,sd=sd,s=s,n=n,k=k,full=keep(a),hist=keep(h),base=keep(base)); t1=time.time(); ch=max(1,len(U)//4); tried=0; best=base
        L=sorted(U); r2.shuffle(L); i=0
        while time.time()-t1<8 and (ch>1 or i<len(L)):
            if i>=len(L): ch=max(1,ch//2); L=sorted(U); r2.shuffle(L); i=0
            V=U-set(L[i:i+ch]); q=go(D,s,turn,[int(j in V) for j in range(E)],on,0,1.5); tried+=1
            if q['답']=='우리승' and 'U' in q: U=set(q['U']); best=q; L=[x for x in L if x in U or x in L[:i]]; L=[x for x in L if x in U]; i=min(i,len(L))
            else: i+=ch
        R['min']=keep(best); R['min끝']=ch==1 and i>=len(L); R['tried']=tried; R['batch']=keep(go(D,s,turn,[0]*E,on,6,10)); R['turn']=turn; out.write(json.dumps(R,ensure_ascii=False)+'\n'); out.flush(); k+=1
