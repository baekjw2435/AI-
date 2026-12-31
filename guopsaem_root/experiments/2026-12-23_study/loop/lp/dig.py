"""dig.py 이름 바탕 길목 초 : 길목 + LN(쉼표로 이은 말들) 뒤 자리에서 답을 하나씩 묻고, 모르는 답마다 한 수 더 들어가 상대(또는 우리)의 모르는 답을 적는다. 환경 LN D2(두 번째 층 초)"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); D2=float(os.environ.get('D2','0.4')); PT=float(os.environ.get('PT','40')); T0=time.time()
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [(g,int(a[g])) for g in range(N) if a[g]>0 and y in src[g]]
for x in [int(t) for t in NM.split(',')]:
    for ln in os.environ['LN'].split('/'):
        L_=[e.gi[t] for t in ln.split(',') if t]; b=pre+[int(t) for t in path(x)]+L_; y=to[L_[-1]] if L_ else int(Y[x]); me=bool(R[x])==(len(L_)%2==0); r0=ask(y,b,LM,1)[0]
        print(x,ln.split(',')[-4:],'우리' if me else '상대',Sy[y],'=',r0,'(바라는 것','W)' if me else 'L)',flush=True)
        if r0 in 'LW': continue
        for g,c in kids(y,b):
            if time.time()-T0>PT: print('  시간'); break
            z=ask(to[g],b+[g],LM,1)[0]; s=nm(g)+(f'x{c}' if c>1 else '')
            if z in 'LW': print('  ',s,'낸 쪽이 '+('이김 ***' if z=='L' else '짐')); continue
            k=[(h,ask(to[h],b+[g,h],D2,1)[0]) for h,_ in kids(to[g],b+[g])]; print('  ',s,'모름 → 받은 쪽의 답: 이기는 답',[nm(h) for h,q in k if q=='L'],'모름',[nm(h) for h,q in k if q not in 'LW'],'지는 답',sum(q=='W' for h,q in k),flush=True)
w.close()
