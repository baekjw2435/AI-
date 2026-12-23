"""네 첫 단어(겅 대칭 벚 사포구름)가 부딪치는 이유의 증명서 물음 -> lp/four.cmd, 기대답 lp/four.exp"""
import sys,itertools; sys.path[:0]=['.','lp']; from naive import W as WW,acc; from mkq import *
tr='흉 벨벳 플란넬 후란넬'.split(); C=[x for x in AL if x not in tr]; K='겅 대칭 벚 사포구름'.split(); Q=[]
def rm(S): return ['면'+x for x in AL if x not in tr+S]
def add(n,u,y,x): Q.append((n,','.join(u)+'>'+y,x))
for x in C: add('하나.'+x,rm([x]),'면','L')
for a,b in itertools.combinations(C,2):
    if not(a in K and b in K): add(f'둘.{a}.{b}',rm([a,b]),'면','L')
Fm=['면'+x for x in AL]
for x,fl in [('겅',['겅겅']),('대칭',['칭칭']),('벚',['늠름','욱욱']),('사포구름',['늠름'])]:
    add('되돌림.'+x,Fm,x[-1],'W')
    for w in fl: add(f'뒤집힘.{x}.{w}',Fm+[w],x[-1],'L')
for nm,S,seq in [('벚사포',['사포구름'],'면벚 벚꽃잎 잎덧거름 늠름'),('겅대칭',['겅'],'면대칭 칭칭 칭겅 겅겅'),('겅벚',['벚'],'면겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름'),('겅사포',['사포구름'],'면겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름'),('대칭벚',['벚'],'면대칭 칭칭 칭겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름'),('대칭사포',['사포구름'],'면대칭 칭칭 칭겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름')]:
    seq=seq.split(); base=[w for w in rm(S) if w not in seq]
    # 받는 쪽(B)의 차례마다 다른 답은 모두 상대 승
    for i in range(1,len(seq),2):
        y=seq[i-1][-1]
        for w in WW:
            if y in acc[w] and w!=seq[i] and w not in seq[:i]: add(f'외길.{nm}.{i}.{w}',base+seq[:i]+[w],w[-1],'W')
L=[]
for i in range(0,len(Q),40): L.append('s 3 '+' '.join(f'{n}={q}' for n,q,_ in Q[i:i+40]))
open('lp/four.cmd','w').write('\n'.join(L)+'\nsave four\nquit\n'); open('lp/four.exp','w').write('\n'.join(n+' '+x for n,_,x in Q)); print(len(Q),'물음')
import collections; print(collections.Counter(n.split('.')[0] for n,_,_ in Q))
