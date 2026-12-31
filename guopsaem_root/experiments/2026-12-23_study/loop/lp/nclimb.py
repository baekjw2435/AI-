"""nclimb.py 이름 바탕 길목들 초 : 길목(우리 뉘)에서 되돌이 짝을 다 뺀 판부터 풀고 하나씩 되살린다. 층마다 되살릴 짝을 짧은 시간부터(0.4, 1.5, 5, 초) 차례로 물어 가장 먼저 풀리는 짝을 되살린다. 상자가 쌓이면 다음 층이 쉬워지는지, 끝까지 가는지 본다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','50'))
ny=ix['뉘']; mn=ix['면']
for x in [int(t) for t in NM.split(',')]:
    u=pre+[int(t) for t in path(x)]; c=canon(u,mn,3); P=list(c[2]); t0=time.time(); left=list(P); lg=[]; a,t=ask(ny,u+[g for p in P for g in p],2,1); lg.append(f'바닥{a}{t:.1f}')
    while a=='W' and left and time.time()-t0<PT:
        ok=None
        for l in [v for v in (.4,1.5,5) if v<LM]+[LM]:
            for p in list(left):
                if time.time()-t0>PT: break
                q=[z for z in left if z is not p]; b,t=ask(ny,u+[g for z in q for g in z],l,1)
                if b in 'LW': ok=(p,b,t,l); break
            if ok: break
        if not ok: break
        a=ok[1]; left=[z for z in left if z is not ok[0]]; lg.append(f"{len(P)-len(left)}:{nm(ok[0][0])}{a}{ok[2]:.1f}{'' if ok[3]<1 else '*'}")
    print(x,'깊이',len(u)-len(pre),'짝',len(P),'되살린 것',len(P)-len(left),'남은 짝',' '.join(nm(p[0])+'-'+nm(p[1]) for p in left),'끝까지!' if not left else '',f'{time.time()-t0:.0f}초 |',' '.join(lg),flush=True)
w.close()
