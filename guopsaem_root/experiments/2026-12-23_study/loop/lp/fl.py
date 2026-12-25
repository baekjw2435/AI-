"""fl.py 이름 묶음번호 : 그 묶음을 되살리다 못 푼 자리들을 낱말로"""
import sys,re,collections; sys.path.insert(0,'lp'); import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); n,k=sys.argv[1],sys.argv[2]; buf=[]; N=int(sys.argv[3]) if len(sys.argv)>3 else 6
for l in open(f'lp/{n}.err'):
    if l.startswith('## 묶음'):
        if l.split()[2]==k: out=buf; head=l.strip()
        buf=[]
    elif l.startswith(('수없음','못품')): buf.append(l)
print(head,len(out)); C=collections.Counter()
f=lambda l: (l.split()[0],e.S[int(l.split()[1])],l.split(' :')[0].split(' ',2)[2],' '.join('/'.join(e.g[int(x)][:2]) for x in l.split(' :')[1].split()))
for l in out: C[f(l)[:2]]+=1
print(C.most_common(12))
for l in out[:N]: print(*f(l))
