import sys,re; sys.path.insert(0,'lp'); from red10 import *
b=red4('면',[],{'둑':'W'}); T={s for s,v in b['why'].items() if '한 번' in str(v) or '두 번' in str(v)}
E=set()
while True: # 값싼 규칙(R1,R2)만으로 같은 판이 되도록, 살아서 T로 들어가는 단어를 막는다
    a=red4('면',B8+sorted(E)+['못둑'],{'둑':'W'},None,()); L=a['words']; n={w for w in L if w[-1] in T and w[0]!=w[-1] and not any(w in out[t] and w[-1]==t for t in T)}
    if n<=E: break
    E|=n
print('막을 단어',len(E),sorted(E)); print('값싼 규칙만으로 산 판',len(a['live']),len(L),'줄인 판과의 차이',sorted(L-b['words'])[:20],sorted(b['words']-L)[:20])
open('lp/e33.txt','w').write(','.join(sorted(E)))
for t in ('락','팡','톤','촉','궤','틀','꽝','못','면'): print(t,a['lab'].get(t,'산' if t in a['live'] else '-'),end=' ')
