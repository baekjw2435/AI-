exec(open('lp/dg2.py').read().split("C={}")[0])
import re
J=json.load(open('lp/gcx20.lj')); W=[e.gi[w] for w in os.environ['BLK'].split(',')]; bad=[]; n0=0; key={}
for l in open('lp/gcx20.llog'):
    m=re.search(r'★ 조각 (\S+) (\S+)',l)
    if m: key[m[1]]=m[2]
def rootK(fn):
    f=open(fn,'rb'); d=f.read(4+8*4096+4); m,=struct.unpack_from('<i',d,0); r=struct.unpack_from('<2i',d,4)[1]; f.seek(4+8*m); n,=struct.unpack('<i',f.read(4))
    for _ in range(n):
        x,y,rr,k=struct.unpack('<4i',f.read(16)); K=f.read(4*k); q,=struct.unpack('<i',f.read(4)); f.seek(8*q,1)
        if x==r: return struct.unpack(f'<{k}I',K)
for g in J['good'][-190:]:
    fn=f'lp/{g}.ck'
    if g not in key or not os.path.exists(fn): continue
    n0+=1; K=rootK(fn); b=[nw[k&0xffff] for k in K if (k&0xffff) in W and (k>>16&255)>0]
    if b: bad.append((g,b))
print('살핀 조각',n0,'막은 단어를 살려 쓴 조각',len(bad))
for g,b in bad: print(g,key[g].replace('면회객,객첩,첩첩,첩시꽂,꽂을땜,땜벽','..'),b)
