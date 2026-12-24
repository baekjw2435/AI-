"""stm.py 증명서 도는계산이름 살릴단어 : 표준입력 "글자 쓴단어,.." 자리마다 낼 수 있는 단어와, 낸 뒤의 자리가 도는 계산의 공유 묶음에서 L/W/?인지 (풀이 없이 찾아만 본다)"""
import sys,pickle,lzma,os
import numpy as np
cn,libs,live=sys.argv[1:4]; live=set(live.split(','))
G=[l.split() for l in open(f'lp/{cn}.grp')]; S=open(f'lp/{cn}.syl').read().split(); si={s:i for i,s in enumerate(S)}; gi={w:i for i,g in enumerate(G) for w in g}; cap=np.array([len(g) for g in G]); bl=[w for w in open(f'lp/{cn}.q').read().split()[2:] if w not in live and w in gi]
def conv(c):
    k=ord(c)-0xAC00; a,b,d=k//588,k%588//28,k%28
    if a==5: a=11 if b in(2,6,7,12,17,20) else 2 if b in(0,1,8,11,13,18) else a
    elif a==2 and b in(6,12,17,20): a=11
    return chr(0xAC00+a*588+b*28+d)
Q=[]
for l in sys.stdin:
    if l.strip(): a=l.split(); Q.append((a[0],a[1].split(',') if len(a)>1 else []))
def av(u):
    v=cap.copy()
    for w in bl+u: v[gi[w]]-=1
    return v
J=[]; ys=set()
for y,u in Q:
    v=av(u); mv=[i for i,g in enumerate(G) if g[0][0] in (y,conv(y)) and v[i]>0]; J.append((y,u,v,mv)); ys|={y}|{G[i][0][-1] for i in mv}
T={}
def load(Y,R,CS,sy):
    for i,(y,r,c) in enumerate(zip(Y,R,CS)):
        if sy[y] in ys: T.setdefault((sy[y],r),[]).append(np.frombuffer(c,dtype='<u4'))
import mmap,struct
SL_=open('lp/SL.txt').read().split(); fd=os.open(f'/dev/shm/{libs}.lib',os.O_RDONLY); m=mmap.mmap(fd,0,prot=mmap.PROT_READ); e=64+4*struct.unpack('<Q',m[0:8])[0]; o=64; H=struct.Struct('<3I')
while o<e:
    i,yr,n=H.unpack_from(m,o); o+=12
    if SL_[yr&0xffff] in ys: T.setdefault((SL_[yr&0xffff],yr>>16),[]).append(np.frombuffer(m[o:o+4*n],dtype='<u4'))
    o+=4*n
X={k:(np.concatenate(v),np.repeat(np.arange(len(v)),[len(x) for x in v]),len(v)) for k,v in T.items()}
def look(y,v):
    for r in (1,0):
        t=X.get((y,r))
        if t is None: continue
        x,o,n=t; q=v[x&0xffff]; bad=(q<(x>>16&255))|(q>(x>>24)); ok=np.bincount(o[bad],minlength=n)==0
        if ok.any(): return 'LW'[r]
    return '?'
for y,u,v,mv in J:
    print('==',y,'←',' '.join(u),':',look(y,v)); o={}
    for i in mv: v[i]-=1; o.setdefault(look(G[i][0][-1],v),[]).append(G[i][0]); v[i]+=1
    for k in 'L?W': k in o and print('  ',{'L':'이기는 수','?':'모름','W':'지는 수'}[k],len(o[k]),' '.join(o[k][:40]))
