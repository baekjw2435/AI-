"""asm.py "쓴단어" "W로 놓을 글자" "L로 놓을 글자" [보일글자..] : 몇 글자의 값을 놓았을 때 규칙만으로 정해지는 글자들과, 놓은 글자를 떠받치는 수"""
import sys; sys.path[:0]=['.','lp','cross']
from naive import W as WW,acc
U=set(sys.argv[1].split(',')); aw,al=set(sys.argv[2]),set(sys.argv[3]); D=[w for w in WW if w not in U]
out={}
for w in D:
    for c in acc[w]: out.setdefault(c,[]).append(w)
S=set(out)|{w[-1] for w in D}; v={c:'W' for c in aw}; v.update({c:'L' for c in al}); why={}
ch=True; rd=0
while ch:
    ch=False; rd+=1; nv={}
    for c in S:
        if c in v: continue
        o=out.get(c,[])
        k=[w for w in o if v.get(w[-1])=='L']
        if k: nv[c]='W'; why[c]=k; continue
        # 겹말만 남고 나머지 모두 W 이면: 한 글자로 되돌아오는 겹말 수의 홀짝은 무시하고 '겹말이 있으면 W'
        r=[w for w in o if v.get(w[-1])!='W']
        lp=[w for w in r if w[-1]==c]
        if not r: nv[c]='L'
        elif len(lp)==len(r) : nv[c]='W?'; why[c]=lp
    for c,x in nv.items(): v[c]='W' if x=='W?' else x; ch=True
W=[c for c in S if v.get(c)=='W']; L=[c for c in S if v.get(c)=='L']; U_=[c for c in S if c not in v]
print('정해짐 W',len(W),'L',len(L),'모름',len(U_)); print('L:',' '.join(sorted(L))); print('모름:',' '.join(sorted(U_)))
for c in list(aw)+list(sys.argv[4:]):
    print(c,v.get(c),'| L로 가는 수',[w for w in out.get(c,[]) if v.get(w[-1])=='L'],'| 모르는 곳으로',[w for w in out.get(c,[]) if w[-1] not in v][:40])
