"""fit.py 나갈파일 들어올파일.. : 음절마다 L1 로지스틱으로 '쓰인 단어 -> 받은 쪽 승' 을 배운다. 0 이 아닌 무게 = 길잡이 핵심 단어"""
import sys,json,collections,warnings; import numpy as np; warnings.filterwarnings('ignore'); from sklearn.linear_model import LogisticRegression; from scipy.sparse import csr_matrix
sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); E=len(e.G); X=collections.defaultdict(list); Y=collections.defaultdict(list)
for fn in sys.argv[2:]:
    for l in open(fn):
        v=[int(t) for t in l.split()]
        if len(v)>2: X[v[0]].append(v[2:]); Y[v[0]].append(v[1])
nm={i:s for s,i in reversed(list(e.ix.items()))}; out=[' '.join(str(len(g)) for g in e.G)]; rep=[]; H=N=B=0
def mat(x): r=[];c=[]; [ (r.extend([i]*len(u)),c.extend(u)) for i,u in enumerate(x)]; return csr_matrix((np.ones(len(r)),(r,c)),shape=(len(x),E))
for z in sorted(X):
    y=np.array(Y[z]); n=len(y); 
    if n<30 or min(y.sum(),n-y.sum())<4:
        w=(y.sum()+1)/(n+2); out.append(f"{z} {np.log(w/(1-w)):.4f} 0"); continue
    M=mat(X[z]); rng=np.random.RandomState(0); pm=rng.permutation(n); k=n*4//5; a,b=pm[:k],pm[k:]
    if len(set(y[a]))>1: m=LogisticRegression(l1_ratio=1,C=0.7,solver='liblinear').fit(M[a],y[a]); h=(m.predict(M[b])==y[b]).sum(); t=max(y[b].sum(),len(b)-y[b].sum()); H+=h; N+=len(b); B+=t
    m=LogisticRegression(l1_ratio=1,C=0.7,solver='liblinear').fit(M,y); w=m.coef_[0]; g=[i for i in np.argsort(-abs(w)) if abs(w[i])>0.05]; out.append(f"{z} {m.intercept_[0]:.4f} {len(g)} "+' '.join(f'{i} {w[i]:.4f}' for i in g)); rep.append((len(g),nm[z],n,[e.G[i][0]+('+' if w[i]>0 else '-') for i in g[:10]]))
open(sys.argv[1],'w').write('\n'.join(out)+'\n'); rep.sort(reverse=True); print('음절',len(X),'배운 음절',len(rep),f'안 본 자리 맞힘 {H/max(N,1):.3f} 많은 쪽 찍기 {B/max(N,1):.3f} ({N}곳)','단어 수 가운데값',int(np.median([r[0] for r in rep])) if rep else '')
for s in '활색칭득할표': print(s,[r for r in rep if r[1]==s])
