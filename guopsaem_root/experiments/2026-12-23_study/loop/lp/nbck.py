"""nbck.py 자리작업 이름 자리번호 : 옮긴 증명을 vchk3 로 검사"""
import sys,os,subprocess
sys.path[:0]=['.','lp','cross']; import base,eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P; L='lp/'; X=[w for w in os.environ.get('EXT','').split(',') if w]; N,x=sys.argv[1],int(sys.argv[2]); E=os.environ
B,root,par=base.load(L+E['BASE']+'.ck'); full=[e.gi[w] for w in E['PRE'].split(',')]+list(base.path(par,x))+[e.gi[w] for w in X]; c={}; uw=[]
for g in full: k=c.get(g,0); c[g]=k+1; uw.append(e.g[g][k])
rz=open(f'{L}{N}.ck.rest').read().split(); b='\n'.join(l for l in open(f'{L}{N}.st').read().split('\n') if l.split() and l.split()[0] in rz)+'\n'; open(f'{L}{N}c.st','w').write(b)
v=[l.split()[3] for l in open(L+N+'.err',errors='replace') if l.startswith('## 묶음') and l.split()[3] in 'WL'][-1]; r=subprocess.run(['python3','lp/ckconv.py',N,(X[-1][-1] if X else e.S[B[x][0]]),v,','.join(uw),'',N+'c'],capture_output=True,text=True); print(N,e.S[B[x][0]],v,'통과' if 'ALL PROVED' in r.stdout and 'fail 0' in r.stdout else '떨어짐',r.stdout.strip().replace('\n',' ')[-300:],r.stderr[-300:])
