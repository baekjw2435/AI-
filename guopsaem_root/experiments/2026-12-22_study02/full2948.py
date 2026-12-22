import os; from facts2 import conv; from dead2 import reduce
D=open('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_dict_465170/words_2948.txt').read().split(); U=open('dict.txt').read().split()
left='낙하립 립낙 덕윤 윤리덕 령윤 윤벌령 뽕잎 잎뽕 윤제홍 홍윤 윤창 창윤 윤현 현상윤'.split(); B=sorted(set(U)|set(left)); assert set(B)<=set(D); print('2,276+14 =',len(B))
v,W,st=reduce(B,'면'); print(v,'->',len(W),'직접',sum(map(len,st))); print([w for w in B if w[0]=='면'])
W2=set(reduce(U,'면')[1]); print('2,276을 줄인 것과의 차이',sorted(set(W)^W2)); print('지운 것 차이',sorted({w for k in st for w in k}^{w for k in reduce(U,'면')[2] for w in k}))
