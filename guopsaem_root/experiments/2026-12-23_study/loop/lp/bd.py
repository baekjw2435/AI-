"""bd.py 이름 뿌리 막거나쓴단어,.. 씨앗(글자=W,..|-) : minb로 가장 작은 판을 구해 바탕 lp/이름.txt, 지운 단어 lp/이름.X, 산 단어 lp/이름.live, ~면 후보 lp/이름.cand 를 쓴다"""
import sys; sys.path[:0]=['lp']; from minb import *
nm,root,b,sd=sys.argv[1:5]; b=[w for w in b.split(',') if w]; seed=dict(x.split('=') for x in sd.split(',') if '=' in x)
A,lam,why,lv=minboard(root,set(b),seed); L=set(lv); X=[w for w in WW if w not in b and w not in L and any(s in A for s in acc[w])]; assert all(lam.get(w[-1])=='W' for w in X)
used=b+X; k=[w[1:] for w in WW if w[0]=='면' and w not in used]
open(f'lp/{nm}.txt','w').write('%'+'.'.join(k)+','+','.join(w for w in used if w[0]!='면')+'\n'); open(f'lp/{nm}.X','w').write(','.join(X)); open(f'lp/{nm}.live','w').write(' '.join(lv)); open(f'lp/{nm}.cand','w').write(','.join(w for w in lv if w[-1]=='면'))
print(nm,'산 글자',len(A),'산 단어',len(lv),'지운',len(X),'~면',sum(w[-1]=='면' for w in lv)); print(root,'의 수',[w for w in lv if root in acc[w]][:60])
