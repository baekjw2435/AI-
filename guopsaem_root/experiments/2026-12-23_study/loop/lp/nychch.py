"""nychch.py 이름 바탕 글자 말 : '우리 글자'를 푼 자리 가운데 그 말이 남아 있는 곳들이 무엇으로 이겼는지, 못 푼 뉘 잎과 말마다 무엇이 다른지, 이긴 말 글자별로"""
import sys,os,json,collections,random; sys.path[:0]=['.','lp','cross']; import hl
import numpy as np
A,BN,LT,WD=sys.argv[1:5]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); E=os.environ; B=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in B for g in [e.gi[w]]*len(e.g[e.gi[w]])]
ix=e.ix; S=e.S; N=len(e.g); cap=np.array([len(g) for g in e.g]); kid=lambda x:KN[KS[x]:KS[x]+KL[x]].tolist(); w=e.gi[WD]
def vec(p):
    v=np.zeros(N,int); np.add.at(v,np.array(pre+[int(t) for t in p]),1); return cap-v
X=np.nonzero((Y==ix[LT])&(R==1)&(V==1))[0].tolist(); P={x:path(x) for x in X}; M={x:vec(P[x]) for x in X}; K=[x for x in X if M[x][w]>0]; print('푼 우리',LT,len(X),f'그중 {WD} 남음',len(K)); win=collections.defaultdict(list)
for x in K:
    k=sorted({S[int(Y[z])] for z in kid(x) if V[z]==0}) or ['(상자로 덮임)']
    for s in k: win[s].append(x)
U=[d for d in map(json.loads,open(f'lp/{A}.one')) if d[1]==ix[LT] and d[3]==1]; b=np.array([vec(d[4]) for d in U]); fb=(b>0).mean(0); print('못 푼 잎',len(U))
for s,l in sorted(win.items(),key=lambda q:-len(q[1]))[:6]:
    a=np.array([M[x] for x in l]); fa=(a>0).mean(0); d=fb-fa; q=np.argsort(-abs(d))[:12]; h=collections.Counter(''.join(S[int(o_)] for o_ in []) for x in l); cv=collections.Counter(len(P[x]) for x in l); near=min((int(np.abs(b-M[x]).sum(1).min()),x) for x in l); print(f'■ {s} {len(l)}곳 깊이 {min(cv)}~{max(cv)} 못 푼 잎과 가장 가까운 차이 {near}'); print('   푼 곳/못 푼 잎:',' | '.join(f'{e.g[g][0]} {fa[g]:.2f}/{fb[g]:.2f}' for g in q))
n_=[(x,min(int(z) for z in np.abs(b-M[x]).sum(1))) for x in K]; n_.sort(key=lambda q:q[1]); 
for x,m in n_[:4]:
    i=int(np.abs(b-M[x]).sum(1).argmin()); df=b[i]-M[x]; print('가까운 짝 푼',x,'잎',U[i][0],'차이',m,'잎에만 남음',[e.g[g][0] for g in np.nonzero(df>0)[0]],'푼 곳에만 남음',[e.g[g][0] for g in np.nonzero(df<0)[0]])
