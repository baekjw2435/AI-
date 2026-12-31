"""keyw.py 이름 바탕 개수 초 : 꼭 뚫어야 할 길목(crit 의 need)마다 열쇠 말(KW)을 하나씩 모두 빼고(남은 벌 전부) 묻는다. 어떤 말이 거의 모든 길목을 바로 푸는지 본다. 이미 지나온 길에서 다 쓴 말은 '씀'. 환경 SD PT KW"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','44')); T0=time.time()
KW=os.environ.get('KW','면쟁,쟁첩,틀기름,면긍,첩첩,휼방지쟁,겅겅,늠균,뻑하면,형성면,춤가락').split(','); sys.setrecursionlimit(10**6); kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); ny=ix['뉘']; cs={x for x in range(n0) if Y[x]==ny and R[x]==1 and L[x] and V[x]<0}; memo={}
def need(x):
    if V[x]>=0: return frozenset()
    if x in memo: return memo[x]
    k=[] if x in cs or x>=n0 else [z for z in kid(x) if V[z]<0 and z<n0]
    memo[x]=frozenset([x]) if not k else min((need(z) for z in k),key=len) if R[x] else frozenset().union(*(need(z) for z in k)); return memo[x]
q=sorted(need(int(o.root))); print('길목',len(q),'뉘',sum(x in cs for x in q)); rn=np.random.default_rng(int(os.environ.get('SD','1'))); rn.shuffle(q)
C={w_:collections.Counter() for w_ in KW}; m=0; any_=0
for x in q:
    if m>=int(NM) or time.time()-T0>PT: break
    u=pre+[int(t) for t in path(x)]; a=np.array(cap); np.subtract.at(a,u,1); m+=1; row=[]; want='W' if R[x] else 'L'
    for w_ in KW:
        g=e.gi[w_]
        if a[g]<=0: C[w_]['씀']+=1; row.append('-'); continue
        z=ask(int(Y[x]),u+[g]*int(a[g]),LM,1)[0]; z='o' if z==want else 'X' if z in 'LW' else '?'; C[w_][z]+=1; row.append(z)
    any_+='o' in row; print(x,Sy[Y[x]],'우리' if R[x] else '상대','깊이',len(u)-len(pre),' '.join(row),flush=True)
print('본 길목',m,'하나라도 되는 것',any_); [print(' ',w_,dict(C[w_])) for w_ in sorted(KW,key=lambda w_:-C[w_]['o'])]; w.close()
