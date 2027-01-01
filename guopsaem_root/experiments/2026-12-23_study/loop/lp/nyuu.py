"""nyu.py 이름 바탕 : 풀린 '우리 뉘' 자리와 안 풀린 '우리 뉘' 길목의 쓴 말 견주기. 뉘우춤 춤가락 뒤에 낼 수 있는 말(락·낙)과 상대가 낼 수 있는 춤 말의 남은 것"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; N=len(e.g); nm=lambda t:e.g[t][0]; cap=[len(g) for g in e.g]; ny=e.ix['뉘']
fr=lambda y:[g for g in range(N) if e.g[g][0][0] in (S[y],) ]
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; U=[x for x in C if Y[x]==ny and R[x]]; J=[int(x) for x in np.nonzero((Y==ny)&(R==1)&(V==1))[0]]
w=lambda c:[g for g in range(N) if nm(g)[0]==c]
def left(x,c):
    u=collections.Counter(int(t) for t in path(x)); return ' '.join(nm(g)+(f'x{cap[g]-u[g]}' if cap[g]-u[g]>1 else '') for g in w(c) if cap[g]-u[g]>0)
print('풀린 뉘',len(J),'안 풀린 길목',len(U)); print('뉘 말',[(nm(g),cap[g]) for g in w('뉘')],'춤 말',[(nm(g),cap[g]) for g in w('춤')])
for t,X in (('풀린',J),('안 풀린',U)):
    print(t,'깊이',sorted(collections.Counter(len(path(x)) for x in X).items()))
    for c in '춤락낙':
        k=collections.Counter(g for x in X for g in left(x,c).split()); print('  남은',c,[(g,round(v/len(X),2)) for g,v in k.most_common(30)])
# 안 풀린 길목 모두가 쓴 말 / 아무도 안 쓴 말 수
M=np.array([[collections.Counter(int(t) for t in path(x))[g] for g in range(N)] for x in U]); a=M.min(0); b=M.max(0); print('모두 쓴 말',[nm(g) for g in range(N) if a[g]>0]); print('하나라도 쓴 말',int((b>0).sum())); print('쓴 자리의 비율',[(nm(g),round(float((M[:,g]>0).mean()),2)) for g in np.argsort(-(M>0).mean(0))[:60]])
