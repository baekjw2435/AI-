"""되돌리기 길을 통째로 빼 두면(예약하면) 나머지 두 단어 판이 그대로 A 패배인가?"""
from stair import *
P={'객':'객꾼 꾼둑 둑슨 슨몽 몽탄면'.split(),'첩':None}
L=start(1.5,'1 5 1 1'); A=[nm(c) for c in '긍억쟁험착혜']
for k in (1,2):
    for X in itertools.combinations(A,k):
        r=[L.ask2([w for w in FW if w not in X]+e,'면') for e in ([],['둑슨'],['꾼둑','둑슨'],'꾼둑 둑슨 슨몽 몽탄면'.split(),P['객'])]; print(','.join(map(sh,X)),''.join(r),flush=True)
