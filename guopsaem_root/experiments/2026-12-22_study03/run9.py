import sys, subprocess; sys.path.insert(0,'.'); a=sys.argv[1:]; sys.argv=['x']
from subs import sub; from cmp import *
def go(W,s,h,secs,PB,nodes=20000000,tag='/dev/null'):
    m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':s,'history':list(h)}); c,st=m.normalize(v,c)
    if st!=-1: return 'static '+'LW'[st]
    return subprocess.run(['./t9',str(secs),str(nodes),'16','80',tag,str(PB)],input=text(m,v,c),capture_output=True,text=True).stdout.strip().split(' | ')[0].replace('1000000000','INF')
if __name__=='__main__':
    k=int(a[0]); W=sub(k) if k else open('dict.txt').read().split(); print(k,len(W),'PB',a[2],go(W,'면',[],float(a[1]),int(a[2])),flush=True)
