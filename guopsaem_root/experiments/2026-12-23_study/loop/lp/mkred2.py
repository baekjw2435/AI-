"""mkred2.py 이름 : mkred.py와 같지만 고리 규칙으로 붙인 이름표는 쓰지 않는다(씨앗 둑=W와 짧은 수순, 고리만 남은 글자만)"""
import sys; sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from clo2 import *; from stat3 import static
nm=sys.argv[1]; a=[max(0,x) for x in AV]; y=ix['면']; lab,R,why=static(a,y); B7='멩꽝 푼체꽝 학산꽝 꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝'.split()
X=[w for g in range(N) if a[g]>0 and lab[last[g]] is True and last[g]!=y for w in G[g] if w!='팡청현']; K=[w for w in open('lp/root17.txt').read().strip()[1:].split(',')[0].split('.') if w]; k=[x for x in K if '면'+x not in X]
open(f'lp/{nm}.txt','w').write('%'+'.'.join(k)+','+','.join([w for w in X if w[0]!='면']+['춤가락']+B7)+'\n'); open(f'lp/{nm}.X','w').write(','.join(X))
W=[w for g in range(N) if a[g]>0 and lab[last[g]] is not True for w in G[g] if any(s in R and lab[s] is None for s in src[g])]; open(f'lp/{nm}.live','w').write(' '.join(W)); open(f'lp/{nm}.cand','w').write('팡청현'); print('지운',len(X),'산 단어',len(W),'면-',k)
