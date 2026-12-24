"""mkred.py 이름 : 처음 판에서 이름표로 진다고 정해진 단어(이기는 글자로 가는 단어)를 모두 지운 바탕 파일 lp/이름.txt 를 만든다"""
import sys; sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from clo2 import *
a=[max(0,x) for x in AV]; y=ix['면']; lab,leak,R=closure2(a,y); K=[w for w in open('lp/root17.txt').read().strip()[1:].split(',')[0].split('.') if w]
X=[w for g in range(N) if AV[g]>0 and lab[last[g]] is True and last[g]!=y for w in G[g]]; B9='팡청현 춤가락 멩꽝 푼체꽝 학산꽝 꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝'.split()
X=[w for w in X if w not in B9 and w not in('면'+k for k in ())]; m=[w for w in X if w[0]=='면']; print('지운 단어',len(X),'면 시작',m)
k=[x for x in K if '면'+x not in m]; r=[w for w in X if w[0]!='면']+[w for w in B9 if w!='팡청현']
open(f'lp/{sys.argv[1]}.txt','w').write('%'+'.'.join(k)+','+','.join(r)+'\n'); open(f'lp/{sys.argv[1]}.X','w').write(','.join(X)); live=[z for z in R if lab[z] is None]
print('남은 면 단어',k); W=[w for g in range(N) if AV[g]>0 and (lab[last[g]] is not True) for w in G[g] if any(s in R and (lab[s] is None) for s in src[g])]; print(len(W)); open(f'lp/{sys.argv[1]}.live','w').write(' '.join(W))
import collections; print(collections.Counter(w[-1] for w in W).most_common(40))
