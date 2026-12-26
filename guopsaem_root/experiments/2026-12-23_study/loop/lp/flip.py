"""flip.py 이름 초 계단번호.. : 단어 하나에 걸린 자리를 '473묶음 막음 - 그 단어' 판에서 처음부터 풀어 값이 뒤집히는지 본다"""
import sys,os,subprocess,json
sys.path[:0]=['.','lp','cross']; import base
A,T=sys.argv[1],sys.argv[2]; L='lp/'; PRE=os.environ['PRE']; J=json.load(open(L+A+'.lj')); inv={v:k for k,v in J['part'].items()}; B,root,par=base.load(L+os.environ['BASE']+'.ck')
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
import eng; _P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
allb=[g.split('/')[0] for l in open(L+'m1all.st') for g in l.split()[1:]]; P=[]
for a in sys.argv[3:]:
    n,w=a.split(':'); x=int(inv[A+'L'+n]); pw=[e.g[g][0] for g in base.path(par,x)]; y=e.S[B[x][0]]; own=('우리' if B[x][1] else '상대')
    b=','.join(g for g in allb if g not in w.split('+')); nm='fl'+n; P.append((n,w,own,y,nm,subprocess.Popen(['python3',L+'hd2.py',nm,y,','.join(pw),T,'','S0 0'],env=dict(os.environ,BLK=b),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
for n,w,own,y,nm,p in P: print('L'+n,own+'@'+y,'살린 것',w,'|',p.communicate()[0].strip().replace('\n',' ')[-230:])
