"""따름: B follows the return table.  As long as A never plays one of HARD at 면 and enters 꾼 at most once, B always has a reply and hands 면 back. Raw rules, full 2,276 list."""
from facts2 import play
R=dict(x.split(':') for x in '긍:긍휼 혜:혜휼 쟁:쟁기꾼 억:억지꾼 험:험담꾼 객:객꾼 착:착즙 청:청기면 둑:둑슨 몽:몽탄면 형:형성면'.split())
HARD={'면겅','면대칭','면벚','면사포구름','면역첩'}; KNOWN={'면흉','면벨벳','면플란넬','면후란넬'}
n=[0,0]; seen=set(); second={}; ends=set()
def A(s,U,k):
    key=(s,U)
    if key in seen: return
    seen.add(key); n[0]+=1; L=play(s,U); any_=False
    for w in L:
        if w in HARD or w in KNOWN: continue
        y=w[-1]; r=R[y]
        if r[-1]=='꾼' and k==1: second.setdefault(w,0); second[w]+=1; continue
        assert r in play(y,U|{w}),(w,r); any_=True; A(r[-1],U|{w,r},k+(r[-1]=='꾼'))
    if not any_: ends.add((s,tuple(w for w in L)))
A('면',frozenset(),0)
print('A 자리',n[0],'두 번째 꾼 진입으로 멈춘 첫 단어',sorted(second)); 
print('더 갈 곳이 없는 자리에서 남은 A의 단어',sorted(ends,key=lambda t:(t[0],len(t[1])))[:12])
E=['면억','면쟁','면절정쟁','면접시험','면회객','휼방지쟁']; print('꾼 입구',E)
