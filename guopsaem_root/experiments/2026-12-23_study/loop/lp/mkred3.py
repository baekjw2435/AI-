"""mkred3.py 이름 뿌리 쓴단어,.. [씨앗 글자=W,..] : 단어들을 쓴 뒤의 판에서 이름표로 진다고 정해진 단어(이기는 글자로 가는 단어)를 모두 지운 바탕 lp/이름.txt. 씨앗이 있으면 그 이름표를 가정한 바탕이다"""
import sys; sys.path[:0]=['.','lp','cross']
from minb import *
nm,root,U=sys.argv[1],sys.argv[2],sys.argv[3].split(','); seed=dict(x.split('=') for x in (sys.argv[4] if len(sys.argv)>4 else '').split(',') if x)
A,lam,why,lv=minboard(root,set(U),seed); L=set(lv); us=set(U)
X=[w for w in WW if w not in us and w not in L and any(s in A for s in acc[w])]; K=[w for w in open('lp/root17.txt').read().strip()[1:].split(',')[0].split('.') if w]; M=[w[1:] for w in WW if w[0]=='면' and w not in us and w not in set(X)]
open(f'lp/{nm}.txt','w').write('%'+'.'.join(M)+','+','.join([w for w in X+U if w[0]!='면'])+'\n'); open(f'lp/{nm}.live','w').write(' '.join(lv)); open(f'lp/{nm}.cand','w').write('팡청현'); print('지운',len(X),'산 글자',len(A),'산 단어',len(lv),'면-',M,'W',''.join(s for s in lam if lam[s]=='W'),'L',''.join(s for s in lam if lam[s]=='L'))
