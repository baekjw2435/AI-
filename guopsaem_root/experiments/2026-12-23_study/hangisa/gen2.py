"""gen.py 초 씨앗 파일 : 마구 둔 판을 끝에서부터 거꾸로 풀어 (음절, 쓰인 묶음, 승패)를 모은다"""
import sys,time,subprocess,json,random; sys.path.insert(0,'/home/user/AI-/.work/research/guopsaem_root/tools/anydict'); import anydict as A
D=A.Dict(A.read(['/tmp/claude-0/s/277957607726/scratchpad/hgs/in/list.txt'])); LIM,sd,fn=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; rnd=random.Random(sd); e=A.Eng(list(D.al),{k:D.H[k] for k in D.T},1); GI={w:i for i,g in enumerate(e.G) for w in g}
p=subprocess.Popen([A.build('coreW'),'1','30','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); p.stdin.write(e.inp+'-2 0.06\n'); t0=time.time(); seen=set(); o=open(fn,'w'); n=w_=games=ask=0; SY=list(D.T)
hard=[z for z in SY if z not in sys.argv[4]] if len(sys.argv)>4 else SY
while time.time()-t0<LIM:
    y=rnd.choice(SY); U=[]; us=set(); T_=rnd.randint(1,36)
    while len(U)<T_:
        m=[w for w in D.T[y] if w not in us]
        if not m: y=rnd.choice(SY); continue      # 막히면 딴 음절에서 이어 둔다 (차례 정하기 자료라 실제로 이어진 판이 아니어도 된다)
        w=rnd.choice(m); U.append(GI[w]); us.add(w); y=w[-1]
    games+=1; u=tuple(sorted(U)); k=len(u)
    for s_ in rnd.sample(hard,min(12,len(hard))):
        z=e.ix[s_]; p.stdin.write(f"{z} {k} {' '.join(map(str,u))}\n"); p.stdin.flush(); r=p.stdout.readline().split()[0]; ask+=1
        if r=='?': continue
        o.write(f"{z} {int(r=='W')} {' '.join(map(str,u))}\n"); n+=1; w_+=r=='W'
    if games%50==0: o.flush()
o.close(); print('판',games,'물음',ask,'푼 자리',n,'승',w_)
