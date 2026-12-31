"""how.py 이름 바탕 : 이 단계에서 애써 푼 '우리 뉘'·'우리 쟁' 자리는 어떤 답으로 풀렸나. 가진 상자로 자식들의 답을 하나씩 확인한다(-78)"""
import sys; A,BN=sys.argv[1:3]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_)
d_=np.load(f'lp/{A}.hs.npz',allow_pickle=True); xs=[int(x) for x in d_['xs']]
for y0 in ('뉘','쟁','락'):
    q=[x for x in xs if Y[x]==e.ix[y0] and R[x]==1 and V[x]==1 and TR[x]>=0.05]; q=q if len(q)<=150 else [q[i] for i in np.random.default_rng(1).choice(len(q),150,False)]; c=collections.Counter(); al=collections.Counter()
    for x in q:
        u=pre+[int(t) for t in path(x)]; a=np.array(cap); np.subtract.at(a,u,1); K=[g for g in range(N) if a[g]>0 and int(Y[x]) in src[g] and to[g]>=0]
        w.write(f"-78 {len(K)} "+' '.join(f"{to[g]} {len(u)+1} {' '.join(map(str,u+[g]))}" for g in K)+'\n'); w.flush(); r_=r.readline().split()[1]
        z=[nm(g) for g,o_ in zip(K,r_) if o_=='0']; al['모름' if not z else '있음']+=1
        for t in z: c[t]+=1
    print(y0,'살펴본 풀린 자리',len(q),dict(al),'이기는 답',c.most_common(12),flush=True)
w.close()
