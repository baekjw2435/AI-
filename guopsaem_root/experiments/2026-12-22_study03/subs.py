"""missing replies at the root for the sub-lists that keep all 17 first words (rule of sub17.py, on the current 2,276 list)"""
import sys; from slack import *; from dead2 import reduce
D=open('dict.txt').read().split(); acc=lambda w,s:w[0] in (s,conv(s))
REP=[*'잎름락욱늬럼푼삭틀톱밑짚뽈홰혀눙섶휼형슨몽꾼둑']; first=[w[-1] for w in D if w[0]=='면']; order=['면']
for x in first+REP:
    if x not in order: order.append(x)
from collections import Counter
C=Counter(w[-1] for w in D); order+=[s for s,_ in sorted(C.items(),key=lambda t:(-t[1],t[0])) if s not in order]
def sub(k): K=set(order[:k]); return [w for w in D if w[-1] in K and any(acc(w,s) for s in K)]
if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        W=sub(k); v,W2,_=reduce(W,'면'); 
        if v!='?': print(k,len(W),v); continue
        nm,R,f,U,bd=slack(W2,'면',8,1); print(k,len(W),'->',len(W2),nm,'모자람',sum(U.values()),U,'하한 %.1f'%(bd/1000),'예약',len(R),'뒤집기',''.join(f),flush=True)
