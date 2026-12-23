"""증명 고치기: 단어 w를 막은 판의 증명에서, 'w가 없다'에 기대는 상자를 끝에 가까운 것부터 w가 있는 판에서 다시 푼다.
fix.py 서버 증명서 되살릴단어 총초 짧은초 팀초 [기록이름]   증명서의 물음은 하나여야 한다"""
import sys,time,re,json,lzma,collections
sys.path[:0]=['.','lp','cross']; from naive import W as WW,acc
sv,nm,w0,T,sec,tm=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); out=sys.argv[7] if len(sys.argv)>7 else ''
t0=time.time(); tag='f%d'%(int(t0)%100000); n=0
def P(*z): print('%5.0f'%(time.time()-t0),*z,flush=True)
def send(cmd,key):
    f=f'lp/{sv}.log'; off=len(open(f,'rb').read()); open(f'lp/{sv}.cmd','a').write(cmd+'\n')
    while True:
        time.sleep(.05)
        for l in open(f,'rb').read()[off:].decode('utf-8','replace').split('\n')[:-1]:
            if '>>' not in l[:12] and key in l: return l
G=[l.split() for l in open(f'lp/{nm}.grp')]; S=open(f'lp/{nm}.syl').read().split(); gi={w:i for i,ws in enumerate(G) for w in ws}
q=open(f'lp/{nm}.q').read().strip().split('\n'); assert len(q)==1; q=q[0].split(); root_y,root_r,U0=q[0],q[1],q[2:]; gw=gi[w0]; assert len(G[gw])==1 and w0 in U0,'묶음에 단어가 여럿이거나 막은 단어가 아님'
B={}; first=None
for l in lzma.open(f'lp/{nm}.cert.xz','rt'):
    h,k=l.rstrip('\n').split('|',1); f=h.split(); b=int(f[0]); first=first or b; dep=any(c.startswith(f'{gw},') and c.endswith(',0') for c in f[4:]); B[b]=(S[int(f[1])],int(f[2]),dep,[tuple(map(int,t.split(','))) for t in k.split()])
assert B[first][0]==root_y
# 닿는 순서대로 실제 자리 하나씩
st={first:(None,None)}; o=[first]; av0=[sum(x not in set(U0) for x in ws) for ws in G]
def used(b):
    L=[]
    while st[b][0] is not None: L.append(st[b][1]); b=st[b][0]
    c=collections.Counter(L); u=set(U0); R=[]
    for g,k in c.items(): a=[x for x in G[g] if x not in u][:k]; assert len(a)==k; R+=a
    return R,c
for b in o:
    c=used(b)[1] if B[b][3] else None
    for g,k in B[b][3]:
        if k not in st and av0[g]-c[g]>0: st[k]=(b,g); o.append(k)
D=[b for b in o if B[b][2]]; H={}
sys.setrecursionlimit(100000)
def ht(b):
    if b not in H: H[b]=1+max([ht(k) for g,k in B[b][3] if k in st and B[k][2]],default=-1)
    return H[b]
for b in D: ht(b)
D.sort(key=lambda b:H[b]); P('상자',len(B),'닿은 것',len(o),f'{w0}에 기대는 것',len(D),'맨 아래',sum(H[b]==0 for b in D),'높이',max(H.values()))
base=[x for x in U0 if x!=w0]; R={}; flip=[]
u0=set(l for l in open('lp/toM.txt').read().strip().split(','))  # 서버 바탕에 이미 있는 것은 보내지 않는다
from hub6 import FW as _F
send_base=[x for x in base if x not in u0 and x not in set(_F)]
def ask(L,t):
    global n; n+=1; k0=f'{tag}.{n}_'; l=send(f's {t} '+' '.join(f'{k0}{b}={",".join(send_base+used(b)[0])}>{B[b][0]}' for b in L),f' {k0}{L[0]}')
    for m in re.finditer(r' '+re.escape(k0)+r'(\d+)([WL?])(?= )',l):
        b=int(m.group(1)); r=m.group(2)
        if r!='?': R[b]=r; r==('LW'[B[b][1]]) or flip.append(b)
rd=0
while time.time()-t0<T:
    todo=[b for b in D if b not in R]
    # 아직 안 풀린 근거에 기대는 상자는 뒤로 미룬다
    bad=set(b for b in todo); ready=[b for b in todo if not any(k in bad for g,k in B[b][3])]
    if not todo: break
    if not ready: break
    s0=len(R)
    for i in range(0,len(ready),60):
        if time.time()-t0>T: break
        ask(ready[i:i+60],sec)
    rd+=1; got=len(R)-s0; left=[b for b in ready if b not in R]
    if rd%5==1 or got==0: P(f'{rd}번째: 물은 것 {len(ready)} 풀린 것 {got} 남은 상자 {len(D)-len(R)} 뒤집힘 {len(flip)} 안 풀린 자리',' '.join(f'{a}{c}' for a,c in collections.Counter(B[b][0]+'LW'[B[b][1]] for b in left).most_common(10)),f'{sec}초')
    if got==0: 
        l=send(f'q {tm} {",".join(send_base)}>{root_y}',f'>{root_y} 받는 쪽'); r='W' if '받는 쪽 승' in l else 'L' if '받는 쪽 패' in l else '?'; P('처음 자리',r)
        if r!='?': break
        sec*=2
else: P('시간 다 됨')
l=send(f'q {tm} {",".join(send_base)}>{root_y}',f'>{root_y} 받는 쪽'); r='W' if '받는 쪽 승' in l else 'L' if '받는 쪽 패' in l else '?'
P('끝',w0,'되살린 판의 처음 자리',r,'(기대',root_r+')','남은 상자',len(D)-len(R),'뒤집힘',len(flip),collections.Counter(B[b][0]+'LW'[B[b][1]] for b in flip).most_common(6))
if r==root_r and out: send(f'save {out} 1',f'저장 {out}'); P('저장',out)
