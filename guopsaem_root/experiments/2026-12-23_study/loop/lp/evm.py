"""evm.py 이름.. : 답(이김/짐)을 맞히는 힘. 지금 쓰는 값만 / 쓴 단어까지 본 것 비교. 앞 70%로 배우고 뒤 30%로 시험"""
import sys; import numpy as np, scipy.sparse as sp, lightgbm as lgb; from sklearn.linear_model import LogisticRegression; from sklearn.metrics import roc_auc_score as auc, log_loss as ll
for A in sys.argv[1:]:
    d=np.load(f'lp/{A}.evx.npz'); E=d['E']; H=d['H']; Y=d['Y']; R=d['R']; ptr=d['ptr']; W=d['W']; y=E[:,1]; n=len(y); r=np.repeat(np.arange(n),np.diff(ptr)); U=sp.csr_matrix((np.ones(len(W),np.float32),(r,W)),shape=(n,int(W.max())+1)); keep=np.asarray(U.getnnz(0)).ravel()>=50; U=U[:,np.nonzero(keep)[0]]
    a=np.log1p(np.minimum(H[:,0],1e3)); w=np.minimum(H[:,1],30); o=np.minimum(H[:,2],30); B=np.stack([a,np.minimum(w,6),np.maximum(w-6,0),np.minimum(o,6),np.maximum(o-6,0)],1); B=np.concatenate([B*R[:,None],B*(1-R)[:,None],R[:,None]],1); yl=sp.csr_matrix((np.ones(n),(np.arange(n),Y*2+R)),shape=(n,int(Y.max())*2+2)); base=sp.hstack([sp.csr_matrix(B),yl]).tocsr(); full=sp.hstack([base,U]).tocsr()
    k=int(n*.7); tr=np.arange(n)<k; te=~tr; hard=E[:,2]==1; print(A,'자료',n,'나눈 뒤 풀린 것',hard.sum(),'단어',U.shape[1]); out={}
    for nm,X in (('지금 값+글자',base),('+쓴 단어(선형)',full)):
        m=LogisticRegression(C=.3,max_iter=600).fit(X[tr],y[tr]); out[nm]=m.predict_proba(X[te])[:,1]
    D=np.column_stack([a,H[:,1],H[:,2],R,Y,np.diff(ptr)]); 
    for nm,X,c in (('나무: 지금 값',D,[4]),('나무: +쓴 단어',sp.hstack([sp.csr_matrix(D),U]).tocsr(),[4])):
        X=X.astype(np.float32); m=lgb.train(dict(objective='binary',learning_rate=.08,num_leaves=63,min_data_in_leaf=40,feature_fraction=.6,verbose=-1,num_threads=1,max_cat_threshold=64),lgb.Dataset(X[tr],y[tr],categorical_feature=c),300); out[nm]=m.predict(X[te])
    yt=y[te]; ht=hard[te]; p0=out['지금 값+글자']; amb=(p0>.1)&(p0<.9)
    for nm,p in out.items(): print(f'  {nm}: 모두 손실 {ll(yt,p):.4f} 구별력 {auc(yt,p):.4f} | 나눈 뒤 풀린 것 {ll(yt[ht],p[ht]):.4f} {auc(yt[ht],p[ht]):.4f} | 헷갈리는 것({amb.sum()}) {ll(yt[amb],p[amb]):.4f} {auc(yt[amb],p[amb]):.4f} 맞힘 {((p[amb]>.5)==yt[amb]).mean():.3f}')
