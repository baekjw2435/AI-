"""truth.py 이름 바탕 개수 초 : 길목(우리 뉘)에서 되돌이 짝을 몇 개만 남기고 뺀 판들을 물어, 남은 짝 수에 따라 답이 이김에서 짐으로 바뀌는지 본다. 바뀌면 원래 길목도 지는 자리일 수 있다. 환경 SD=난수, PT=길목마다 쓸 시간"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','9'))
rn=np.random.default_rng(int(os.environ.get('SD','1'))); ny=ix['뉘']; mn=ix['면']; Z=rn.permutation([x for x in range(n0) if Y[x]==ny and R[x]==1 and L[x] and V[x]<0]).tolist(); al=collections.defaultdict(collections.Counter)
for x in Z[:int(NM)]:
    u=pre+[int(t) for t in path(x)]; c=canon(u,mn,3); P=c[2] if c else []; t0=time.time(); C=collections.defaultdict(collections.Counter); k=len(P)
    for f in (1.0,.8,.6,.4,.2,0.0)*20:
        if time.time()-t0>PT: break
        m=round(f*k); d=[P[i] for i in rn.permutation(k)[:m]]; a,_=ask(ny,u+[g for p in d for g in p],LM,1); C[k-m][a]+=1; al[k-m][a]+=1
    print(x,'깊이',len(u)-len(pre),'남은 짝',k,'| 짝을 이만큼 남기면:',' '.join(f"{n}:"+'/'.join(f'{a}{v}' for a,v in sorted(q.items())) for n,q in sorted(C.items())),flush=True)
print('모두',{n:dict(q) for n,q in sorted(al.items())}); w.close()
