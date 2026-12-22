from cl2 import *
def rep(name,used,start,bl=(),bw=(),show=False,ban=()):
    st,why,rank,mv=closure2(used,bl,bw)
    print(name,'|',start,st.get(start),why.get(start),dict(collections.Counter(st.values())),end=' ')
    if start not in st:
        g=residual(st,mv,start); print('residual',len(g),sum(map(len,g.values())),end='')
    print(); return st,why,rank,mv
rep('half-spent, 둑슨 슨몽 used',{'꾼둑','둑지꽝','둑슨','슨몽'},'몽')
rep('half-spent, +꽝쇄',{'꾼둑','둑지꽝','꽝쇄','둑슨','슨몽'},'몽')
rep('half-spent, +꽝쇄 꽝꽝',{'꾼둑','둑지꽝','꽝쇄','꽝꽝','둑슨','슨몽'},'몽')
rep('both 꾼 used,둑슨 슨몽',{'꾼둑','꾼둑꾼둑','둑슨','슨몽','몽꾼'},'몽')
rep('initial: 둑슨 슨몽',{'둑슨','슨몽'},'몽')
rep('initial: 꾼둑 둑슨 슨몽',{'꾼둑','둑슨','슨몽'},'몽')
