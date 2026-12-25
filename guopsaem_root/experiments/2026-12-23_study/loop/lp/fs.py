"""fs.py 이름 [바탕] [몇개] : 아래가 다 풀렸는데 남은 상자들을 단어로 보여 준다"""
import sys,pickle; sys.path[:0]=['.','lp','cross']; import eng,base
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); a=sys.argv[1]; bn=sys.argv[2] if len(sys.argv)>2 else 'r0b'; k=int(sys.argv[3]) if len(sys.argv)>3 else 40; B,root,par=base.load(f'lp/{bn}.ck'); S=pickle.load(open(f'lp/{a}.state','rb')); OK=S['ok']; F=S.get('fl',set())
L=[x for x in S['live'] if all(z in OK for g,z in B[x][2])]; L.sort(key=lambda x:len(base.path(par,x)))
for x in L[:k]:
    y,r,ks=B[x]; print(('우리' if r else '상대')+'@'+e.S[y],S['tr'].get(x,0),'|',' '.join(e.g[g][0] for g in base.path(par,x))[-170:],'|',' '.join(e.g[g][0]+('뒤집힘' if z in F else '') for g,z in ks)[:90] or '규칙')
