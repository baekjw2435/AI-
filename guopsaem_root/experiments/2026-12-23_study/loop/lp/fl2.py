"""fl2.py 이름 [N] : 못품/계획느림 자리를 낱말로"""
import sys; sys.path.insert(0,'lp'); import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0
e=eng.Eng([],'x',secs=1,tt=6,opts='')
for l in [l for l in open(f'lp/{sys.argv[1]}.err') if l.startswith('못품') or l.startswith('수없음')][-int(sys.argv[2]) if len(sys.argv)>2 else -8:]:
    a,b=l.split(':'); t=a.split(); print(t[0],e.S[int(t[1])],' '.join(t[2:]),':',' '.join('/'.join(e.g[int(x)][:2]) for x in b.split()))
