"""plain.py 이름 바탕 초 끝시각 : 길목을 하나씩 평범한 풀이(-83, 겹 0)로 짧게 훑는다. 한 갈래를 이어 써서 배운 상자가 쌓인다. 풀리면 상자를 내보내 본 계산기에 넘긴다(impk.sh). 길목 목록은 lp/이름.crits 를 그때그때 읽는다.
뉘 는 뒤로 미룬다. 본 계산기가 바뀌거나 이 갈래의 제 메모리가 2.5GB 를 넘거나 길목의 길을 모르면(새로 생긴 자리) 스스로 끝나고, plain.sh 가 다시 켠다"""
import sys,os,collections,time,subprocess; RP_=subprocess.Popen; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace('r.readline(); rng=','KL_=r.readline().split(); rng='); assert 'KL_' in s_; import signal; signal.alarm(420); exec(s_); signal.alarm(0); subprocess.Popen=RP_
A=a_[1]; SEC=float(a_[3]); END=float(a_[4]); gen=int(open(f'/proc/{KL_[1]}/stat').read().rsplit(')',1)[1].split()[1]); base=int(KL_[2]); TR_='lp/plain.try'; open(TR_,'a').close(); out=lambda *q:print(time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)),*q,flush=True)
def say(m): w.write(m+'\n'); w.flush(); return r.readline().split()
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{KL_[1]}/smaps_rollup') if l.startswith('Private_Dirty')); out('시작 갈래',KL_[1],'본',gen,'상자',base); n=ok=0
while time.time()<END and not os.path.exists('lp/plain.stop'):
    if not os.path.exists(f'/proc/{gen}'): out('본 계산기가 바뀜'); break
    m=next(int(l.split()[1])//1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
    if dirty()>2500 or m<3300: out('메모리',dirty(),m); break
    tr=collections.Counter(open(TR_).read().split()); done=set(open('lp/n2.ok').read().split()); C=[l.split()[:3] for l in open(f'lp/{A}.crits')]; busy=subprocess.run(['pgrep','-af','^python3 lp/[k]pn'],capture_output=True,text=True).stdout.split()
    Z=sorted((tr[c[0]]+(c[1]=='뉘'),c[1]=='뉘',i,int(c[0])) for i,c in enumerate(C) if c[0] not in done and c[0] not in busy)
    if not Z or Z[0][3]>=len(Y): out('모르는 자리' if Z else '할 것 없음'); break
    x=Z[0][3]; t_=SEC*2**min(3,tr[str(x)]); p=pre+[int(t) for t in path(x)]; y=int(Y[x]); want=int(R[x]); open(TR_,'a').write(f'{x}\n'); t=time.time()
    q=say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t_} 20000 100 300 0 1 0 2 0")
    if len(q)<3: out('끊김'); break
    n+=1; v=q[1]; s=''
    if v==('W' if want else 'L'):
        f=os.path.abspath(f'lp/{A}.kpnbox{x}'); z=say(f'-71 {f} {base} 1 {q[2]}'); open(f'lp/wkx.{x}','w').write(f'상자 내보내기 {f} {base} {gen} {z} {os.path.getsize(f)//1024} KB\n'); ok+=1
        for _ in range(40):
            if not os.path.exists(f'lp/{A}.add'): break
            time.sleep(2)
        s=subprocess.run(['bash','lp/impk.sh',str(x),f'lp/wkx.{x}'],capture_output=True,text=True).stdout.strip()[:30]
        if s.startswith('넘김'): open('lp/n2.ok','a').write(f'{x}\n'); open('lp/n2.imp','a').write(f'{x} {int(time.time())}\n')
        open('lp/night9.log','a').write(time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+32400))+f' {x} {Sy[y]} {want} {len(path(x))} | 훑기 {t_:.0f}초 한도 | 길목 {len(C)} | 답 {v} {time.time()-t:.0f}초  | {s[:12]}\n')
    elif v in 'WL': s='반대!!'; open('lp/night9.log','a').write(f'훑기 {x} 반대 답 {v}: 따로 확인할 것\n')
    out(x,Sy[y],want,len(path(x)),v,f'{time.time()-t:.1f}초 한도 {t_:.0f}',s,'메모리',dirty(),f'| {ok}/{n}')
w.close()
