"""python3 hand8.py : 진짜 판, 첫 단어 {긍 혜 착 플란넬 후란넬 벨벳 흉 + 쟁(또는 절정쟁)}. B는 정한 표대로만 둔다.
풀이기에 맡기는 자리는 '문이 쓰인 뒤 A가 둑지꽝을 내서 B가 꽝을 받은 자리'뿐이고, 그 자리를 모두 모아 h8.need에 적는다."""
import sys,collections
X=sys.argv[1]; W=open('dict.txt').read().split(); sys.setrecursionlimit(10000)
def du(c):
    o=ord(c)-0xAC00; t=o%28; m=o//28%21; l=o//588; nl=l
    if l==5: nl=11 if m in(2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else l
    elif l==2 and m in (6,12,17,20): nl=11
    return chr(0xAC00+nl*588+m*28+t)
byf=collections.defaultdict(list); inn=collections.defaultdict(list)
for w in W: byf[w[0]].append(w); inn[w[-1]].append(w)
out=lambda s: byf[s]+(byf[du(s)] if du(s)!=s else [])
KEEP={'면긍','면혜','면착','면플란넬','면후란넬','면벨벳','면흉',X}; assert KEEP<=set(W); start=frozenset(w for w in W if w[0]=='면' and w not in KEEP)
RULE={'긍':['긍휼'],'혜':['혜휼'],'둑':['둑슨'],'형':['형성면'],'착':['착즙'],'청':['청기면'],'넬':['넬슨'],'벳':['벳짚'],'운':['운곡면'],'뉘':['뉘우춤'],'락':['낙면'],'못':['못둑']}
memo={}; stat=collections.Counter(); far=0; need=set()
loop=lambda z,u: z+z not in u and all(w in u for w in inn[z] if w!=z+z)
def A(s,u,d):
    global far
    far=max(far,d)
    if (s,u) in memo: return memo[s,u]
    r=True
    for w in out(s):
        if w not in u and not B(w[-1],u|{w},d+1): print('실패',s,w,' '.join(sorted(u-start))); r=False; break
    memo[s,u]=r; return r
def B(s,u,d):
    if s in '흉뽈홰': return loop(s,u)
    if s=='꽝': need.add(u); return True
    if s=='쟁': c=['쟁기꾼'] if '둑슨' not in u else ['쟁볕']
    elif s=='꾼': c=[w for w in ('꾼둑','꾼둑꾼둑') if w not in u][:1] if '둑슨' in u else []
    elif s=='몽': c=['몽꾼' if '넬슨' in u and '둑슨' not in u else '몽탄면']
    else: c=RULE.get(s,[])
    return bool(c) and c[0] not in u and A(c[0][-1],u|{c[0]},d+1)
r=A('면',start,0); print(X,'A 패배(꽝 자리가 모두 B 승이면)' if r else '실패','| 국면',len(memo),'| 풀이기에 맡길 꽝 자리',len(need),'| 가장 긴 진행',far)
open('h8.need','w').write('\n'.join('꽝 W '+' '.join(sorted(u)) for u in need)+'\n')
