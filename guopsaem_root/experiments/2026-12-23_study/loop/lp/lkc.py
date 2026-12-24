"""lkc.py 글자 묶음,.. : 틀가락이 쓰였어도 되고 늠름·늠균은 안 쓰여도 되는 상자만, '쓰여 있어야 하는 단어 수' 별로 승/패 개수. 어려운 세계(락톤이 못 이기는 곳)의 답이 어느 쪽인지 어림한다"""
import sys,os
y,libs=sys.argv[1],sys.argv[2].split(','); sys.argv=['x','zlk','1','sa_0','1','zz','lp/rsh.txt']; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
Y=B.ix[y]; H=collections.Counter(); fr=[gi[w] for w in ('늠름','늠균') if w in gi]; tn=gi['톤팡질팡']; seen=set()
for l in libs:
    a,b,c,k=pickle.load(lzma.open(f'lp/{l}.lib.xz','rb'))
    for i in range(len(a)):
        if a[i]!=Y or (b[i]&1,c[i]) in seen: continue
        seen.add((b[i]&1,c[i])); f=np.frombuffer(c[i],dtype=np.uint32); hi=f>>24; g=f&0xffff; used=set(g[(hi!=255)].tolist())
        if any(z in used for z in fr): continue
        n=int(sum(cap[int(gg)]-int(h) for gg,h in zip(g,hi) if h!=255)); H[tn in used,min(n//4*4,40),'LW'[b[i]&1]]+=1
for t in (True,False):
    print(y,'톤팡질팡 쓴 상자만' if t else '톤팡질팡과 무관'); print('  ',' '.join(f"{n}~{n+3}:승{H[t,n,'W']}/패{H[t,n,'L']}" for n in range(0,41,4)))
