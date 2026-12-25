"""ckconv.py 이름(.ck) 글자 답 "쓴 단어" "더 막은 단어" 목록이름(.st, 모두 막음) : .ck 의 뿌리 증명을 vchk3 입력으로 바꾸고 검사한다"""
import sys,subprocess,time,struct,os; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; nm,y,r,U,X,K=sys.argv[1:7]; e=eng.Eng([],'x',secs=1,tt=6,opts=''); SY,si,G2,add=e.frame(); eng.subprocess.Popen=_P; U=[w for w in U.split(',') if w]; o='cv_'+nm
V=[w for w in X.split(',') if w]+([w for l in open(f'lp/{K}.st') for v in l.split()[1:] for w in v.split('/')] if K else []); U+=[w for w in dict.fromkeys(V) if w not in U]
open(f'lp/{o}.grp','w').write('\n'.join(' '.join(w) for w in G2)+'\n'); open(f'lp/{o}.syl','w').write(' '.join(SY)+'\n')
d=open(f'lp/{nm}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; ad=' '.join(add)
with open(f'lp/{o}.cert','w') as f:
    for _ in range(n):
        x,yy,rr,k=struct.unpack_from('<4i',d,p); p+=16; t=struct.unpack_from('<'+'HBB'*k,d,p); p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; z=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q
        f.write(f"{x} {si[e.S[yy]]} {rr} {k+len(add)} {' '.join(f'{t[i]},{t[i+1]},{-1 if t[i+2]==255 else t[i+2]}' for i in range(0,3*k,3))} {ad} | {' '.join(f'{z[i]},{z[i+1]}' for i in range(0,2*q,2))}\n")
open(f'lp/{o}.q','w').write(f"{y} {r} {' '.join(U)}\n"); t0=time.time(); print('상자',n,'쓴·막힌 단어',len(U),flush=True)
c=subprocess.run(['../r5_chk/vchk3','lp/dictV.txt',f'lp/{o}.grp',f'lp/{o}.syl',f'lp/{o}.cert'],stdin=open(f'lp/{o}.q'),capture_output=True,text=True,errors='replace'); print(c.stdout[-700:],c.stderr[-300:],f'{time.time()-t0:.0f}초')
