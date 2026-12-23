"""허용 수로 막은 판에서 정해진 자리의 '바로 닫힘'을 차례를 나눠 계산해, A가 바로 이기는 까닭을 말로 적는다. why.py 수파일 덧붙임 더쓴단어 쓴단어>글자:차례"""
import sys,json; sys.path[:0]=['.','lp']; from role import *
mf,ad,F,q=sys.argv[1],set(sys.argv[2].split(',')),[w for w in sys.argv[3].split(',') if w not in ('','-')],sys.argv[4]
a,y=q.split('>'); y,b=y.split(':'); us=set(NM+G+F)|{w for w in a.split(',') if w}; key=lambda w:(tuple(acc[w]),w[-1]); d=json.load(open(mf)); M={key(w) for c in (d.values() if isinstance(d,dict) else [d]) for w in c}
al=[w for w in WW if w not in us]; ex=collections.defaultdict(list); [ex[x].append(w) for w in al for x in acc[w]]; S=set(ex)|{w[-1] for w in al}
v0={}; ch=True
while ch:
    ch=False
    for s in S:
        if s in v0: continue
        if any(v0.get(w[-1])=='L' for w in ex[s]): v0[s]='W'; ch=True
        elif all(v0.get(w[-1])=='W' for w in ex[s]): v0[s]='L'; ch=True
okB=lambda w: key(w) in M or w in ad or v0.get(w[-1])=='L'
V={}; why={}; order=[]; ch=True   # V[(s,side)]: 이기는 쪽
while ch:
    ch=False
    for s in S:
        for side in 'AB':
            if (s,side) in V: continue
            o='B' if side=='A' else 'A'; mv=[w for w in ex[s] if side=='A' or okB(w)]; g=[w for w in mv if V.get((w[-1],o))==side]
            if g: V[s,side]=side; why[s,side]=g[0]; ch=True; order.append((s,side))
            elif all(V.get((w[-1],o))==o for w in mv): V[s,side]=o; why[s,side]='둘 수 있는 것 '+(','.join(w for w in mv) or '없음')+' | 원래 '+','.join(w for w in ex[s] if w not in mv)[:80]; ch=True; order.append((s,side))
print(q,'→',V.get((y,b),'안 정해짐')); seen=set()
def show(s,side,dep):
    if (s,side) in seen or dep>14: return
    seen.add((s,side)); print('  '*dep+f'{side} 차례 {s}: {V[s,side]} 승 —',why[s,side]); o='B' if side=='A' else 'A'
    if V[s,side]==side: show(why[s,side][-1],o,dep+1)
    else:
        for w in [w for w in ex[s] if side=='A' or okB(w)]: show(w[-1],o,dep+1)
if (y,b) in V: show(y,b,0)
T=json.load(open('lp/ca_4.json')); bad=[s for (s,side) in order if side=='B' and V[s,side]=='A' and T.get('>'+s)=='W']; print('단어 4개 뺀 판에서는 승인데 B가 바로 지는 글자:',bad)
for s in bad[:12]: print('  ',s,why[s,'B'])
bad=[s for (s,side) in order if side=='A' and V[s,side]=='A' and T.get('>'+s)=='L']; print('4개 뺀 판에서는 패인데 A가 바로 이기는 글자:',bad)
for s in bad[:12]: print('  ',s,why[s,'A'])
