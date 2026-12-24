"""cntsyl.py 묶음(.gen) 글자들 [자세히 볼 글자] : 근거 없이 조건만 담은 묶음에서 글자마다 이기는/지는 상자 수를 세고, 고른 글자의 지는 상자 조건을 보여 준다"""
import sys,os,pickle,collections,struct
g,sy=sys.argv[1:3]; det=sys.argv[3] if len(sys.argv)>3 else ''
os.environ['LIB']=''; s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; sys.argv=['x','zc%d'%os.getpid(),'1','sa_0','1','zz','lp/rsh.txt']; exec(s)
a,b,c,GS=pickle.load(open(f'lp/{g}.gen','rb')); n=collections.Counter(zip(a,(x&1 for x in b)))
for x in sy:
    if x in B.ix: print(x,'W',n[B.ix[x],1],'L',n[B.ix[x],0])
def show(cs):
    o=[]
    for v in struct.unpack('<%dI'%(len(cs)//4),cs): gx,lo,hi=v&0xffff,v>>16&255,v>>24; o.append(f"{G[gx][0]}({len(G[gx])}):{lo}~{'' if hi==255 else hi}")
    return ' '.join(o)
if det:
    k=0
    for i in range(len(a)):
        if a[i]==B.ix[det[0]] and (b[i]&1)==(1 if det[1:]=='W' else 0):
            print(det,show(c[i])[:700]); k+=1
            if k>=8: break
