"""손 증명 확인: 진짜 판에서 첫 단어 {긍 혜 착 플란넬 후란넬 벨벳 흉}만 남으면 A가 진다.
B는 아래 표대로만 두고 A는 규칙이 허락하는 모든 단어를 둔다. 풀이기를 쓰지 않는다. 사전과 두음 규칙만 쓴다.
벳·흉을 받은 B는 고리 규칙(손 증명)으로 이긴다고 놓고, 그 조건(제자리 단어가 남아 있고 들어올 길이 없음)을 그때그때 확인한다."""
import sys,collections
W=open(sys.argv[1] if len(sys.argv)>1 else 'dict.txt').read().split(); sys.setrecursionlimit(10000)
def du(c):
    o=ord(c)-0xAC00; t=o%28; m=o//28%21; l=o//588; nl=l
    if l==5: nl=11 if m in(2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else l
    elif l==2 and m in (6,12,17,20): nl=11
    return chr(0xAC00+nl*588+m*28+t)
byf=collections.defaultdict(list)
for w in W: byf[w[0]].append(w)
out=lambda s: byf[s]+(byf[du(s)] if du(s)!=s else [])
inn=collections.defaultdict(list)
for w in W: inn[w[-1]].append(w)
KEEP={'면긍','면혜','면착','면플란넬','면후란넬','면벨벳','면흉'}; assert KEEP<=set(W)
start=frozenset(w for w in W if w[0]=='면' and w not in KEEP)
RULE={'긍':['긍휼'],'혜':['혜휼'],'쟁':['쟁기꾼'],'둑':['둑슨'],'형':['형성면'],'착':['착즙'],'청':['청기면'],'넬':['넬슨']}
memo={}; stat=collections.Counter(); far=0
def loop(z,u):   # z를 받은 쪽이 고리 규칙으로 이기는 조건
    return z+z not in u and z+z in W and all(w in u for w in inn[z] if w!=z+z)
def A(s,u,d):    # A가 s를 받음. A가 지면 True
    global far
    far=max(far,d)
    if (s,u) in memo: return memo[s,u]
    stat['A 국면']+=1; mv=[w for w in out(s) if w not in u]; r=True
    for w in mv:
        if not B(w[-1],u|{w},d+1): print('실패',s,w,sorted(u-start)); r=False; break
    if not mv: stat['A 막힘 '+s]+=1
    memo[s,u]=r; return r
def B(s,u,d):
    if s in '벳흉뽈홰':
        if s=='벳': return '벳짚' not in u and play('벳짚',u,d)
        stat['고리 '+s]+=1; return loop(s,u)
    if s=='몽': w='몽꾼' if '넬슨' in u and '둑슨' not in u else '몽탄면'; return w not in u and play(w,u,d)
    return s in RULE and RULE[s][0] not in u and play(RULE[s][0],u,d)
def play(w,u,d): stat['B '+w]+=1; return A(w[-1],u|{w},d+1)
print('A 패배' if A('면',start,0) else '실패','| 국면',len(memo),'가장 긴 진행',far,'단어',dict(stat))
