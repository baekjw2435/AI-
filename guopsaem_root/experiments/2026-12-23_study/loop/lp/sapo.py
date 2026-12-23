import sys; sys.path[:0]=['lp','cross']; from viol import *
u=['면사포구름']; b=Bd(u); r,bad,h=b.solve(); print('름 산고리',('름' in b.live),r['름'],'지는 고리',bad,h); print('름 출구',collections.Counter((w[-1],r[w[-1]]) for w in b.ex['름']).most_common(40))
u=['면사포구름','늠름']; b=Bd(u); r,bad,h=b.solve(); print('늠름 뒤 A의 값',r['름'],'지는 고리',bad,h,'이기는 답',[w for w in b.ex['름'] if r[w[-1]]=='L']); v,vv=b.val('름',b.live-bad); print('직접',v,'닫힘',vv.get('름'))
for w in ['늠균','늠급','늠객','늠락']:
    if w in b.ex['름']:
        b3=Bd(u+[w]); r3,bd3,_=b3.solve(); z=w[-1]; print(' ',w,'뒤 B 값',r3[z],'B의 답',[x for x in b3.ex[z] if r3[x[-1]]=='L'][:6])
