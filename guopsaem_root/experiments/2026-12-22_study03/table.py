import sys; sys.argv=['x']
from c2 import plan, replay; from subs import sub; from facts2 import play, into, conv, F
print('전체 사전에서 A가 받는 음절의 단어:'); 
for s in '면휼즙꾼슨셸': print(' ',s,play(s))
R=dict(x.split(':') for x in '긍:긍휼 혜:혜휼 쟁:쟁기질꾼 억:억지꾼 험:험담꾼 객:객꾼 착:착즙 청:청소꾼 넬:넬슨 둑:둑슨 몽:몽생미셸 벳:벳짚'.split()); 
g=[]; 
def walk(s,h):
    for w in play(s,h):
        y=w[-1]; r=R.get(y)
        if r is None or r in h: g.append(h+(w,)); continue
        walk(r[-1],h+(w,r))
walk('면',()); tw={'꾼둑꾼둑':'꾼둑','면절정쟁':'면쟁','면후란넬':'면플란넬'}
from collections import defaultdict; G=defaultdict(set)
for h in g: G[h[-1][-1]].add(tuple(tw.get(w,w) for w in h))
for y,L in G.items(): print(y,len(L),[' '.join(h) for h in sorted(L)][:9])
from dead2 import reduce
for k in (39,42):
    L=sub(k); v,W,st=reduce(L,'면'); p=plan(W,'면',0,20,2); g2,n=replay(W,'면',p[0],p[1]); P=['면']+sorted({w[-1] for w,_ in p[0]}-{'면'})
    print(k,len(L),'->',len(W),'지운 단어',[sorted(d) for d in st],'예약',sorted((y,w) for w,y in p[0]),p[1],'빈 자리',len(g2),'본 자리',n)
    for s in P: print('   ',s,'줄인 목록',[w for w in W if w[0] in (s,conv(s))],'원래 목록',[w for w in L if w[0] in (s,conv(s)) and w not in W])
