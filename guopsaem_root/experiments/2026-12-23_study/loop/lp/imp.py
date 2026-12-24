"""imp.py 묶음 [시작번호] : 묶음의 상자마다 '근거 상자의 조건이 이 상자의 조건에서 따라 나오는가'를 본다(어긋난 상자를 찾는다)"""
import sys,lzma,pickle,struct,collections
def bad(y,r,c,k,cap,lim=12):
    n=0; o=[]; f=[None]*len(y)
    def D(i):
        if f[i] is None: a=struct.unpack('<%dI'%(len(c[i])//4),c[i]); f[i]={x&0xffff:(x>>16&255,x>>24) for x in a}
        return f[i]
    for i in range(len(y)):
        d=D(i); t=k[i]; t=struct.unpack('<%dI'%(len(t)//4),t) if isinstance(t,bytes) else t
        for z in range(0,len(t),2):
            g,j=t[z],t[z+1]; e=D(j)
            for x,(lo,hi) in e.items():
                l,h=d.get(x,(0,255)); h=cap[x] if h==255 else h
                if x==g:
                    if r[i] and l<1: l=-9 # 이기는 수는 그 단어가 꼭 남아 있어야 한다
                    else: l=max(l,1)-1
                    h-=1
                if l<lo or (hi!=255 and h>hi):
                    n+=1; o.append((i,g,j,x,(l,h),(lo,hi))); break
    return n,o
if __name__=='__main__':
    G=[l.split() for l in open('lp/xt_6.grp')]; cap=[len(g) for g in G]; SL=open('lp/SL.txt').read().split()
    y,r,c,k=pickle.load(lzma.open(f'lp/{sys.argv[1]}.lib.xz','rb')); n,o=bad(y,r,c,k,cap)
    print(sys.argv[1],len(y),'어긋남',n)
    for i,g,j,x,a,b in o[:8]: print('  ',i,SL[y[i]],'LW'[r[i]],'→',G[g][0],j,SL[y[j]],'LW'[r[j]],'조건',G[x][0],a,'근거는',b)
