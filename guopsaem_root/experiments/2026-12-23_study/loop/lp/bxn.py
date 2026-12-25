import sys; sys.path[:0]=['.','lp','cross']; from bxs import *
f,y,r,k=sys.argv[1:5]
def cn(c):
    c&=0xffffffff; g=c&0xffff; lb=c>>16&255; ub=c>>24&255; return g,lb,ub
L=sorted(((len(c),c,K) for x,_,_,c,K in boxes(f'lp/{f}.ck',e.ix[y],int(r))),key=lambda t:t[0])
for n,c,K in L[:int(k)]:
    al=[G[g][0] for g,lb,ub in map(cn,c) if lb>=1]; de=[G[g][0] for g,lb,ub in map(cn,c) if ub==0]; ot=[(G[g][0],lb,ub) for g,lb,ub in map(cn,c) if lb<1 and ub not in (0,255)]
    print(n,'| 살아 있어야',' '.join(al)[:300],'| 죽어 있어야',' '.join(de)[:400],'| 그 밖',ot[:6],'| 수',[G[g][0] for g in K[::2] if g>=0][:3])
