"""stuck.py 이름 : 따라가기에서 막힌 자리를 글자와 단어로 보여 준다"""
import sys; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); L=[]; st=[l.split()[1] for l in open(f'lp/{sys.argv[1]}.st')]; N=[]
for l in open(f'lp/{sys.argv[1]}.err',errors='replace'):
    if l.startswith('## 막힌 자리'):
        a,b=l.split(':'); a=a.split(); N.append(e.S[int(a[3])]+{'0':'L','1':'W'}.get(a[4],'?')+' '+' '.join(e.g[int(g)][0] for g in b.split()))
    if l.startswith('## 따라가기'): N=[l.strip()[3:120]]+[]; cur=N
    if l.startswith('## 묶음'):
        i=int(l.split()[2]); 
        if i and N: print(st[i-1].split('/')[0],l.split()[3],N[0]); [print('    ',x[-230:]) for x in N[1:int(sys.argv[2]) if len(sys.argv)>2 else 6]]
        N=[]
