import os,sys,subprocess,collections; sys.path[:0]=['.','lp','cross']; import eng,hl
eng.subprocess.Popen,PP=hl.P0,eng.subprocess.Popen; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=PP
F,ys,ws=sys.argv[1:4]; W=ws.split(','); r=subprocess.run(['lp/scan',F,*[str(e.ix[y]) for y in ys if y in e.ix],'--',*[str(e.gi[w]) for w in W]],capture_output=True,text=True).stdout.splitlines()
c=collections.Counter()
for l in r:
    if l[0]=='B': print(l[:1500]); continue
    y,s,p,n,k=l.split(); c[y,s]+=1
    if c[y,s]<=int(os.environ.get('TOP','7')): print(e.S[int(y)],'LW'[int(s)],n,'조건',k,' '.join(w+{'-':'·','0':'없음','1':'있음','?':'?'}[q] for w,q in zip(W,p) if q!='-'))
