# 단어를 하나도 지우지 않은 판의 증명서. 가정 '둑=W'는 둑에서 나가는 두 단어를 '둑뷁' 하나로 바꿔 적는다(뷁에서 낼 단어 없음).
import sys,lzma,subprocess; sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/a')
from lift import *
rev=['또꼬냥꽝','또꼬망꽝','돔얌꿍','꿍꿍','꿍꽝','꿍꽝꿍꽝']; r=audit('n_2h',revive=rev,show=False); live,lab,why=r['live'],r['lab'],r['why']; assert not r['bad']
g=[l.split() for l in open('T2.grp')]; have={w for x in g for w in x}; rest=defaultdict(list); [rest[(w[0],w[-1])].append(w) for w in W if w not in have and w not in ('둑슨','둑지꽝')]
g+=list(rest.values()); g.append(['둑뷁']); S=open('T2.syl').read().split()+['뷁']; gi={w:i for i,x in enumerate(g) for w in x}; assert len(gi)==2275
ex={gi['둑뷁']:(1,1)}
for s in lab:
    if lab[s]=='W' and s!='둑' and not why[s].startswith('겹말'): w=why[s]; assert not SRC[w]&live; ex[gi[w]]=(1,-1)
    if why[s].startswith('겹말'):
        for w in OUT[s]:
            if w[-1]==s: ex[gi[w]]=(len(g[gi[w]]),)*2
have2=set()
print('붙인 조건',len(ex)); add=' '.join(f'{k},{a},{b}' for k,(a,b) in ex.items() if k not in have2)
na=sum(k not in have2 for k in ex)
open('F.grp','w').write('\n'.join(' '.join(x) for x in g)+'\n'); open('F.dict','w').write(' '.join(gi)+'\n'); open('F.syl','w').write(' '.join(S)+'\n'); open('F.q','w').write('면 L\n')
ix={s:i for i,s in enumerate(S)}
with open('F.g','w') as f:
    print(len(g),len(S),file=f)
    for x in g: src=[ix[s] for s in S if s==x[0][0] or dueum(s)==x[0][0]]; print(len(x),ix[x[0][-1]],len(src),*src,file=f)
p=subprocess.Popen('xz -1 > F.cert.xz',shell=True,stdin=subprocess.PIPE,text=True)
for l in lzma.open('T2.cert.xz','rt'):
    a,b=l.split('|',1); h=a.split(' ',4); p.stdin.write(f'{h[0]} {h[1]} {h[2]} {int(h[3])+na} {h[4].rstrip()} {add} |{b}')
p.stdin.close(); p.wait()
