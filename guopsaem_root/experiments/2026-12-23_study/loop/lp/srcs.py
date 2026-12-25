"""srcs.py 증명 단어 글자(답 W/L 붙임) : 그 단어를 막아야만 서는 뿌리샘 상자의 속(자식, 조건 수)을 보인다"""
import sys,struct,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); fn,w,Y=sys.argv[1:4]; W=e.gi[w]
d=open(fn,'rb').read(); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(n):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16; cs=[struct.unpack_from('<HBB',d,p+4*i) for i in range(k)]; p+=4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q; B[x]=(y,r,cs,list(zip(K[::2],K[1::2])))
T={x:any(g==W and u<len(e.g[W]) for g,l,u in b[2]) for x,b in B.items()}; c=0; C=collections.Counter()
for x,(y,r,cs,ks) in B.items():
    if T[x] and not any(T[z] for g,z in ks if z in T):
        C[e.S[y]+'LW'[r]+str(len(ks))]+=1
        if e.S[y]+'LW'[r]==Y and c<6: c+=1; print(x,Y,'조건',len(cs),'자식',[((e.g[g][0] if g>=0 else g),e.S[B[z][0]]+'LW'[B[z][1]] if z in B else z) for g,z in ks][:12])
print(sum(C.values()),C.most_common(25))
