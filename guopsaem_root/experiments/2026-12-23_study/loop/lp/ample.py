"""넉넉함 정리를 실제 판에 적용: 예측 패 글자에서 시작해 조건을 어기는 글자를 빼 나가 S를 구한다. 끝나는 답(막다른 글자로 가는 단어)이 있으면 넉넉하다고 본다."""
import sys; sys.path[:0]=['lp','cross']; from acc import *
SRC={w:frozenset(y for y in Sy if y in acc[w]) for w in W}
def region(al,S0):
    S=set(S0); out=collections.defaultdict(list); inn=collections.defaultdict(list)
    for w in al:
        for y in SRC[w]: out[y].append(w)
        inn[w[-1]].append(w)
    def bad(x):
        for w in out[x]:
            t=w[-1]
            if t in S:
                if SRC[w]==frozenset([t]) and sum(SRC[v]==SRC[w] for v in out[t] if v[-1]==t)%2==0: continue
                return True
            if any(not out[v[-1]] for v in out[t]): continue
            if sum(1 for v in out[t] if v[-1] in S and len(SRC[v])==1) < sum(1 for v in inn[t] if SRC[v]&S): return True
        return False
    while True:
        b={x for x in S if bad(x)}
        if not b: return S
        S-=b
def close(al):
    v={}; out=collections.defaultdict(list); [out[y].append(w) for w in al for y in SRC[w]]; ch=True
    while ch:
        ch=False
        for y in Sy:
            if y in v: continue
            if any(v.get(w[-1])=='L' for w in out[y]): v[y]='W'; ch=True
            elif all(v.get(w[-1])=='W' for w in out[y]): v[y]='L'; ch=True
    return v
if __name__=='__main__':
    S0=lambda f:{l.split()[0]:l.split()[1] for l in open(f).read().split('\n') if l}
    for nm,U0,T in (('온 판',[],{}),('k형',NM+G+['꾼둑꾼둑'],S0('lp/nk.q')),('a형',NM+G,S0('lp/na_1.q'))):
        u=set(U0); al=[w for w in W if w not in u]; c=close(al); e=EV(U0,'0'); v=e(()); S=region(al,[y for y in Sy if v[y]=='L']); Lp=S|{y for y in c if c[y]=='L'}; Wp={y for y in c if c[y]=='W'}
        for y in Sy:
            if y in Lp or y in Wp: continue
            for w in al:
                if y in SRC[w] and w[-1] in S:
                    al2=[x for x in al if x!=w]; v2=e([w])
                    if w[-1] in region(al2,[z for z in Sy if v2[z]=='L']): Wp.add(y); break
        print(nm,'글자',len(Sy),'닫힘만으로',len(c),'| 정리로 더 정해진 것 패',len(S-set(c)),'승',len(Wp-set(c)),'| 아는 값과 어긋남',[y for y in T if (y in Lp and T[y]=='W') or (y in Wp and T[y]=='L')],'| 새로',''.join(y for y in (Lp|Wp)-set(c) if T and y not in T),flush=True)
        if nm=='온 판': print('   패:',''.join(sorted(S-set(c))),' 승:',''.join(sorted(Wp-set(c))))
