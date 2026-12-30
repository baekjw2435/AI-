"""dpc.py 증명 단어,.. : 그 단어가 '없다'는 조건에 기대는 상자의 수와, 상대가 그 단어를 낼 수 있는 상자의 수(numpy)"""
import sys,mmap,struct; import numpy as np; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); from naive import acc
fh=open(f'lp/{sys.argv[1]}.ck','rb'); d=mmap.mmap(fh.fileno(),0,prot=mmap.PROT_READ); m=struct.unpack_from('<i',d,0)[0]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; W=[(w,e.gi[w],{e.ix[s] for s in acc[w] if s in e.ix}) for w in sys.argv[2].split(',')]; c={w:[0,0,0] for w,_,_ in W}; tot=0; U=struct.Struct('<4i')
for _ in range(n):
    x,y,r,k=U.unpack_from(d,p); a=np.frombuffer(d,dtype='<u4',count=k,offset=p+16); p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4+8*q; tot+=k; g=a&0xffff; h=a>>24
    z=g[h==0]
    for w,i,s in W:
        if i in z: c[w][0]+=1
        if y in s: c[w][1+r]+=1
print(sys.argv[1],'상자',n,'조건 평균',tot//n,{w:f'없다에 기댐 {a}, 상대가 받음 {b}, 우리가 받음 {c_}' for w,(a,b,c_) in c.items()})
