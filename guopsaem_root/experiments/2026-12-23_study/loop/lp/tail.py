"""tail.py 묶음 시작번호 새묶음 : 시작번호 뒤에 더해진 상자와 그 근거만 뽑는다"""
import sys,pickle,lzma,struct
f,n0,o=sys.argv[1:4]; Y,R,CS,KD=pickle.load(lzma.open(f'lp/{f}.lib.xz')); keep=bytearray(len(Y)); st=list(range(int(n0),len(Y)))
for i in st: keep[i]=1
while st:
    k=KD[st.pop()]; k=struct.unpack('<%dI'%(len(k)//4),k) if isinstance(k,bytes) else k
    for x in k[1::2]:
        if not keep[x]: keep[x]=1; st.append(x)
I=[i for i in range(len(Y)) if keep[i]]; ix={i:n for n,i in enumerate(I)}; K=[]
for i in I:
    k=KD[i]; k=struct.unpack('<%dI'%(len(k)//4),k) if isinstance(k,bytes) else k; K.append(struct.pack('<%dI'%len(k),*[ix[v] if z&1 else v for z,v in enumerate(k)]))
with lzma.open(f'lp/{o}.lib.xz','wb',preset=0) as h: pickle.dump(([Y[i] for i in I],[R[i] for i in I],[CS[i] for i in I],K),h,4)
print(len(Y),'→',len(I))
