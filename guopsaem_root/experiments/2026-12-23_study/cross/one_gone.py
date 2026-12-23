"""손 증명 판(첫 단어 7개)에서 단어 하나를 더 뺐을 때 hand7의 표가 그대로 통하는지, 사전의 모든 단어로 확인한다."""
import sys,io,contextlib
src=open(sys.argv[1]).read(); i,n=int(sys.argv[3]),int(sys.argv[4]); sys.argv=['h',sys.argv[2]]
ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,'hand7','exec'),ns)
bad=[]; k=0
for w in sorted(ns['W'])[i::n]:
    if w in ns['start']: continue
    k+=1; ns['memo'].clear()
    with contextlib.redirect_stdout(io.StringIO()): r=ns['A']('면',ns['start']|{w},0)
    if not r: bad.append(w)
print(k,' '.join(bad))
