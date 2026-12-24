"""loop5.py : loop4와 같은 규칙을 빠르게 짠 것. 값싼 규칙을 먼저 끝까지 퍼뜨리고, 더 없을 때만 '두 번 받을 수 없다'(R5)를 본다.
R5: s의 겹말이 모두 s에서만 낼 수 있고, s를 두 번 받을 수 없으면(나간 뒤 돌아오는 길이 없거나, 어떤 단어 c를 지우면 뿌리에서도 s의 나감에서도 s에 닿지 못하면) 겹말 홀수면 W, 짝수면 겹말을 지운다"""
import collections
def closure(root,W,src,end,U=(),lab=None,HOLE=None,use=('R3','R4','R5')):
    U=set(U); lab=dict(lab or {}); why={}; dele=set()
    out=collections.defaultdict(list)
    for w in W:
        if w in U: continue
        for s in src[w]: out[s].append(w)
    while True:
        A={}; live={root}; st=[root]
        while st:
            s=st.pop(); A[s]=a=[w for w in out[s] if w not in dele and lab.get(end[w])!='W']
            for w in a:
                t=end[w]
                if t not in live and t not in lab and t!=HOLE: live.add(t); st.append(t)
        inn=collections.defaultdict(set)
        for s in live:
            for w in A[s]:
                if end[w]!=s: inn[end[w]].add(w)
        def reach(fr,c):
            sn=set(fr); q=list(sn)
            while q:
                for w in A[q.pop()]:
                    t=end[w]
                    if w!=c and t not in sn and t in live: sn.add(t); q.append(t)
            return sn
        def once(s):
            X=lambda c: {end[w] for w in A[s] if end[w]!=s and w!=c and end[w] in live}
            if s not in reach(X(None),None): return '돌아오는 길 없음'
            if s==root: return None
            pr={root:None}; q=[root]
            for x in q:
                for w in A[x]:
                    t=end[w]
                    if t not in pr and t in live: pr[t]=(x,w); q.append(t)
            x=s
            while pr[x]:
                x,c=pr[x]
                if s not in reach([root],c) and s not in reach(X(c),c): return f'문 {c}'
            return None
        ch=False; late=[]
        for s in live:
            if s==HOLE: continue
            o=A[s]; lo=[w for w in o if end[w]==s]; ex=[w for w in o if end[w]!=s]; own=all(set(src[w])&live=={s} for w in lo)
            wl=[w for w in ex if lab.get(end[w])=='L']; r=None; one=len(inn[s])==1 and s!=root
            if wl: r=('W',f'{wl[0]}→L')
            elif not ex and own: r=('LW'[len(lo)%2],f'겹말 {len(lo)}개뿐')
            elif own and lo and one and len(lo)%2 and 'R3' in use: r=('W',f'한 번 문 {inn[s]} 겹말 {lo}')
            elif own and lo and one and 'R4' in use: dele|=set(lo); why['지움 '+','.join(map(str,lo))]=f'한 번 문 {inn[s]}'; ch=True; continue
            elif own and lo and 'R5' in use: late.append((s,lo))
            if r:
                if s==root: return dict(ans=r[0],why={**why,s:r[1]},lab=lab,live=live,words=set(),dele=dele)
                lab[s]=r[0]; why[s]=r[1]; ch=True
        if ch: continue
        for s,lo in late:
            z=once(s)
            if not z: continue
            if len(lo)%2:
                if s==root: return dict(ans='W',why={**why,s:z},lab=lab,live=live,words=set(),dele=dele)
                lab[s]='W'; why[s]=f'두 번 못 받음({z}) 겹말 {lo}'
            else: dele|=set(lo); why['지움 '+','.join(map(str,lo))]=f'두 번 못 받음({z})'
            ch=True; break
        if not ch: break
    return dict(ans=None,why=why,lab=lab,live=live,words={w for s in live for w in A[s]},dele=dele)
