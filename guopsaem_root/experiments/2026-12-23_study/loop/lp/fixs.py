"""fixs.py 바탕이름 살릴단어 자리당초 몫/전체 [빌릴상자] [저장이름] : 바탕 증명(.ck)에서 단어를 살리면 깨지는 상자(뿌리샘)마다 뿌리에서 가는 길 하나의 자리를 따로 푼다. 푼 증명을 한 파일로 모은다"""
import sys,struct,os,time,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
bn,w0,sec,pt=sys.argv[1:5]; bx=[x for x in (sys.argv[5] if len(sys.argv)>5 else '').split(',') if x]; sv=sys.argv[6] if len(sys.argv)>6 else ''; I,NN=map(int,pt.split('/')); sec=float(sec)
opt="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0').replace('LT0 40000',f'LT0 {sec}')+";EXPN 0;EXW 0"
err=open(f'lp/fx_{w0}_{I}.err','w'); P=subprocess.Popen
eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=err)); e=eng.Eng([],'./lp/coreZ46',secs=100000,tt=6,opts=opt); eng.subprocess.Popen=P; nm=lambda g:'/'.join(e.g[g])
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]; blk=[e.gi[w.split('/')[0]] for i in rest for w in st[i-1]]; W={e.gi[w] for w in w0.split('+')}
allw=set(blk)
for b in [bn]+bx: allw|={e.gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
x=sorted(allw); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n")
for b in [bn]+bx:
    hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/fx{os.getpid()}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
d=open(f'lp/{bn}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(n):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16; h=False
    for i in range(k):
        g,l,u=struct.unpack_from('<HBB',d,p+4*i)
        if g in W and u<len(e.g[g]): h=True
    p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q; B[x]=(y,r,h,list(zip(K[::2],K[1::2])))
par={root:None}; q=collections.deque([root])
while q:
    v=q.popleft()
    for g,z in B[v][3]:
        if z not in par: par[z]=(v,g); q.append(z)
def path(x):
    r=[]
    while par[x]: x,g=par[x]; r.append(g)
    return r[::-1]
src=[x for x,(y,r,h,ks) in B.items() if h and x in par and not any(B[z][2] for g,z in ks)]; tot=sum(1 for v in B.values() if v[2]); src.sort(key=lambda x:len(path(x))); mine=src[I::NN]; print('샘',len(src),'물든 상자',tot,'몫',len(mine),flush=True)
base=[e.gi[w] for w in '꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')]+[g for g in blk for _ in range(len(e.g[g])) if g not in W]; ok=[]; bad=[]; t0=time.time()
flip=0; up=collections.Counter(); seen={}
def ask(x,sec=sec):
    if x in seen and seen[x]: return seen[x]
    y,r,_,_=B[x]; pp=base+path(x); e.p.stdin.write(f"-60 {y} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split()
    if a and a[0] in 'WL': v=1 if (a[0]=='W')==(r==1) else -1; ok.append((x,int(a[2])))
    else: v=0
    seen[x]=v; return v
badp={}
for x in mine:
    v=ask(x); z=x; h=0
    if v<0: flip+=1
    while v<0 and par[z]: z=par[z][0]; h+=1; v=ask(z)   # 뒤집힌 자리는 한 수 위로 올라가 다른 수가 있는지 본다
    if v<0: print('뿌리까지 뒤집힘',' '.join(map(nm,path(x)))[:200],flush=True)
    if h: up[h if v>0 else 'x']+=1
    if v==0 and z not in badp: badp[z]=x; bad.append(z)
    if time.time()-t0>float(os.environ.get('MAXT','1e9')): print('시간 끝',mine.index(x)+1); break
S2=float(os.environ.get('SEC2','0'))
if S2:   # 못 푼 자리에만 시간을 더 준다
    for z in bad[:]:
        t1=time.time(); v=ask(z,S2); print('다시',e.S[B[z][0]]+'LW'[B[z][1]],{1:'풀림',-1:'뒤집힘',0:'못 풂'}[v],f'{time.time()-t1:.1f}초',' '.join(map(nm,path(z)))[-120:],flush=True)
        if v: bad.remove(z)
print('뒤집힌 샘',flip,'올라간 층',dict(up),end=' | ')
print('푼 것',len(ok),'못 푼 것',len(bad),f'{time.time()-t0:.0f}초'); C=collections.Counter(e.S[B[x][0]]+'LW'[B[x][1]] for x in bad); print('못 푼 글자',C.most_common(12))
for x in bad[:int(os.environ.get('SHOW','40'))]: print('  ',e.S[B[x][0]]+'LW'[B[x][1]],' '.join(map(nm,path(x)))[:300])
if sv and ok: e.p.stdin.write(f"-64 lp/{sv}.ck {len(ok)} {' '.join(str(b) for x,b in ok)}\n"); e.p.stdin.flush(); print(e.p.stdout.readline().strip()); open(f'lp/{sv}.all','w').write('\n'.join(nm(g) for g in sorted(allw)))
e.p.kill()
