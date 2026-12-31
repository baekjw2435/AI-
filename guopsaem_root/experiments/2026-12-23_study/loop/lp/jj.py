"""jj.py 이름 바탕 개수 초 : 못 푼 '우리 쟁' 바탕 자리에서 쟁쟁(또는 ANS)으로 넘긴 뒤 상대의 답을 하나씩 묻는다. 상대 답마다 우리가 이기면(W) 막은 것. 못 막은 답이 무엇인지 모은다. 환경 SD PT ANS"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','44')); T0=time.time(); AN=e.gi[os.environ.get('ANS','쟁쟁')]
rn=np.random.default_rng(int(os.environ.get('SD','1'))); jj=ix['쟁']; Z=[x for x in range(n0) if Y[x]==jj and R[x]==1 and L[x] and V[x]<0]; print('못 푼 우리 쟁',len(Z)); Z=rn.permutation(Z).tolist()
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g] and to[g]>=0]
C=collections.Counter(); W_=collections.Counter(); m=0
for x in Z:
    if m>=int(NM) or time.time()-T0>PT: break
    u=pre+[int(t) for t in path(x)]
    if AN not in kids(jj,u): C['그 답 없음']+=1; continue
    m+=1; b=u+[AN]; R_1={g:ask(to[g],b+[g],LM,1) for g in kids(to[AN],b)}; un=[g for g in R_1 if R_1[g][0] not in 'LW']; bad=[g for g in R_1 if R_1[g][0]=='L']; f='상대가 이김' if bad else '풀림' if not un else '남음'; C[f]+=1
    for g in un+bad: W_[nm(g)+('!' if g in bad else '')]+=1
    print(x,'깊이',len(u)-len(pre),f,'막음',len(R_1)-len(un)-len(bad),'못 막음',[nm(g) for g in un],'상대가 이기는 답',[nm(g) for g in bad],flush=True)
print(dict(C),dict(W_.most_common())); w.close()
