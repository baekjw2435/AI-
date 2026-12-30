"""fam.py 이름 바탕 글자 : 그 글자의 버티는 뿌리들이 지나온 단어가 얼마나 겹치는지 본다"""
import sys,os,collections; import numpy as np; G_=sys.argv[3]; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
X=[x for x in spl if x<n0 and e.S[Y[x]]==G_ and L[x] and V[x]<0]; U=[collections.Counter(path(x)) for x in X]; nm=lambda g:e.g[g][0]
f=collections.Counter(); [f.update(u.keys()) for u in U]; m=len(X); l=[sum(u.values()) for u in U]; print('자리',m,'길이',np.percentile(l,[0,50,100]),'언제나 쓴 묶음',sum(v==m for v in f.values()),'한 번이라도 쓴 묶음',len(f)); print('언제나',[nm(g) for g,v in f.items() if v==m][:40]); print('자주',[(nm(g),v) for g,v in f.most_common(70) if v<m])
print('마지막 단어들',collections.Counter(tuple(nm(g) for g in list(path(x))[-3:]) for x in X).most_common(12))
S=[frozenset(u.items()) for u in U]; print('서로 다른 집합',len(set(S)))
