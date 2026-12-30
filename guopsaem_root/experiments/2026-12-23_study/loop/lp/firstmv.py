import os,sys,subprocess; sys.path[:0]=['.','lp','cross']; import eng,hl
eng.subprocess.Popen,PP=hl.P0,eng.subprocess.Popen; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=PP
for y in sys.argv[2]:
    r=[l.split() for l in subprocess.run(['lp/firstmv',sys.argv[1],str(e.ix[y])],capture_output=True,text=True).stdout.splitlines()]; print('■',y,'지는 상자',r[0][1],'이기는 첫 수:',' '.join(f"{e.g[int(g)][0] if int(g)>=0 else '바로'}:{n}(조건 평균 {k}, 최소 {m})" for g,n,k,m in sorted(r[1:],key=lambda q:-int(q[1]))[:14]))
