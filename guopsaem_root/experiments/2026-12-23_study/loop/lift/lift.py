# 처음부터 새로 짠 '줄인 판 -> 온전한 판' 검사 (wf/a). 단어표와 .q/.grp/.syl/.cert 첫 줄만 읽는다.
import sys,lzma
from collections import defaultdict,deque
M='/tmp/claude-0/s/277957607726/scratchpad/indep/me/'
W=open(M+'dict.txt',encoding='utf8').read().split()
CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'; JUNG='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
def dueum(c):
    x=ord(c)-0xAC00
    if not 0<=x<11172: raise ValueError(c)
    a,b,t=CHO[x//588],JUNG[x%588//28],x%28
    if a=='ㄹ' and b in 'ㅑㅕㅖㅛㅠㅣ': a='ㅇ'
    elif a=='ㄹ' and b in 'ㅏㅐㅗㅚㅜㅡ': a='ㄴ'
    elif a=='ㄴ' and b in 'ㅕㅛㅠㅣ': a='ㅇ'
    return chr(0xAC00+CHO.index(a)*588+JUNG.index(b)*28+t)
LET=sorted({w[0] for w in W}|{w[-1] for w in W})
def moves(s): 
    h={s,dueum(s)}
    return [w for w in W if w[0] in h]
OUT={s:moves(s) for s in LET}
SRC=defaultdict(set)
for s in LET:
    for w in OUT[s]: SRC[w].add(s)
def reach(root,dead,stop=()):
    seen={root}; q=deque([root]); par={root:None}
    while q:
        s=q.popleft()
        if s in stop: continue
        for w in OUT[s]:
            if w in dead or w[-1] in seen: continue
            seen.add(w[-1]); par[w[-1]]=(s,w); q.append(w[-1])
    return seen,par
def labels(live,hyp,loops,gone=()):
    """산 글자가 아닌 글자에만 이름표. R1 근거 단어는 산 글자에서 낼 수 없어야 한다. rank가 줄어드는 순서로 붙인다."""
    lab={hyp:'W'}; why={hyp:'가정'}; rank={hyp:0}
    while True:
        new=[]
        for s in LET:
            if s in lab or s in live: continue
            o=[w for w in OUT[s] if w not in gone]; L=[w for w in o if lab.get(w[-1])=='L' and not SRC[w]&live]
            if L: new.append((s,'W',L[0])); continue
            if all(lab.get(w[-1])=='W' for w in o): new.append((s,'L','모두 W' if o else '낼 단어 없음')); continue
            if loops:
                lp=[w for w in o if w[-1]==s]; ex=[w for w in o if w[-1]!=s]
                if lp and all(SRC[w]=={s} for w in lp) and all(lab.get(w[-1])=='W' for w in ex): new.append((s,'LW'[len(lp)%2],f'겹말{len(lp)}'))
        if not new: return lab,why,rank
        r=max(rank.values())+1
        for s,v,y in new: lab[s]=v; why[s]=y; rank[s]=r
def audit(name,hyp='둑',revive=(),show=True):
    q=open(M+f'lp/{name}.q',encoding='utf8').read().split(); root,ans,U=q[0],q[1],q[2:]
    P=print if show else (lambda *a:0)
    P('== ',name,root,ans,'지운 단어',len(U),'중복',len(U)-len(set(U)),'사전에 없는 것',[w for w in U if w not in set(W)])
    U=set(U)-set(revive)
    live,par=reach(root,U); P('산 글자(낼 수 있는 글자)',len(live),'가정 글자가 살아 있나',hyp in live)
    LW={w for s in live for w in OUT[s] if w not in U}; P('산 단어',len(LW))
    nosrc=[w for w in U if not SRC[w]&live]; P('지웠지만 산 글자에서 낼 수도 없는 단어(무해)',len(nosrc),nosrc[:40])
    for loops in (False,True):
        lab,why,rank=labels(live,hyp,loops)
        bad=[w for w in sorted(U) if SRC[w]&live and lab.get(w[-1])!='W']
        P(f'-- 겹말 규칙 {"씀" if loops else "안 씀"}: 이름표 W {sum(v=="W" for v in lab.values())} L {sum(v=="L" for v in lab.values())}, 설명 안 되는 단어 {len(bad)}:')
        d=defaultdict(list)
        for w in bad: d[w[-1]].append(w)
        for t in sorted(d): P('   →',t,'(산 글자)' if t in live else f'(이름표 {lab.get(t)})',d[t])
    return dict(root=root,U=U,live=live,LW=LW,lab=lab,why=why,rank=rank,bad=bad,par=par)
if __name__=='__main__':
    assert len(W)==2276==len(set(W))
    G=[l.split() for l in open(M+'lp/n_2h.grp',encoding='utf8')]; S=open(M+'lp/n_2h.syl',encoding='utf8').read().split()
    flat=[w for g in G for w in g]; print('묶음',len(G),'단어',len(flat),'사전과 같은가',sorted(flat)==sorted(W),'시작·끝 한결같은가',all(len({(w[0],w[-1]) for w in g})==1 for g in G),'같은 시작끝이 두 묶음으로',len(G)-len({(g[0][0],g[0][-1]) for g in G}))
    r=audit('n_2h'); U=r['U']
    f=next(iter(lzma.open(M+'lp/n_2h.cert.xz','rt'))).split('|')[0].split(); print('뿌리 상자 글자',S[int(f[1])],'답',f[2],'조건 수',f[3],len(f)-4)
    v=[]; up=[]; full=[]
    for t in f[4:]:
        g,lo,hi=map(int,t.split(',')); n=sum(w not in U for w in G[g]); N=len(G[g])
        if n<lo or (hi>=0 and n>hi): v.append((G[g],n,lo,hi))
        if hi>=0: up.append((G[g],lo,hi))
        if N<lo or (hi>=0 and N>hi): full.append((G[g],N,lo,hi))
    print('줄인 판이 뿌리 상자 조건을 어기는 곳',v); print('위 한계 있는 묶음',len(up),up); print('온전한 판이 어기는 조건',len(full),full)
