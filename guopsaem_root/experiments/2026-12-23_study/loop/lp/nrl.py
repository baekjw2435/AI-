"""nrl.py 이름 : 긴 물음의 기록에서 글자·시간마다 성공률을 본다(길목 하나를 통째로 물었을 때의 성공률)"""
import sys,os,json,collections; sys.path[:0]=['.','lp','cross']; import hl
eng=hl.eng; eng.subprocess.Popen=hl.P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); a=json.load(open(f'lp/{sys.argv[1]}.nrb')); L=a[3]; T=[2,6,20,60]; c=collections.defaultdict(lambda:[0,0,0.0])
for f,d,dd,i,ok,s in (t[:6] for t in L): q=c[e.S[f//2]+('W' if f%2 else 'L'),T[i]]; q[0]+=1; q[1]+=ok; q[2]+=s
for t in T: print(t,'초',[(k[0],f'{v[1]}/{v[0]}') for k,v in sorted(c.items(),key=lambda t:-t[1][0]) if k[1]==t][:14])
z=[(d,ok) for f,d,dd,i,ok,s in (t[:6] for t in L) if T[i]==60]; dd=collections.defaultdict(lambda:[0,0])
for d,ok in z: dd[d*4][0]+=1; dd[d*4][1]+=ok
print('60초: 깊이별',{k:f'{v[1]}/{v[0]}' for k,v in sorted(dd.items())})
