"""base.py : 증명(.ck) 읽기, 뿌리에서 가는 길, 아래 크기(상한 있음)"""
import struct,collections
def load(fn):
    d=open(fn,'rb').read(); m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
    for _ in range(n):
        x,y,r,k=struct.unpack_from('<4i',d,p); p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q; B[x]=(y,r,[(g,z) for g,z in zip(K[::2],K[1::2]) if g>=0])
    for x,(y,r,k) in B.items(): k[:]=[(g,z) for g,z in k if z in B]
    par={root:None}; q=collections.deque([root])
    while q:
        v=q.popleft()
        for g,z in B[v][2]:
            if z not in par: par[z]=(v,g); q.append(z)
    return B,root,par
def size(B,x,cap=10**9):
    s={x}; st=[x]
    while st:
        for g,z in B[st.pop()][2]:
            if z not in s: s.add(z); st.append(z)
        if len(s)>=cap: return cap
    return len(s)
def path(par,x):
    r=[]
    while par[x]: x,g=par[x]; r.append(g)
    return r[::-1]
