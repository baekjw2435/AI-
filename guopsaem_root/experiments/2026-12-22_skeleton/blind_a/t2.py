from base import *
from globred import reduce
# structure after 둑슨,슨몽,꾼둑 used, 몽꾼 -> 꾼둑꾼둑 -> 둑지꽝
def rep(name,U,start):
    S,L,Ws,log=reduce([w for w in W if w not in U],start)
    print(name,'active',len(S),'L*',''.join(sorted(L)),'W*',''.join(sorted(Ws)))
    print('   ',start,'->',[w for w in out(start) if w in S])
B={'둑슨','슨몽','꾼둑'}
rep('V',B,'몽')
B2=B|{'몽꾼','꾼둑꾼둑','둑지꽝'}
rep('at 꽝',B2,'꽝')
rep('꽝쇄',B2|{'꽝쇄'},'쇄')
rep('꽝꽝 꽝쇄',B2|{'꽝쇄','꽝꽝'},'쇄')
rep('fresh',set(),'면')
