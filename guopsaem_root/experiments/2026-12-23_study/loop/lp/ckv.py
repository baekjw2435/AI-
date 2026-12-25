"""ckv.py 이름 "길(쉼표)" 깊이 : 중간 저장(.ck)의 뿌리 증명을 펼쳐 본다. 각 자리의 증명 크기(겹친 상자는 한 번)도 적는다"""
import sys,struct; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); sys.setrecursionlimit(100000)
d=open(f'lp/{sys.argv[1]}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(n):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; B[x]=(y,r,struct.unpack_from(f'<{2*q}i',d,p)); p+=8*q
print('상자',n)
def size(x):
    s={x}; st=[x]
    while st:
        v=st.pop(); K=B[v][2]
        for z in K[1::2]:
            if z>=0 and z in B and z not in s: s.add(z); st.append(z)
    return len(s)
def show(x,dep,pre,D):
    y,r,K=B[x]; ks=[(K[i],K[i+1]) for i in range(0,len(K),2)]
    if not ks: print('  '*dep+pre+' (규칙)'); return
    if dep>=D: print('  '*dep+pre+f' .. {size(x)}'); return
    print('  '*dep+pre+f' [{e.S[y]} {"WL"[1-r] if r in (0,1) else r} {size(x)}]')
    for g,z in sorted(ks,key=lambda t:-(size(t[1]) if t[1] in B else 0)):
        w='/'.join(e.g[g]) if g>=0 else '?'
        if z in B: show(z,dep+1,w,D)
        else: print('  '*(dep+1)+w+' (잎)')
x=root
for w in [w for w in sys.argv[2].split(',') if w]:
    g=e.gi[w]; K=B[x][2]; x=[K[i+1] for i in range(0,len(K),2) if K[i]==g][0]
show(x,0,'뿌리',int(sys.argv[3]))
