"""벳·흉을 받은 쪽: 판에서 실제로 생길 수 있는 조건(제자리 단어가 쓰였으면 들어오는 단어도 쓰였다)만 지킨 무작위 국면에서 늘 이기는가"""
import sys,random; from hub6 import *
W=open('dict.txt').read().split(); rng=random.Random(5); C=Climb('./core','LIVE 60000',tt=6); C.vb=0; g=C.L.b.gi; ys=[w for w in W if w in g]
c=collections.Counter(); T=time.time()
for z in '벳뽈홰흉짚': print(z,'들어옴',[w for w in W if w[-1]==z],'첫 글자',len([w for w in W if w[0]==z]))
while time.time()-T<30:
    p=rng.choice([0,.05,.1,.2,.3,.5,.7,.9]); u={w for w in ys if rng.random()<p}; z=rng.choice('벳흉')
    if z=='벳': u|={'면벨벳'}; u-={'벳짚'}
    else: u|={'면흉'}; u-={'흉흉'}
    for a,b in (('짚뽈','뽈뽈'),('짚홰','홰홰')):
        if b in u: u.add(a)
    c[z,C.ask([w for w in u if w in g],z,.6)]+=1
print(dict(c))
