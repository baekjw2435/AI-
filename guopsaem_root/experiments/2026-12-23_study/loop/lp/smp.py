"""smp.py 증명 몇개 초 씨 [글자] : 증명의 지는 자리(U)를 무작위로 골라, 둑슨·슨몽을 쓴 뒤 세상에서 글자(몽)를 받은 쪽이 이기는지 풀어 본다"""
import sys,os,random,time; sys.path[:0]=['lp','.','cross']; cert,nn,T,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); Y=sys.argv[5] if len(sys.argv)>5 else '몽'
os.environ.pop('HOLE',None); os.environ.pop('BLOCK',None); os.environ['XOPT']=''
import lzma; from minb import *; import eng
G=[l.split() for l in open(f'lp/{cert}.grp')]; S=open(f'lp/{cert}.syl').read().split(); rows={}
for l in lzma.open(f'lp/{cert}.cert.xz','rt'): h,k=l.split('|',1); f=h.split(None,4); rows[int(f[0])]=(int(f[1]),int(f[2]),[tuple(map(int,t.split(','))) for t in k.split()])
r0=next(iter(rows)); pth={r0:()}; q=[r0]
for b in q:
    for g,c in rows[b][2]:
        if c not in pth and pth[b].count(g)<len(G[g]): pth[c]=pth[b]+(g,); q.append(c)
R=random.Random(sd); L=[b for b in q if rows[b][1]==0]; by=collections.defaultdict(list); [by[len(pth[b])//5].append(b) for b in L]; print('지는 자리',len(L),{k*5:len(v) for k,v in sorted(by.items())},flush=True)
K8='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(',')
for i in range(nn):
    b=R.choice(by[R.choice([k for k in sorted(by) if k*5<=int(os.environ.get('MAXD','99'))])]); c=collections.Counter(pth[b]); U=[w for g,n in c.items() for w in G[g][:n]]; blk=set(U+K8+['둑슨','슨몽']+[w for w in sys.argv[6:]])
    A,lam,why,lv=minboard(Y,blk,{'꽝':'W'}); X=[w for w in WW if w not in blk and w not in set(lv) and any(s in A for s in acc[w])]; base=list(blk)+X
    e=eng.Eng(base,'./lp/coreP11',T); t=time.time(); r=e.ask2(base,Y) if Y in e.ix else e.val.get(Y); m=e.last.split(); e.p.kill(); print(len(U),S[rows[b][0]],'산 단어',len(lv),r,round(time.time()-t,1),'초','상자',e.nb,' '.join(m[m.index('p'):m.index('p')+4]) if 'p' in m else '',flush=True)
