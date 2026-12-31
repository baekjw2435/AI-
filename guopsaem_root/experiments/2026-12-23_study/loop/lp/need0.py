"""need0.py 이름 바탕 : 자식으로는 답이 정해졌는데 굳지 않은 자리들을 모아, 실제 다음 판(쓴 단어 그대로)이 상자로 덮이는지 하나씩 본다"""
import sys; A,BN=sys.argv[1:3]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_)
Z=[]
for x in np.nonzero((L>0)&(V<0))[0].tolist():
    k=KN[KS[x]:KS[x]+KL[x]]
    if len(k) and (R[x]==0 and (V[k]==1).all() or R[x]==1 and (V[k]==0).any()): Z.append(x)
print('정해졌는데 안 굳은 자리',len(Z),'바탕',sum(x<n0 for x in Z),collections.Counter((Sy[int(Y[x])],int(R[x])) for x in Z).most_common(8)); c2=collections.Counter()
for x in Z[:60]:
    u=pre+[int(t) for t in path(x)]; a=np.array(cap); np.subtract.at(a,u,1); K=[g for g in range(N) if a[g]>0 and int(Y[x]) in src[g] and to[g]>=0]
    w.write(f"-78 {len(K)} "+' '.join(f"{to[g]} {len(u)+1} {' '.join(map(str,u+[g]))}" for g in K)+'\n'); w.flush(); q=r.readline().split()[1] if K else ''; mine={int(Y[z]):(int(z),int(V[z])) for z in KN[KS[x]:KS[x]+KL[x]]}
    s1,t1=ask(int(Y[x]),u,1.0,0); c2[(int(R[x]),s1)]+=1; miss=[nm(g) for g,o_ in zip(K,q) if (o_=='?' if R[x]==0 else False)]; print(x,'바탕' if x<n0 else '새',Sy[int(Y[x])],'깊이',len(u)-len(pre),'바람','이김' if R[x] else '짐','수',len(K),'목록',KL[x],'판정',q,'다시 물음',s1,round(t1,2),'안 덮인 수',miss[:6],'목록의 자식',[(Sy[y_],v_[1],'바탕' if v_[0]<n0 else '새') for y_,v_ in mine.items()][:5],flush=True)
print(dict(c2)); w.close()
