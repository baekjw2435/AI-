"""vlib.py 이름 4 증명서 0 새묶음 바탕 : LIB 묶음의 상자를 하나하나 독립 검사기(vchk3)로 확인하고, 틀린 상자와 거기에 기댄 상자를 빼고 새 묶음으로 저장한다"""
import sys
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); n=len(Lib.Y); P('검사할 상자',n); open(f'/dev/shm/{nm}.grp','w').write('\n'.join(' '.join(w) for w in G)+'\n'); open(f'/dev/shm/{nm}.syl','w').write(' '.join(SY)+'\n')
FROM=int(ev('FROM','0')); SID=[si[x] for x in SL]; I=list(range(FROM,n)); M=len(I)//N+1
def part(j):
    mine=I[j*M:(j+1)*M]; ms=set(mine); kid={k for i in mine for k in Lib.KD[i][1::2]}-ms; r,w=os.pipe()
    p=subprocess.Popen(['../r5_chk/vchk3','dict.txt',f'/dev/shm/{nm}.grp',f'/dev/shm/{nm}.syl',f'/dev/fd/{r}'],stdin=subprocess.DEVNULL,stdout=open(f'/dev/shm/{nm}.{j}.out','w'),pass_fds=(r,),env=dict(os.environ,SMALL='1')); os.close(r); f=os.fdopen(w,'w')
    for t,L in ((1,mine),(0,sorted(kid))):
        for i in L:
            c=struct.unpack('<%dI'%(len(Lib.CS[i])//4),Lib.CS[i]); k=Lib.KD[i] if t else (); f.write(f"{i} {SID[Lib.Y[i]]} {Lib.R[i]} {len(c)+len(add)} {' '.join('%d,%d,%d'%(a&0xffff,a>>16&255,-1 if a>>24==255 else a>>24) for a in c)} {ad} |{''.join(f' {k[z]},{k[z+1]}' for z in range(0,len(k),2))}\n")
    f.close(); p.wait(); o=open(f'/dev/shm/{nm}.{j}.out').read().split('\n'); b=[int(l.split()[2]) for l in o if l.startswith('FAIL box')]; b=[x for x in b if x in ms]
    e=[l for l in o if l.startswith('boxes ')]; assert p.returncode in (0,1) and e and int(e[0].split()[1])==len(mine)+len(kid) and int(e[0].split()[5])>=len(b),(p.returncode,e,o[-3:]); pickle.dump(b,open(f'/dev/shm/{nm}.{j}.bad','wb')); print('조각',j,len(mine),'딸린',len(kid),'틀림',len(b),flush=True)
import gc; gc.freeze(); pid=[]
for j in range(N):
    q=os.fork()
    if not q:
        try: part(j)
        except BaseException as e: print('!!',repr(e)[:300],flush=True)
        os._exit(0)
    pid.append(q)
[os.waitpid(q,0) for q in pid]; bad=set()
for j in range(N): bad|=set(pickle.load(open(f'/dev/shm/{nm}.{j}.bad','rb')))
b0=len(bad); par=collections.defaultdict(list)
if bad:
    for i in range(n):
        for k in Lib.KD[i][1::2]: par[k].append(i)
    q=list(bad)
    for x in q:
        for p in par[x]:
            if p not in bad: bad.add(p); q.append(p)
P('틀린 상자',b0,'기댄 것까지',len(bad)); [P('  ',i,SL[Lib.Y[i]],'LW'[Lib.R[i]]) for i in sorted(bad)[:5]]
if out!='-':
    K=[i for i in range(n) if i not in bad]; ix={i:z for z,i in enumerate(K)}; kd=[]
    for i in K: k=Lib.KD[i]; kd.append(struct.pack('<%dI'%len(k),*[ix[v] if z&1 else v for z,v in enumerate(k)]))
    with lzma.open(f'lp/{out}.libtmp','wb',preset=0) as h: pickle.dump(([Lib.Y[i] for i in K],[Lib.R[i] for i in K],[Lib.CS[i] for i in K],kd),h,4)
    os.replace(f'lp/{out}.libtmp',f'lp/{out}.lib.xz'); P('저장',out,len(K))
os.system(f'rm -f /dev/shm/{nm}.*')
