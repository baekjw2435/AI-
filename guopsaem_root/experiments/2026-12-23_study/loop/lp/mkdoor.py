"""mkdoor.py 이름 글자 쓴단어,.. : 둑슨 문을 지난 자리의 판에서, 이름표로 진다고 정해진 단어를 지운 바탕 lp/이름.txt (춤가락·팡청현은 살아 있음)"""
import sys; sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from door import av0; from clo2 import *
nm,cur,u=sys.argv[1:4]; u=u.split(','); a=av0(u,('팡청현','춤가락')); y=ix[cur]; lab,leak,R=closure2(a,y,known=False); assert lab[y] is None,lab[y]
B7='멩꽝 푼체꽝 학산꽝 꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝'.split()
X=[w for g in range(N) if a[g]>0 and lab[last[g]] is True and last[g]!=y for w in G[g] if w not in u]
K=[w for w in open('lp/root17.txt').read().strip()[1:].split(',')[0].split('.') if w]; k=[x for x in K if '면'+x not in X and '면'+x not in u]
r=[w for w in u if w[0]!='면']+[w for w in X if w[0]!='면']+B7; r=list(dict.fromkeys(r)); open(f'lp/{nm}.txt','w').write('%'+'.'.join(k)+','+','.join(r)+'\n'); open(f'lp/{nm}.X','w').write(','.join(X))
live=[w for g in range(N) if a[g]>0 and lab[last[g]] is not True for w in G[g] if w not in u and any(s in R and (lab[s] is None or s==y) for s in src[g])]; open(f'lp/{nm}.live','w').write(' '.join(live))
print('지운',len(X),'산 단어',len(live),'~면',sum(w[-1]=='면' for w in live),'~현',sum(w[-1]=='현' for w in live),'면-',[w for w in live if w[0]=='면'])
open(f'lp/{nm}.cand','w').write(','.join(w for w in live if w[-1]=='면'))
