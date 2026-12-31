"""top1.py 이름 바탕 개수 초 : 못 푼 면L 자리(맨 위 판)에서 상대의 수마다 묻는다. 안 풀리는 수는 우리 답마다 묻고, 우리 답 가운데 '모름'의 상대 수까지 적는다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("y0=ix[os.environ")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM)
y0=ix[os.environ.get('G1','면')]; Z=[x for x in range(n0) if Y[x]==y0 and R[x]==0 and L[x] and V[x]<0]; Z=rng.permutation(Z).tolist() if int(NM)<5000 else [int(NM)]; T0=time.time(); C1=collections.Counter(); C2=collections.Counter()
for x in Z[:int(NM) if int(NM)<5000 else 1]:
    if time.time()-T0>TL: break
    u=pre+[int(t) for t in path(x)]; K=kids(y0,u); ra={g:q2(to[g],u+[g],LM) for g in K}; un=[g for g in K if ra[g] not in 'LW']; print(x,'깊이',len(u)-len(pre),'상대 수',len(K),'우리가 이김',sum(v=='W' for v in ra.values()),'상대가 이김',[nm(g) for g in K if ra[g]=='L'],'모름',' '.join(map(nm,un)),flush=True)
    for g in un: C1[nm(g)]+=1
    for g in un[:3]:
        K2=kids(to[g],u+[g]); sa={h:q2(to[h],u+[g,h],LM*.5) for h in K2}; print('    ',nm(g),'→ 우리 답: 이김',[nm(h) for h in K2 if sa[h]=='L'],'짐',sum(v=='W' for v in sa.values()),'모름',' '.join(nm(h) for h in K2 if sa[h] not in 'LW'),flush=True)
        for h in K2: C2[nm(g)+'→'+nm(h)]+=sa[h] not in 'LW'
print('모름인 상대 수',C1.most_common(12)); print('모름인 답',C2.most_common(12)); w.close()
