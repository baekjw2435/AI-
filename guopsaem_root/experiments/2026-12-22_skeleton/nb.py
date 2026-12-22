from rep import *
from collections import defaultdict
v,c=pos('면',[]); b,st=close(m,v,c); alive=[w for g in range(len(b)) if b[g] for w in wg[g][:b[g]]]
from verify_v3 import conv
out=defaultdict(list); inn=defaultdict(list)
recv={w[-1] for w in F}|{'면'}
for w in alive:
    inn[w[-1]].append(w)
for s in recv:
    out[s]=[w for w in alive if w[0] in (s,conv(s))]
def show(s): return f"{s}: 나감 {len(out[s])} {out[s] if len(out[s])<=9 else ''} | 들어옴 {len([w for w in inn[s] if w[0]!=s])} {[w for w in inn[s] if w[0]!=s] if len(inn[s])<=9 else ''} | 고리 {[w for w in inn[s] if w[0] in (s,conv(s))]}"
if __name__=='__main__':
    print('두 문 + 고리:'); 
    for s in sorted(recv):
        L=[w for w in inn[s] if w[0] in(s,conv(s))]; D=[w for w in inn[s] if w not in L]
        if len(L)%2 and len(D)==2: print('  ',s,D,'고리',L,'나감',len(out[s]))
    for s in '혜잎벚휼늬척학견윤현삭혀욱겅궤뚱짐긍낙늠쩍균급칭첩꽂섭운웅': print(show(s))
