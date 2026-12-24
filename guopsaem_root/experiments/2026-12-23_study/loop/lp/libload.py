"""libload.py 이름 1 증명서 0 - 바탕 : 증명서와 묶음(LIB)을 공유 메모리 /dev/shm/이름.lib(조건) 과 이름.kdl(근거)에 한 벌만 올린다"""
import sys
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); OFF=len(pf.Y)
def mk(p,n):
    if os.path.exists(p): os.remove(p)
    fd=os.open(p,os.O_RDWR|os.O_CREAT,0o600); os.ftruncate(fd,n); m=mmap.mmap(fd,0); os.close(fd); return m
m=mk(f'/dev/shm/{nm}.lib',LCAP+64); k=mk(f'/dev/shm/{nm}.kdl',1<<31); o=64; b=[]; q=8; z=[]
def fl():
    global o,b,q,z
    d=b''.join(b); m[o:o+len(d)]=d; o+=len(d); d=b''.join(z); k[q:q+len(d)]=d; q+=len(d); b=[]; z=[]
BAD=set(map(int,open(ev('FIX')).read().split())) if ev('FIX') else None
for i,c in enumerate(pf.CS):
    b.append(struct.pack('<3I',i,pf.Y[i]|(pf.R[i]|LEAF(pf.KD[i])|(255<<4 if BAD is not None and i not in BAD else 0))<<16,len(c)//4)); b.append(c)
    if len(b)>20000: fl()
for i,c in enumerate(Lib.CS):
    b.append(struct.pack('<3I',OFF+i,Lib.Y[i]|(Lib.R[i]|LEAF(Lib.KD[i]))<<16,len(c)//4)); b.append(c); t=Lib.KD.a[i]; z.append(struct.pack('<I',len(t)//4)); z.append(t)
    if len(b)>20000: fl()
fl(); k[0:8]=struct.pack('<Q',q); m[0:8]=struct.pack('<Q',(o-64)//4); P('올림',OFF,len(Lib.Y),o>>20,'MB',q>>20,'MB')
