"""unrule.py 옛증명 새증명 단어 : 고리 규칙(loop/door/even)을 쓴 상자와 그 위 상자들에 '단어 0개' 조건을 덧붙인다(막힌 단어라 그 판에서는 옳다). 그 단어를 규칙 끈 풀이기로 되살리면 규칙 없는 증명이 된다"""
import sys,lzma,subprocess,os,shutil
a,b,w=sys.argv[1:4]; rf=f'lp/{b}.rule'; r=subprocess.run(['bash','-c',f'{'FAILOUT' if os.environ.get('HOLE') else 'RULEOUT'}={rf} {'../r5_chk/'+os.environ.get('VCHK','vchkH') if os.environ.get('HOLE') else '../v4/rules'} dict.txt lp/{a}.grp lp/{a}.syl <(xz -dc lp/{a}.cert.xz) < lp/{a}.q | tail -n 1'],capture_output=True,text=True).stdout.strip(); print(r)
G=[l.split() for l in open(f'lp/{a}.grp')]; U=set(open(f'lp/{a}.q').read().split()[1:]); FX=w=='-'
live=open('lp/rs.live').read().split() if FX else []; g0=next(i for i,g in enumerate(G) if (g[0] in live and not set(g)&U if FX else w in g)); assert FX or len(G[g0])==1 # FX: 풀이기가 아는 산 단어에 '250개 넘게 남음'이라는 있을 수 없는 조건을 단다
bad={int(l.split()[0]) for l in open(rf)} if os.path.exists(rf) else set(); n0=len(bad); L=[l.rstrip('\n') for l in lzma.open(f'lp/{a}.cert.xz','rt')]; ids=[int(l.split(' ',1)[0]) for l in L]
kd={i:[int(t.split(',')[1]) for t in l.split('|',1)[1].split()] for i,l in zip(ids,L)}; par={}
for i,k in kd.items():
    for x in k: par.setdefault(x,[]).append(i)
q=list(bad)
while q:
    for p in par.get(q.pop(),()):
        if p not in bad: bad.add(p); q.append(p)
x=subprocess.Popen(f'xz -T2 -1 -c > lp/{b}.cert.xz',shell=True,stdin=subprocess.PIPE,text=True)
for i,l in zip(ids,L):
    if i in bad:
        h,k=l.split('|',1); f=h.split(); c=f[4:]; m=[t for t in c if int(t.split(',')[0])==g0]
        assert FX or not m or m[0]==f'{g0},0,0',m
        if FX: l=f"{' '.join(f[:3])} {len(c)-len(m)+1} {' '.join([t for t in c if t not in m]+[f'{g0},250,-1'])} |{k}" # 채울 수 없는 조건: 이 상자는 다시 쓰이지 않는다
        elif not m: l=f"{' '.join(f[:3])} {int(f[3])+1} {' '.join(c+[f'{g0},0,0'])} |{k}"
    x.stdin.write(l+'\n')
x.stdin.close(); x.wait(); [shutil.copy(f'lp/{a}.{e}',f'lp/{b}.{e}') for e in ('grp','syl','q')]; open(f'lp/{b}.fix','w').write(' '.join(str(j) for j,i in enumerate(ids) if i in bad)); print('규칙 상자',n0,'그 위까지',len(bad),'/',len(L))
