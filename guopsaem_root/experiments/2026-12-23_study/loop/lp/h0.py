"""몽 카드 판 H0: 1단계(꾼=승 둑=패 상수), 몽으로 끝나는 단어는 모두 뺌. 단 A가 T(몽을 넘길 수 있는 글자)를 받으면 A 승으로 친다.
  = B는 T로 끝나는 단어를 못 낸다(vb=0). 락을 A가/ B가 받는 두 경우를 물어, 하나라도 B 승이면 B는 다시는 몽을 받지 않고 이긴다."""
import sys,random,time,collections,subprocess; sys.path[:0]=['lp','.','cross']; from exp import W,M,du
T0={w[0]:w for w in W if w[-1]=='몽' and w not in('슨몽','몽중설몽')}
Tw=collections.defaultdict(list)
for w in W:
    if w[-1]=='몽' and w not in('슨몽','몽중설몽'): Tw[w[0]].append(w)
AC={}
def acc(s): return (s,du(s)) if du(s)!=s else (s,)
Sy=sorted({w[-1] for w in W}); OUTW=collections.defaultdict(list)
for w in W:
    for s in Sy:
        if w[0]==s or w[0]==du(s): OUTW[s].append(w)
def build(used,const):
    """used: 쓰인 단어. 상수는 역할 없이 양쪽에 다 맞는 것만: const. 반환 rel 입력용 판"""
    us=set(used)|M; al={w for w in W if w not in us}; T={s for s in Sy if any(m not in used for t in acc(s) for m in Tw.get(t,[]))}
    # 역할별 상수 닫힘: LA(A가 받으면 짐) WB(B가 받으면 이김) / LB, WA
    LA=set();WB=set();LB=set();WA=set(T)
    for s,v in const.items(): (WA if v=='W' else LA).add(s); (WB if v=='W' else LB).add(s)
    ch=True
    while ch:
        ch=False
        for s in Sy:
            o=[w[-1] for w in OUTW[s] if w in al]
            if s not in WB|LB:
                if any(t in LA for t in o): WB.add(s); ch=True
                elif all(t in WA for t in o): LB.add(s); ch=True
            if s not in WA|LA:
                if any(t in LB for t in o): WA.add(s); ch=True
                elif all(t in WB for t in o): LA.add(s); ch=True
    return al,T,LA,WB,LB,WA
def reach(al,c,y,bt):
    LA,WB,LB,WA=c; RA=set();RB=set(); q=[(y,bt)]; (RB if bt else RA).add(y)
    while q:
        s,b=q.pop()
        for w in OUTW[s]:
            if w not in al: continue
            t=w[-1]
            if b and t not in WA|LA and t not in RA: RA.add(t); q.append((t,0))
            if not b and t not in WB|LB and t not in RB: RB.add(t); q.append((t,1))
    return RA,RB
if __name__=='__main__':
    C={'꾼':'W','둑':'L'}
    for used in (['꾼둑','둑슨'],['꾼둑','둑슨','면급','급수꾼']):
        al,*c=build(used,C); T,*c=c; print('쓰임',used,'T',''.join(sorted(T)),'| LA',len(c[0]),'WB',len(c[1]),'LB',len(c[2]),'WA',len(c[3]))
        for y in '락면':
            for bt in (0,1): RA,RB=reach(al,c,y,bt); print('  ',y,'B차례' if bt else 'A차례','닿는 글자 A',len(RA),'B',len(RB),'합친 글자',len(RA|RB),'| 값',('승' if y in c[1] else '패' if y in c[2] else '?') if bt else ('승' if y in c[3] else '패' if y in c[0] else '?'))
