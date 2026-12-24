"""shortb.py 묶음(.gen) 글자답.. [수] : 고른 글자·답의 상자 가운데 조건이 가장 적은 것들을 보여 준다"""
import sys,os,pickle,struct
gg,kk=sys.argv[1],int(sys.argv[-1]); TT=sys.argv[2:-1]
os.environ['LIB']=''; s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; sys.argv=['x','zc%d'%os.getpid(),'1','sa_0','1','zz','lp/rsh.txt']; exec(s)
a,b,c,GS=pickle.load(open(f'lp/{gg}.gen','rb'))
def show(cs):
    o=[]
    for v in struct.unpack('<%dI'%(len(cs)//4),cs): gx,lo,hi=v&0xffff,v>>16&255,v>>24; o.append(f"{G[gx][0]}({len(G[gx])}):{lo}~{'' if hi==255 else hi}")
    return ' '.join(o)
for t in TT:
    I=sorted((len(c[i]),i) for i in range(len(a)) if a[i]==B.ix[t[0]] and (b[i]&1)==(t[1]=='W'))
    print('##',t,len(I),'조건 수 분포',[n//4 for n,_ in I[::max(1,len(I)//10)]])
    for n,i in I[:kk]: print('  ',n//4,show(c[i])[:600])
