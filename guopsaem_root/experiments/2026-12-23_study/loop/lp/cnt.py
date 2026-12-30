"""cnt.py 증명 글자 : 증명 안에서 상대가 그 글자를 받는 자리의 수와, 우리가 받는 글자별 통계"""
import sys,collections; sys.path[:0]=['.','lp','cross']; import base,eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
for n in sys.argv[2:]:
    B,root,par=base.load(f'lp/{n}.ck'); c=collections.Counter((e.S[y],r) for y,r,k in B.values()); print(n,'상자',len(B),'뿌리',e.S[B[root][0]],B[root][1],{k:v for k,v in c.items() if k[0]==sys.argv[1]},'많은 것',[(a+('이김' if r else '짐'),v) for (a,r),v in c.most_common(12)])
    s=[z for z in B if e.S[B[z][0]]==sys.argv[1] and B[z][1]==0 and z in par]; s.sort(key=lambda z:len(base.path(par,z)))
    for z in s[:6]: print('   ',len(base.path(par,z)),' '.join(e.g[g][0] for g in base.path(par,z)))
print('벚:',[ (len(w),w[0]) for w in e.g if w[0][0]=='벚'],'~벚:',[w for w in e.g if w[0][-1]=='벚']); print('겅:',[w[0] for w in e.g if w[0][0]=='겅'],'~겅:',[w[0] for w in e.g if w[0][-1]=='겅']); print('면:',[(w[0],len(w)) for w in e.g if w[0][0]=='면'])
