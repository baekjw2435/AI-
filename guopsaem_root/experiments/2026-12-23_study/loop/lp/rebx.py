"""rebx.py 옛.ck 새.ck "죽은 단어" "쓴 단어" [막은 목록] : reb(C++)을 부르고 안 맞는 조건을 단어로 보여 준다"""
import sys,subprocess,re; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
R=subprocess.run; eng.subprocess.Popen,Pp=P0,eng.subprocess.Popen; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=Pp
open('lp/meta.txt','w').write(f"{len(e.S)} {len(e.g)}\n"+'\n'.join(f"{e.ix[ws[0][-1]]} {len(ws)} "+(lambda s:f"{len(s)} {' '.join(map(str,s))}")([e.ix[x] for x in acc[ws[0]] if x in e.ix]) for ws in e.g)+'\n')
ls=lambda t:[w for w in t.split(',') if w]; D=sorted({e.gi[w] for w in ls(sys.argv[3]) if w in e.gi}); a=[len(ws) for ws in e.g]
for w in ls(sys.argv[4]):
    if w in e.gi: a[e.gi[w]]-=1
X=[e.gi[w] for w in ls(sys.argv[6])] if len(sys.argv)>6 else []
F=[e.gi[w] for w in ls(sys.argv[7])] if len(sys.argv)>7 else []
if len(sys.argv)>5 and sys.argv[5]:
    for l in open(f'lp/{sys.argv[5]}.st'):
        for w in l.split()[1:]:
            w=w.split('/')[0]
            if w in e.gi: a[e.gi[w]]=0
for g in D: a[g]=0
a=[max(0,x) for x in a]; o=R(['lp/reb','lp/meta.txt',sys.argv[1],sys.argv[2]],input=f"{len(D)} {' '.join(map(str,D))}\n{' '.join(map(str,a))}\n{len(X)} {' '.join(map(str,X))}\n{len(F)} {' '.join(map(str,F))}\n",capture_output=True,text=True).stdout
o=re.sub(r'@(\d+)=',lambda m:e.S[int(m[1])]+'=',o)
print(re.sub(r' (\d+):(\d+)\[',lambda m:' '+'/'.join(e.g[int(m[1])])+f' {m[2]}개[',o),end='')
