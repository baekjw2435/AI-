"""막힌 자리(모든 몽 답이 지는 자리)를 문이 쓰인 뒤의 이른~중간 자리에서 찾는다. B는 '몽으로 안 간다'와 '얕은 읽기로 진 것이 보이면 피한다'만 지키고, A는 막힌 자리로 몰려고 한다.
묻는 값: D+에서 몽(고리·셸 짝 제외)을 받은 쪽. L이면 막힌 자리."""
import sys,random,collections; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); C=Climb('./core','LIVE 300000',tt=6); C.vb=0; W=open('dict.txt').read().split(); F=collections.defaultdict(list)
for w in W: F[w[0]].append(w)
out=lambda s,u:[w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in u]
E=[w for w in W if w[-1]=='몽']; Es=set(E); end=time.time()+T; st=collections.Counter(); ex=[]
while time.time()<end:
    F0=random.choice(['면쟁 쟁기꾼','면억 억지꾼','면접시험 험담꾼','면회객 객꾼']).split(); u=F0+['꾼둑','둑슨','슨몽','몽생미셸','셸락']; us=set(u); y='락'; side=1  # 셸 짝을 쓴 뒤 B가 락을 받은 상황에서 시작
    dead=False
    while len(u)<260 and not dead:
        o=out(y,us); en=[w for w in o if w in Es]; o=[w for w in o if w not in Es]
        if side==0 and en and len(u)>12:
            v=us|{en[0],'몽중설몽'}|Es; r=C.ask(list(v),'몽',0.35); d=min(len(u)//25,8); st[d,r]+=1
            if r=='L': ex.append((len(u),y,' '.join(u)))
        if not o: break
        # 이 차례가 D+에서 이기는 수를 빠르게 찾는다(0.08초씩, 최대 6개). 없으면 무작위.
        random.shuffle(o); pick=None
        for w in o[:6]:
            if C.ask(list(us|Es|{w}),w[-1],0.06)=='L': pick=w; break
        if pick is None:
            c=[w for w in o if len(out(w[-1],us|{w}))>1 and not any(z[-1] in '꾼둑' for z in out(w[-1],us))] or o; pick=random.choice(c)
        u.append(pick); us.add(pick); y=pick[-1]; side^=1
print('깊이칸(25단어씩)별',dict(sorted(st.items()))); print('막힌 자리',len(ex))
for e in sorted(ex)[:3]: print(e)
