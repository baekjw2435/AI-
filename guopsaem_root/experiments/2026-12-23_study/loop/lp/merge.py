"""merge.py 새이름 이름.. : 여러 상자 파일을 같은 상자는 하나로 합쳐 한 파일로 만든다"""
import sys,struct,os
out=sys.argv[1]; H={}; rec=[]; roots=set()
for b in sys.argv[2:]:
    if not os.path.exists(f'lp/{b}.ck'): continue
    d=open(f'lp/{b}.ck','rb').read(); m=struct.unpack_from('<i',d,0)[0]; R=struct.unpack_from(f'<{2*m}i',d,4)[1::2]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; mp={}
    for _ in range(n):
        x,y,r,k=struct.unpack_from('<4i',d,p); key=d[p+4:p+16+4*k]; p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; K=struct.unpack_from(f'<{2*q}i',d,p); p+=8*q
        h=H.get(key)
        if h is None:
            K=list(K)
            for i in range(0,len(K),2):
                if K[i]>=0: K[i+1]=mp[K[i+1]]
            h=len(rec); H[key]=h; rec.append((key,K))
        mp[x]=h
    roots|={mp[x] for x in R if x in mp}
R=sorted(roots)
with open(f'lp/{out}.ck.tmp','wb') as f:
    f.write(struct.pack('<i',len(R))); [f.write(struct.pack('<2i',i,x)) for i,x in enumerate(R)]; f.write(struct.pack('<i',len(rec)))
    for i,(key,K) in enumerate(rec): f.write(struct.pack('<i',i)+key+struct.pack(f'<{len(K)+1}i',len(K)//2,*K))
    f.write(struct.pack('<i',0x5A5A))
os.replace(f'lp/{out}.ck.tmp',f'lp/{out}.ck'); W=set()
for b in sys.argv[2:]: W|={l.strip() for l in open(f'lp/{b}.all') if l.strip()}
W={w for l in W for w in l.split()}; open(f'lp/{out}.all','w').write('\n'.join(sorted(W))); print(out,'뿌리',len(R),'상자',len(rec),os.path.getsize(f'lp/{out}.ck')//1000000,'MB')
