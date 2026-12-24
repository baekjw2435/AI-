"""fixq.py 증명이름 뿌리 쓴단어,.. [둑이름표] : 뿌리 상자가 '쓰였다'고 요구하는 단어를 모두 모으고, 하나하나가 줄이기 규칙으로 설명되는지(산 단어가 아닌지) 확인한 뒤 물음을 적는다. 뿌리 상자가 '남아 있다'고 요구하는 단어가 실제로 안 쓰였는지도 본다"""
import subprocess,sys; sys.path.insert(0,'lp'); from red10 import *
n,r,E=sys.argv[1],sys.argv[2],[w for w in sys.argv[3].split(',') if w]; dk=sys.argv[4] if len(sys.argv)>4 else 'W'; b=red4(r,E,{'둑':dk} if dk!='-' else {})
G=[l.split() for l in open(f'lp/{n}_out.grp')]; gi={w:i for i,g in enumerate(G) for w in g}; q0=open(f'lp/{n}_out.q').read().split()[:2]
f=subprocess.run(f'xz -dc lp/{n}_out.cert.xz | head -1',shell=True,capture_output=True,text=True).stdout.split('|')[0].split(); need=[]; bad=[]; ge=[]
for a,lo,hi in (t.split(',') for t in f[4:]):
    g=G[int(a)]; free=[w for w in g if w not in E]
    if hi!='-1' and int(hi)<len(free):
        dead=[w for w in free if w not in b['words']]; k=len(free)-int(hi)
        if len(dead)<k: bad.append((g,hi,'산 단어가 막혀 있어야 한다'))
        need+=dead # 죽은 단어는 모두 막는다
    if int(lo)>len([w for w in free if w in b['words']] ) and int(lo)>len(free): bad.append((g,lo,'남아 있어야 한다'))
U=list(dict.fromkeys(B8+[w for w in E if w in gi]+need)); c=[len(g) for g in G]
for w in U: c[gi[w]]-=1
z=[(G[int(a)],lo,hi,c[int(a)]) for a,lo,hi in (t.split(',') for t in f[4:]) if c[int(a)]<int(lo) or (hi!='-1' and c[int(a)]>int(hi))]
print('뿌리',q0,'조건',len(f)-4,'막는 죽은 단어',len(need),'설명 안 되는 것',bad[:10],'남은 어긋남',z[:10]); open(f'lp/{n}_fix.q','w').write(' '.join(q0+U)+'\n')
