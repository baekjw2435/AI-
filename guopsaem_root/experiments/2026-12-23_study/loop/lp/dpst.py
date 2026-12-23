import sys; sys.path[:0]=['lp']; from exp import *
B=board(); Sy,ix,g,A=B; gi={w:i for i,(k,L) in enumerate(g) for w in L}; F1=[w for w in W if w in A and w[0]=='면']; Y=['면'+x for x in sys.argv[1].split('+')]; u=[gi[w] for w in F1 if w not in Y]
q=subprocess.run(['./lp/dfss',str(ix['면'])],input=f'{len(Sy)} {len(g)}\n'+''.join(f"{len(k[0])} {' '.join(map(str,k[0]))} {k[1]} {len(L)}\n" for k,L in g)+f"{sys.argv[2]} {ix['면']} {len(u)} {' '.join(map(str,u))}\n",capture_output=True,text=True)
print(q.stdout.strip()); print('남은 첫 단어수·글자: 예측승(진짜 패/승) 예측패(진짜 패/승) 미정(패/승)')
for l in q.stderr.split('\n')[:int(sys.argv[3])]:
    if l: a=l.split(); print(a[0]+Sy[int(a[1])],f'승예측 {a[2]}/{a[3]} 패예측 {a[4]}/{a[5]} 미정 {a[6]}/{a[7]}',end=' ; ')
print()
