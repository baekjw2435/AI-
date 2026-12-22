from e3 import *; from core import core
def st(W,s): 
    o=run([inp(W,s)],3,10**6,9)[0]; return o
for k in (24,28):
    W=load(k); base=[w for w in W if w not in('객몽','현몽')]
    print(k,'without 객몽,현몽: 면',st(base,'면'),'꾼',st(base,'꾼'))
    for w in ('객몽','현몽'): print('   only',w,'back: 면',st(base+[w],'면'),'꾼',st(base+[w],'꾼'))
# all starts static when 객몽 현몽 removed?
for k in (20,24,28):
    W=[w for w in load(k) if w not in('객몽','현몽')]; S=sorted({w[0] for w in W}); o=run([inp(W,s) for s in S],3,10**6,9); print(k,'static',[s for s,x in zip(S,o) if 'static=-1' not in x],'not static',[s+x.split(' static')[0] for s,x in zip(S,o) if 'static=-1' in x])
# T2 on real lists
GW=['꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄']
for k in (16,20,24,28):
    W=load(k); R=[w for w in W if w not in GW[:5] and w[-1]!='꾼']; print(k,'꾼',st(W,'꾼').split(' st')[0],'몽 in R',st(R,'몽').split(' st')[0])
