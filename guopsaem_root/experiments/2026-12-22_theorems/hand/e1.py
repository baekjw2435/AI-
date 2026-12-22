from sv import *
G={'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄'}
for k in (20,24,28):
    W=load(k); P2=[w for w in W if w[-1]!='꾼' and w not in G]
    S=sorted({w[0] for w in P2}|{w[-1] for w in P2})
    print(k,len(P2),'phase2:',{s:val(P2,s) for s in S},flush=True)
