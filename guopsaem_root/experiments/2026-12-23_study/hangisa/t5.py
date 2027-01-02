# 줄인 판을 크기별로: 정확히 세기 / 정답 증명이 쓴 우리 단어만 / 거기서 상대 단어 잊기(걸린 것만 꺼냄). 우리 = 이기는 쪽
import sys,time,subprocess,json,random; from fg import *; sd=int(sys.argv[1]); LIM=float(sys.argv[2]); T=float(sys.argv[3]); E=len(TY); rnd=random.Random(sd); t0=time.time(); out=open(f't5_{sd}.js','w')
def go(s,turn,fl,on,secs):
    i=f"{len(D.SY)} {len(D.HD)} {E}\n"+'\n'.join(f"{len(D.H[c])} {' '.join(str(D.HI[h]) for h in D.H[c])}" for c in D.SY)+'\n'+'\n'.join(f"{D.HI[a]} {D.I[b]} {len(D.G[a,b]) if j in on else 0} {fl[j]}" for j,(a,b) in enumerate(TY))+f"\n{D.I[s]} {turn} {secs} 22 0 \n"
    l=subprocess.run(['bash','-c','ulimit -s unlimited; exec ./fg2'],input=i,capture_output=True,text=True).stdout.splitlines(); a=l[0].split(); return a[0],int(a[1]),float(a[2]),(l[1].split() if len(l)>1 else [])
SY=[s for s in D.T if len(D.T[s])>=2]
while time.time()-t0<LIM:
    od=list(range(E)); rnd.shuffle(od); s=rnd.choice(SY)
    for n in range(120,509,30):
        if time.time()-t0>LIM: break
        on=set(od[:n]); r=go(s,0,[1]*E,on,T); turn=0
        if r[0]=='상대승': turn=1; r=go(s,1,[1]*E,on,T)
        if r[0]!='우리승': out.write(json.dumps([sd,s,n,'모름',r[1],r[2]],ensure_ascii=False)+'\n'); out.flush(); break
        if r[1]<300: continue
        U={int(x) for x in r[3][5:]}; lost=int(r[3][3]); a=go(s,turn,[1 if i in U else 0 for i in range(E)],on,T); cnt=set(); it=0; tot=0; ok=True
        while it<80:
            it+=1; q=go(s,turn,[1 if i in U else 0 if i in cnt else 2 for i in range(E)],on,T); tot+=q[1]
            if q[0]!='상대승': break
            v=sorted(((int(x.split(',')[1]),int(x.split(',')[0])) for x in q[3][4:]),reverse=True)
            if not v: ok=False; break
            cnt|={g for _,g in v[:2]}
        out.write(json.dumps([sd,s,n,r[1],lost,len(U),a[0],a[1],q[0] if ok else '못찾음',q[1],it,tot,len(cnt)],ensure_ascii=False)+'\n'); out.flush()
