import sys; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
W=open('dict.txt').read().split(); l=[x for f in ('cross/mong4_7.log','cross/mong4_8.log') for x in open(f) if x.startswith('  패')][0].split(); u=l[3:]; ds=set(W)
assert all(w in ds for w in u) and len(set(u))==len(u); y='면'
for w in u: assert w[0] in (y,du(y)); y=w[-1]
E=[w for w in W if w[-1]=='몽']; C=Climb('./core','LIVE 900000',tt=7); C.vb=0
print('수순',len(u),'끝 글자',y,'몽 진입',[w for w in u if w[-1]=='몽'],'남은 몽 단어',[w for w in W if w[0]=='몽' and w not in u])
print('진짜 판',C.ask(u,'몽',8),'| D판',C.ask(list(set(u)|set(E)),'몽',8))
print('받는 쪽은','A' if len(u)%2==0 else 'B')
for i in range(0,len(u)):   # B가 D판에서 이기던 자리를 처음 놓친 곳(A 차례 = 짝수 번 쓴 뒤)
    pass
print(' '.join(u))
