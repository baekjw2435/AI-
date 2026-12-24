"""rebase.py 옛증명서 새증명서 틀(같은 바탕의 증명서 이름) : 묶음 번호만 새 바탕의 것으로 바꾼다. 조건은 그대로(지운 단어의 0개 조건 포함)"""
import sys,lzma,subprocess,shutil
a,b,t=sys.argv[1:4]; A=[l.split() for l in open(f'lp/{a}.grp')]; T=[l.split() for l in open(f'lp/{t}.grp')]; w={x:i for i,g in enumerate(T) for x in g}
to=[]; parts={}
for i,g in enumerate(A):
    s={w[x] for x in g}; assert len(s)==1,(g,s); j=s.pop(); to.append(j); parts.setdefault(j,[]).append(i)
mul={j:p for j,p in parts.items() if len(p)>1 or sum(len(A[i]) for i in p)!=len(T[j])}; print('묶음',len(A),len(T),'합쳐지는 것',len(mul)); size=[len(g) for g in A]
S0=open(f'lp/{a}.syl').read().split(); S1=open(f'lp/{t}.syl').read().split(); si={x:i for i,x in enumerate(S1)}
x=subprocess.Popen(f'xz -T2 -1 -c > lp/{b}.cert.xz',shell=True,stdin=subprocess.PIPE,text=True); n=0
for l in lzma.open(f'lp/{a}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(); c={}
    for z in f[4:]: g,lo,hi=map(int,z.split(',')); c[g]=(lo,hi if hi>=0 else -1)
    o=[]; done=set()
    for g,(lo,hi) in c.items():
        j=to[g]
        if j not in mul: o.append((j,lo,hi)); continue
        if j in done: continue
        done.add(j); L=H=0; ok=True
        for i in mul[j]:
            lo2,hi2=c.get(i,(0,-1)); L+=lo2
            if hi2<0: hi2=size[i]
            H+=hi2
        o.append((j,L,H if H<len(T[j]) else -1))
        # 합쳐진 묶음의 조건은 부분 조건들을 모두 채울 때만 같은 뜻이다
        if not(L==0 and H==0 or len([i for i in mul[j] if i in c])==len(mul[j])): ok=False
        if not ok: globals().__setitem__('warn',globals().get('warn',0)+1)
    kd=' '.join(f"{to[int(t_.split(',')[0])]},{t_.split(',')[1]}" for t_ in k.split()); x.stdin.write(f"{f[0]} {si[S0[int(f[1])]]} {f[2]} {len(o)} {' '.join('%d,%d,%d'%q for q in o)} |{' '+kd if kd else ''}\n"); n+=1
x.stdin.close(); x.wait(); shutil.copy(f'lp/{t}.grp',f'lp/{b}.grp'); shutil.copy(f'lp/{t}.syl',f'lp/{b}.syl'); shutil.copy(f'lp/{a}.q',f'lp/{b}.q'); print('상자',n,'주의',globals().get('warn',0))
