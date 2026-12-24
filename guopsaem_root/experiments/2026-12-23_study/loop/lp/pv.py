"""pv.py 증명 [깊이] : 뿌리에서 이기는 쪽의 수를 따라 증명 나무의 위쪽을 보여 준다"""
import sys,subprocess
n,DP=sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2; S=open(f'lp/{n}.syl').read().split(); G=[l.split() for l in open(f'lp/{n}.grp')]; R={}
for l in subprocess.Popen(f'xz -dc lp/{n}.cert.xz',shell=True,stdout=subprocess.PIPE,text=True).stdout:
    h,k=l.split('|'); f=h.split(); R[int(f[0])]=(S[int(f[1])],int(f[2]),[tuple(map(int,t.split(','))) for t in k.split()])
seen={}
def sz(b):
    s={b}; q=[b]
    for x in q:
        for _,c in R[x][2]:
            if c in R and c not in s: s.add(c); q.append(c)
    return len(s)
def sh(b,d,p):
    y,r,k=R[b]; print('  '*d+p,f'{y}{"LW"[r]}',sz(b) if d<3 else '',flush=True)
    if d<DP:
        for g,c in k:
            if c in R: sh(c,d+1,'/'.join(G[g])[:30])
sh(0,0,'처음'); print('상자',len(R))
