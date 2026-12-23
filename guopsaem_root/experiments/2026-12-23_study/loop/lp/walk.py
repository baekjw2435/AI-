"""외길의 모양: 고리 글자들만 남긴 그래프(선택권 상수판)와, 고리 글자 사이의 이어짐"""
import sys,collections; sys.path[:0]=['lp','cross']; from exp import *
Sy,ix,g,A=board(); lp=[s for s in Sy if any(w[-1]==s and (w[0]==s or du(s)==w[0]) for w in A)]; print('고리 글자',len(lp),''.join(lp)); print('고리 없는 글자',len(Sy)-len(lp),''.join(s for s in Sy if s not in lp))
ex=collections.defaultdict(lambda:collections.Counter())
for k,L in g:
    for i in k[0]: ex[Sy[i]][Sy[k[1]]]+=len(L)
for s in lp: print(s,'→','고리:',''.join(t for t in ex[s] if t in lp and t!=s),'| 고리 없음:',''.join(t+(str(n) if n>1 else '') for t,n in ex[s].items() if t not in lp))
print('---'); 
for s in Sy:
    if s not in lp: print(s,'→','고리:',''.join(t+(str(n) if n>1 else '') for t,n in ex[s].items() if t in lp),'| 고리 없음:',''.join(t+(str(n) if n>1 else '') for t,n in ex[s].items() if t not in lp))
