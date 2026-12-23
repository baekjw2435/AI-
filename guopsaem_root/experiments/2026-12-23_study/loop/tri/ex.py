import sys; sys.path[:0]=['cross','.']; from rf import *
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; K={w for w in W if w[-1]=='꾼'}
for name,rm in (('0단계',M),('1단계',M|K|{'둑슨','둑지꽝'}),('2단계ㄱ',M|{'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','꽝꽝','꽝쇄'})):
    A,v,S=reduce([w for w in W if w not in rm],'면'); R={s for w in A for s in S[w]}
    print('==',name)
    for z in '름형괘짐락척깃맛춤딱똑뚝셸운행윤창탁면톡틀폐학혜':
        raw=[w for w in W if w not in rm and (w[0]==z or w[0]==du(z))]
        AA,vv,SS=reduce([w for w in W if w not in rm],z)
        o=[w for w in AA if z in SS[w]]
        print(z,'상수 '+vv if vv else '','남는 답',len(o),o[:9],'원래',len(raw), '바깥에서 옴',sum(w[-1]==z for w in A))
