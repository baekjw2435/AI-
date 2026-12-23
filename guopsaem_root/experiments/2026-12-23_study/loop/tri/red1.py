import sys; sys.path[:0]=['cross','.']; from rf import *
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; K={w for w in W if w[-1]=='꾼'}
def show(n,A,S):
    g=collections.Counter((S[w],w[-1]) for w in A); R={s for w in A for s in S[w]}; print(n,'단어',len(A),'글자',len(R),'묶음',len(g)); return R
st0=[w for w in W if w not in M]; A0,v,S0=reduce(st0,'면'); R0=show('0단계(문 앞, 꾼 패·둑 승)',A0,S0)
st1=[w for w in W if w not in M|K|{'둑슨','둑지꽝'}]; A1,v,S1=reduce(st1,'면'); R1=show('1단계(꾼 승·둑 패)',A1,S1)
st2=[w for w in W if w not in M|{'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','꽝꽝','꽝쇄'}]; A2,v,S2=reduce(st2,'면'); R2=show('2단계 ㄱ(꾼 패·둑 패·꽝 패)',A2,S2)
st3=[w for w in W if w not in M|{'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','꽝쇄'}]; A3,v,S3=reduce(st3,'면'); R3=show('2단계 ㄴ(꾼 패·둑 패·꽝 승)',A3,S3)
print('1단계 글자',''.join(sorted(R1))); print('1단계에서 사라진 글자(0단계 대비)',''.join(sorted(R0-R1))); print('2단계 ㄱ에서 사라진',''.join(sorted(R0-R2)))
fw=lambda A:[w for w in A if w[0]=='면']; print('남은 첫 단어: 0단계',len(fw(A0)),fw(A0),'\n1단계',len(fw(A1)),fw(A1),'\n2단계ㄱ',len(fw(A2)),fw(A2),'\n2단계ㄴ',len(fw(A3)),fw(A3))
inn=collections.Counter(w[-1] for w in A1); ou=collections.Counter(s for w in A1 for s in S1[w]); print('1단계 큰 글자(들어옴,나감)',[(s,inn[s],ou[s]) for s in sorted(R1,key=lambda s:-min(inn[s],ou[s]))[:25]])
