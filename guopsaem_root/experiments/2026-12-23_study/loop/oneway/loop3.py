"""loop3.py : 이름표 퍼뜨리기(한 번 문 규칙 포함)를 일반 유향 다중그래프(단어 = (낼 수 있는 글자들, 끝 글자))에 대해 짠 것. 어떤 사전에도 쓴다.
규칙(산 판 = 뿌리에서 닿고, 받는 쪽이 이기는 글자로 가는 단어를 뺀 판):
 R1 이름표 L로 가는 단어가 있으면 W   R2 겹말 말고 산 나감이 없으면 겹말 수의 홀짝   R3 산 들어옴(겹말 말고)이 한 단어뿐이고, 남은 겹말이 모두 s에서만 낼 수 있고 홀수면 W
 R4 산 들어옴이 한 단어뿐이고 겹말이 모두 s에서만 낼 수 있고 짝수면 겹말을 모두 지운다
 R2에서 겹말은 s에서만 낼 수 있어야 한다. R1의 단어 w는 다른 글자 s'에서도 낼 수 있으면 s'도 같은 규칙으로 W라 그 순간 판이 끝나므로 언제나 남아 있다."""
import collections
def closure(root,W,src,end,U=(),lab=None,HOLE=None,use=('R3','R4')):
    U=set(U); lab=dict(lab or {}); why={}; dele=set(); order=[]
    out=collections.defaultdict(list)
    for w in W:
        if w in U: continue
        for s in src[w]: out[s].append(w)
    while True:
        def al(s): return [w for w in out[s] if w not in dele and lab.get(end[w])!='W']
        live={root}; st=[root]
        while st:
            for w in al(st.pop()):
                t=end[w]
                if t not in live and t not in lab and t!=HOLE: live.add(t); st.append(t)
        inn=collections.defaultdict(set)
        for s in live:
            for w in al(s): inn[end[w]].add((s,w))
        ch=False
        for s in live:
            if s==HOLE: continue
            o=al(s); lo=[w for w in o if end[w]==s]; ex=[w for w in o if end[w]!=s]; own=all(set(src[w])&live=={s} for w in lo)
            wl=[w for w in ex if lab.get(end[w])=='L']; ent={w for (x,w) in inn[s] if x!=s}; r=None
            if s==root: ent=ent|{'<뿌리>'}
            if wl: r=('W',f'{wl[0]}→L')
            elif not ex and own: r=('LW'[len(lo)%2],f'겹말 {len(lo)}개뿐')
            elif own and lo and len(ent)==1 and len(lo)%2 and 'R3' in use: r=('W',f'한 번 문 {ent} 겹말 {lo}')
            elif own and lo and len(ent)==1 and 'R4' in use: dele|=set(lo); why['지움 '+','.join(map(str,lo))]=f'한 번 문 {ent}'; ch=True; break
            if r and s!=root: lab[s]=r[0]; why[s]=r[1]; order.append(s); ch=True; break
            if r and s==root: return dict(ans=r[0],why=why,lab=lab,live=live,words=set(),order=order,inn=inn,dele=dele)
        if not ch: break
    L={w for s in live for w in al(s)}
    return dict(ans=None,why=why,lab=lab,live=live,words=L,order=order,inn=inn,dele=dele)
