"""꽝꽝·꽝쇄가 다 쓰인 판의 정적 닫힘: 쇄가 바로 이기는 글자인가, 왜 그런가"""
W=[w.strip() for w in open('dict.txt') if w.strip()]
A=dict(zip('랴려료류리례','야여요유이예')); A.update(zip('라래로루르뢰','나내노누느뇌')); A.update(zip('녀뇨뉴니','여요유이'))
def cv(c):
    n=ord(c)-0xAC00; t=n%28; b=chr(ord(c)-t); return chr(ord(A[b])+t) if b in A else c
SY=sorted({w[0] for w in W}|{w[-1] for w in W}); fst={}
for w in W: fst.setdefault(w[0],[]).append(w)
def closure(gone):
    al=set(W)-set(gone); out={s:[w for w in {*fst.get(s,[]),*fst.get(cv(s),[])} if w in al] for s in SY}; S={}; why={}; o=0
    while True:
        ch=False
        for s in SY:
            if s in S: continue
            t=[w for w in out[s] if S.get(w[-1])=='T']
            if t: S[s]='V'; why[s]=(o:=o+1,sorted(t)); ch=True
            elif all(S.get(w[-1])=='V' for w in out[s]): S[s]='T'; why[s]=(o:=o+1,sorted(out[s])); ch=True
        if not ch: return S,why
def show(name,gone):
    S,why=closure(gone); print('==',name,'V',sum(v=='V' for v in S.values()),'T',sum(v=='T' for v in S.values()),'쇄',S.get('쇄'),'꽝',S.get('꽝')); return S,why
bl=[w.strip() for w in open('lp/rh5.txt').read().split() if w.strip()]; K='꿍꽝 꿍꽝꿍꽝 또꼬냥꽝 또꼬망꽝 멩꽝 푼체꽝 학산꽝'.split()
hub=[w for w in bl if w not in K]; print('막은',len(bl),len(hub))
show('진짜 판',[]); S0,_=show('진짜 판, 꽝 비움',['꽝꽝','꽝쇄']); S1,w1=show('거점 막은 판, 꽝 비움',hub+['꽝꽝','꽝쇄'])
def ex(S,why,s,seen,d=0):
    if s in seen or d>9: return
    seen.add(s); print('  '*d,s,S[s],'(%d)'%why[s][0],' '.join(why[s][1][:8]))
    for w in (why[s][1][:1] if S[s]=='V' else why[s][1]): ex(S,why,w[-1],seen,d+1)
for nm,g in (('진짜 판',[]),('거점 막은 판',hub)):
    S,why=closure(g+['꽝꽝','꽝쇄']); print('##',nm)
    if '쇄' in S: ex(S,why,'쇄',set())
    else: print('  쇄에서:',[(w,S.get(w[-1],'?')) for w in fst['쇄']])
    print('  새로 정해진 V',''.join(s for s in SY if S.get(s)=='V')[:150])
