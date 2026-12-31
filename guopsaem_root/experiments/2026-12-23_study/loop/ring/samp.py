"""samp.py 이름 바탕 글자들 개수 나올파일 : 못 푼 '진다' 자리를 뽑아 쓴 단어 목록으로 적는다"""
import sys,os,collections,json; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN,YS,NM,OUT=sys.argv[1:6]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); rng=np.random.default_rng(int(os.environ.get('SEED','1'))); pre=os.environ['PRE'].split(','); blk=[w for q in os.environ['BLK'].split(',') if q for w in e.g[e.gi[q]]]
U=[x for x in range(n0) if L[x] and V[x]<0]; print('못 푼 바탕',len(U),collections.Counter((e.S[Y[x]] if hasattr(e.S,'__getitem__') else Y[x],int(R[x])) for x in U).most_common(14)); res=[]
for y in YS:
    Z=[x for x in U if Y[x]==e.ix[y] and R[x]==0]
    for x in rng.choice(Z,min(len(Z),int(NM)),replace=False).tolist() if Z else []:
        c=collections.Counter(e.gi[w] for w in pre+blk); ws=list(pre+blk)
        for g in path(x):
            g=int(g); q=[w for w in e.g[g] if w not in ws]; ws.append(q[0])
        res.append([int(x),y,ws])
json.dump(res,open(OUT,'w'),ensure_ascii=False); print('뽑음',len(res),'쓴 단어 수',[len(r[2]) for r in res][:20])
