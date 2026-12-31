"""prom.py 이름 바탕 초 : 실행기의 버티는 잎들을 뉘우춤 막은 바탕판에 비춰 본다. 바탕에서도 바라던 답이면 '가망 있음', 아니면 '가망 없음'. 가망 있는 것과 없는 것을 골라 같은 시간으로 물어 풀리는 비율을 견준다"""
import sys; A,BN,SEC=sys.argv[1:4]; sys.argv=['amp3.py',A,BN,'1','1']; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def kids(y,b):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace("LM=float(LM)","LM=1.0"); exec(s_); SEC=float(SEC); nw_=e.gi['뉘우춤']; T0=time.time()
X=np.nonzero((L>0)&(V<0))[0].tolist(); lf=[x for x in X if not any(V[z]<0 for z in KN[KS[x]:KS[x]+KL[x]])]; P_={x:[int(t) for t in path(x)] for x in lf}; ps=' '.join(map(str,pre)); pl=len(pre)
def batch(Q,sec):
    R_=[]
    for i in range(0,len(Q),200):
        q=Q[i:i+200]; w.write(''.join(f"-60 {y} {pl+len(v)} {ps} {' '.join(map(str,v))} 0 {sec} 20000\n" for y,v in q)); w.flush(); R_+=[(r.readline().split() or ['!'])[0] for _ in q]
    return R_
print('버티는 자리',len(X),'잎',len(lf),f'{time.time()-T0:.0f}초',flush=True); q=[x for x in lf if nw_ not in P_[x]]; b=batch([(int(Y[x]),P_[x]+[nw_]) for x in q],0.0002); G=[x for x,a in zip(q,b) if a==('W' if R[x]==1 else 'L')]; H=[x for x,a in zip(q,b) if a in 'LW' and a!=('W' if R[x]==1 else 'L')]; aft=[x for x in lf if nw_ in P_[x]]
print('뉘우춤 전의 잎',len(q),'가망 있음',len(G),'가망 없음',len(H),'바탕도 모름',len(q)-len(G)-len(H),'| 뉘우춤을 이미 쓴 잎',len(aft),f'{time.time()-T0:.0f}초',flush=True)
print('가망 있는 잎: 바라는 답',collections.Counter('우리 이김' if R[x]==1 else '상대 짐' for x in G),'글자',collections.Counter(Sy[int(Y[x])] for x in G).most_common(10),'애쓴 시간',np.percentile(TR[G],[10,50,90]).round(2) if G else '')
np.savez('lp/prom.npz',G=np.array(G),H=np.array(H),aft=np.array(aft))
for tag,Z in (('가망 있음',G),('가망 없음',H),('뉘우춤 쓴 뒤',aft)):
    Z=rng.permutation(Z).tolist(); n_=0; c=collections.Counter(); t1=time.time()
    for x in Z:
        if time.time()-t1>SEC/3: break
        a,t=ask(int(Y[x]),pre+P_[x],0.3,1); n_+=1; c['바란 답' if a==('W' if R[x]==1 else 'L') else '반대 답' if a in 'LW' else '모름']+=1
    print(tag,'물은 것',n_,dict(c),f'{time.time()-t1:.0f}초',flush=True)
w.close()
