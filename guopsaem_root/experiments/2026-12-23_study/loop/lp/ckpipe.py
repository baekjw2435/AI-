"""ckpipe.py 이름(.ck) 글자 답 "쓴 단어" "막은 묶음(대표)" : ckconv 와 같은 검사(vchk3). 디스크에 풀어 쓰지 않고 관으로 바로 넘긴다"""
import sys,subprocess,time,struct,os,mmap,threading; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; nm,y,r,U,X=sys.argv[1:6]; e=eng.Eng([],'x',secs=1,tt=6,opts=''); SY,si,G2,add=e.frame(); eng.subprocess.Popen=_P; U=[w for w in U.split(',') if w]; o='cp_'+nm
assert len(set(U))==len(U)
for w in X.split(','): 
    if w: U+=[v for v in e.g[e.gi[w]] if v not in U]
open(f'lp/{o}.grp','w').write('\n'.join(' '.join(w) for w in G2)+'\n'); open(f'lp/{o}.syl','w').write(' '.join(SY)+'\n'); open(f'lp/{o}.q','w').write(f"{y} {r} {' '.join(U)}\n")
fd=open(f'lp/{nm}.ck','rb'); d=mmap.mmap(fd.fileno(),0,prot=mmap.PROT_READ); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; ad=' '.join(add); t0=time.time(); print('상자',n,'쓴·막힌 단어',len(U),flush=True)
ff=f'lp/{o}.fifo'
if not os.path.exists(ff): os.mkfifo(ff)
c=subprocess.Popen(['../r5_chk/vchk3','lp/dictV.txt',f'lp/{o}.grp',f'lp/{o}.syl',ff],stdin=open(f'lp/{o}.q'),stdout=open(f'lp/{o}.out','w'),stderr=subprocess.STDOUT)
with open(ff,'w',buffering=1<<20) as f:
    for _ in range(n):
        x,yy,rr,k=struct.unpack_from('<4i',d,p); p+=16; t=struct.unpack_from('<'+'HBB'*k,d,p); p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; z=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q
        f.write(f"{x} {si[e.S[yy]]} {rr} {k+len(add)} {' '.join(f'{t[i]},{t[i+1]},{-1 if t[i+2]==255 else t[i+2]}' for i in range(0,3*k,3))} {ad} | {' '.join(f'{z[i]},{z[i+1]}' for i in range(0,2*q,2))}\n")
print('넘김',f'{time.time()-t0:.0f}초',flush=True); c.wait(); s=open(f'lp/{o}.out',errors='replace').read(); print(s[-700:],f'{time.time()-t0:.0f}초'); print('통과' if 'ALL PROVED' in s and 'fail 0' in s and c.returncode==0 else '떨어짐')
