"""one1.py 이름 바탕 개수 초 : 못 푼 면L 자리에서 되돌이 짝을 딱 하나씩만 뺀 판을 모두 묻는다. 0.02초 안에 답하면 이미 가진 상자로 풀린 것"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("y0=ix[os.environ")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM)
y0=ix['면']; Z=[x for x in range(n0) if Y[x]==y0 and R[x]==0 and L[x] and V[x]<0]; Z=rng.permutation(Z).tolist(); T0=time.time(); tot=collections.Counter(); m=0
for x in Z:
    if m>=int(NM) or time.time()-T0>TL: break
    u=pre+[int(t) for t in path(x)]; c=canon(u,y0,3)
    if c is None: continue
    m+=1; o_=[]
    for p in c[2]:
        q,t=ask(y0,u+list(p),LM,1); k='있던 상자' if q in 'LW' and t<0.02 else '새로 풀림' if q in 'LW' else '모름'; tot[k+(q if q in 'LW' else '')]+=1; o_.append((nm(p[0]),q,round(t,2)))
    print(x,'깊이',len(u)-len(pre),'짝',len(c[2]),'풀림',sum(q in 'LW' for _,q,_ in o_),'| 모름:',' '.join(a for a,q,_ in o_ if q not in 'LW'),flush=True)
print(m,'곳',dict(tot)); w.close()
