"""nyleaf.py 이름 바탕 초 끝시각 : 뉘 길목마다 '이 자리 하나만 그 답이면 끝나는' 잎(one.py 가 lp/이름.one 에 적은 것)을 초만큼씩 훑는다. 바라던 답이면 주인 뉘를 곧바로 묻고, 풀리면 상자를 본 계산기에 넘긴다.
반대 답이면 그 잎은 버린다(lp/nyleaf.no). 고르는 순서: (적게 훑은 것, 그 글자가 바라던 답으로 풀린 비율이 높은 것)"""
import sys,os,collections,time,subprocess; RP_=subprocess.Popen; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace('r.readline(); rng=','KL_=r.readline().split(); rng='); assert 'KL_' in s_; import signal; signal.alarm(420); exec(s_); signal.alarm(0); subprocess.Popen=RP_
A=a_[1]; SEC=float(a_[3]); END=float(a_[4]); gen=int(open(f'/proc/{KL_[1]}/stat').read().rsplit(')',1)[1].split()[1]); base=int(KL_[2]); TR_='lp/nyleaf.try'; open(TR_,'a').close(); out=lambda *q:print(time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)),*q,flush=True)
def say(m): w.write(m+'\n'); w.flush(); return r.readline().split()
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{KL_[1]}/smaps_rollup') if l.startswith('Private_Dirty')); out('시작 갈래',KL_[1],'본',gen,'상자',base); n=ok=0

import json,random; ID_=a_[5] if len(a_)>5 else '1'; open('lp/nyleaf.ch','a').close(); rd_=random.Random(int(time.time())); wi=collections.Counter(); al=collections.Counter(); op=collections.Counter(); [open(f,'a').close() for f in ('lp/nyleaf.no','lp/nyleaf.st','lp/nyleaf.pn')]
for l in open('lp/nyleaf.st'):
    q=l.split(); al[q[0]]+=1; wi[q[0]]+=q[1]=='1'; op[q[0]]+=q[1]=='-1'
def give(x,key,tag,t0):
    f=os.path.abspath(f'lp/{A}.kpnbox{x}'); z=say(f'-71 {f} {base} 1 {key}'); open(f'lp/wkx.{x}','w').write(f'상자 내보내기 {f} {base} {gen} {z} {os.path.getsize(f)//1024} KB\n')
    for _ in range(40):
        if not os.path.exists(f'lp/{A}.add'): break
        time.sleep(2)
    return subprocess.run(['bash','lp/impk.sh',str(x),f'lp/wkx.{x}'],capture_output=True,text=True).stdout.strip()[:12]
BF=[]; bt=time.time()
def flush(force=False):      # 모아 둔 잎(답이 난 것)을 잎마다 상자 파일로 내보내 한 번에 넘긴다
    global BF,bt
    if not BF or not (force or len(BF)>=12 or time.time()-bt>240): return
    if not os.path.exists(f'/proc/{gen}'): BF=[]; return
    for _ in range(30):
        if not os.path.exists(f'lp/{A}.add'): break
        time.sleep(1)
    else: return
    l=[]
    for x,key,r9 in BF:
        f=os.path.abspath(f'lp/{A}.nybox/kpnbox{x}'); say(f'-71 {f} {base} 1 {key}')
        if r9>0 or os.path.getsize(f)<1000000: l.append(f'{f} {base}')      # 반대 답은 작은 것만 넘긴다(큰 것은 본 계산기의 메모리만 쓴다)
    if not l: BF=[]; bt=time.time(); return
    open(f'lp/{A}.add.n','w').write('\n'.join(l)+'\n'); os.replace(f'lp/{A}.add.n',f'lp/{A}.add'); out('잎 넘김',len(l),'KB',sum(os.path.getsize(q.split()[0]) for q in l)//1024); BF=[]; bt=time.time()
os.makedirs(f'lp/{A}.nybox',exist_ok=True)
ask=lambda y,want,p,t:say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t} 20000 100 300 0 1 0 2 0")
while time.time()<END and not os.path.exists('lp/nyleaf.stop'):
    if not os.path.exists(f'/proc/{gen}'): out('본 계산기가 바뀜'); break
    m=next(int(l.split()[1])//1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
    if dirty()>1500 or m<3800: flush(True); out('메모리',dirty(),m); break
    flush(); tr=collections.Counter(open(TR_).read().split()); done=set(open('lp/n2.ok').read().split())|set(open('lp/nyleaf.no').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; Z=[]; oc=collections.Counter(); PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}
    LF=[json.loads(l) for l in open(f'lp/{A}.one')]
    for d in LF:
        for c,*_ in d[5]: oc[c]+=tr[str(d[0])]
    PR={}; cn=collections.Counter((q[0],q[2]) for d in LF for q in d[5] if str(d[0]) not in done)      # 예상: 이웃 표(nyknn.py)가 준 '락에서 이길 말'의 몫 / 그 말 밑의 잎 수, 가까운 이웃이 있는 뉘일수록 크게
    for l in open(f'lp/{A}.nypr'): q=l.split(); PR[int(q[0])]=(int(q[1]),dict((z.split(':')[0],float(z.split(':')[1])) for z in q[2:]))
    CW=collections.Counter(); CF=collections.Counter()      # 길(뉘부터 잎까지 지나는 글자)마다 바라던 답이 나온 수, 안 나온 데 든 초
    for l in open('lp/nyleaf.ch'):
        q=l.split(); CW[q[0]]+=q[1]=='1'; CF[q[0]]+=float(q[2]) if q[1]!='1' else 0
    bs=set().union(*[open(f).read().split() for f in __import__('glob').glob('lp/nyleaf.busy*') if not f.endswith('busy'+ID_)])
    for d in LF:
        x=str(d[0]); o_=[q for q in d[5] if str(q[0]) in cr and str(q[0]) not in done]
        if x in done or x in bs or not o_: continue
        pr=sum((PR.get(q[0],(30,{}))[1].get(q[2],0.004)+0.004)/cn[q[0],q[2]]*2**(-(PR.get(q[0],(30,{}))[0]-8)/5) for q in o_); pn_=PN.get(x); pr*=1 if not pn_ else max(0.03,min(8,((int(pn_[2])+1)/(int(pn_[1])+1))**1.0))*max(0.3,min(3,(2500/(int(pn_[1])+1))**0.5));      # 가까움: 바라던 답까지와 반대 답까지의 비
        cw=max((CW[q[3]],q[3]) for q in o_); pr*=(1+10*cw[0])/(1+CF[cw[1]]/120); k_=tr[x]; sp=SEC*(1,4,8,16,32)[min(4,k_)]
        Z.append((sp/pr,rd_.random(),sp,0,d,o_))
    if not Z: out('할 것 없음'); break
    zz=min(Z,key=lambda q:q[:4]); d,o_=zz[4:]; open('lp/nyleaf.busy'+ID_,'w').write(str(d[0])); x,y,R_,want,pt=d[:5]; t_=zz[2]; open(TR_,'a').write(f'{x}\n'); t=time.time(); q=ask(y,want,pre+pt,t_)
    if len(q)<3: out('끊김'); break
    n+=1; v=q[1]; s=''; i_=q.index('P') if 'P' in q else -1; near=(int(q[i_+1+(not want)]),int(q[i_+1+bool(want)])) if i_>0 and v=='?' else None
    if near: open('lp/nyleaf.pn','a').write(f'{x} {near[0]} {near[1]} {t_:.0f}\n'); s=f'가까움 {near[0]}:{near[1]}'
    k=Sy[y]+str(want); al[k]+=1; r_=0
    if v==('W' if want else 'L'):
        r_=1; wi[k]+=1; BF.append((x,q[2],1))
        for c,pc,*_ in o_:
            tt=time.time(); q=ask(Sy.index('뉘'),1,pre+pc,30.); s+=f' 주인 {c} {q[1]} {time.time()-tt:.1f}초'
            if q[1]=='W':
                z=give(c,q[2],'뉘',t); s+=' '+z; ok+=1
                if z.startswith('넘김'): open('lp/n2.ok','a').write(f'{c}\n'); open('lp/n2.imp','a').write(f'{c} {int(time.time())}\n')
                open('lp/night9.log','a').write(time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+32400))+f' {c} 뉘 1 {len(pc)} | 잎 훑기 {x} {Sy[y]} | 길목 {len(cr)} | 답 W {time.time()-t:.0f}초  | {z}\n')
            elif q[1]=='L': open('lp/night9.log','a').write(f'잎 훑기: 뉘 {c} 반대 답 L: 따로 확인할 것\n')
    elif v in 'WL': r_=-1; op[k]+=1; BF.append((x,q[2],-1)); open('lp/nyleaf.no','a').write(f'{x}\n'); s='반대'
    open('lp/nyleaf.ch','a').write(f'{o_[0][3]} {r_} {time.time()-t:.1f}\n')
    open('lp/nyleaf.st','a').write(f'{k} {r_}\n'); out(x,Sy[y],want,len(pt),'/'.join(f'{q[0]}:{q[3]}' for q in o_),v,f'{time.time()-t:.1f}초 한도 {t_:.0f}',s,'메모리',dirty(),f'| 뉘 {ok} 바란 답 {sum(wi.values())} 반대 {sum(op.values())} / {sum(al.values())}')
flush(True); w.close()
