"""pv.py 이름 [깊이] : 증명(.ck)의 뿌리에서 이기는 쪽 수와 지는 쪽의 가장 긴(상자 많은) 버팀을 따라 내려간 한 줄"""
import sys,struct; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); d=open(f'lp/{sys.argv[1]}.ck','rb').read(); D=int(sys.argv[2]) if len(sys.argv)>2 else 8
m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(n):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q; B[x]=(y,r,[(g,z) for g,z in zip(K[::2],K[1::2]) if g>=0 and z in B or g>=0])
sz={}
def size(x):
    seen={x}; st=[x]
    while st:
        v=st.pop()
        for g,z in B[v][2]:
            if z in B and z not in seen: seen.add(z); st.append(z)
        if len(seen)>20000: return 20000
    return len(seen)
x=root; print('상자',n)
for i in range(D):
    y,r,ks=B[x]; ks=[(size(z),g,z) for g,z in ks if z in B]; ks.sort(reverse=True)
    print(e.S[y]+'LW'[r],' '.join(f'{e.g[g][0]}({s})' for s,g,z in ks[:14]) or '(규칙)')
    if not ks: break
    x=ks[0][2]
