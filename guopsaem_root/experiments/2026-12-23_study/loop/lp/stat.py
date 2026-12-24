"""stat.py 묶음,.. [바탕 증명] : 묶음마다 글자별 이기는/지는 상자 수를 세어, 한쪽으로 쏠린 글자를 보여 준다"""
import sys,os,pickle,collections,lzma
libs=sys.argv[1].split(','); base,cert=sys.argv[2:4]; os.environ['LIB']=''; s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; sys.argv=['x','zs%d'%os.getpid(),'1',cert,'1','zz',base]; exec(s)
n=collections.Counter()
for f in libs:
    if os.path.exists(f'lp/{f}.lib.xz'): y,r,c,k=pickle.load(lzma.open(f'lp/{f}.lib.xz','rb')); n.update((SL[a],b&1) for a,b in zip(y,r)); print(f,len(y))
    else: print(f,'없음')
A=sorted({a for a,_ in n},key=lambda a:-(n[a,0]+n[a,1]))
print('늘 W',' '.join(f"{a}{n[a,1]}/{n[a,0]}" for a in A if n[a,0]*50<=n[a,1])); print('늘 L',' '.join(f"{a}{n[a,1]}/{n[a,0]}" for a in A if n[a,1]*50<=n[a,0])); print('섞임',' '.join(f"{a}{n[a,1]}/{n[a,0]}" for a in A if n[a,0]*50>n[a,1] and n[a,1]*50>n[a,0]))
