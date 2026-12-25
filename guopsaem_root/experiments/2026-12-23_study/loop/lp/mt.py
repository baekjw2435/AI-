"""mt.py 저장이름 초 깊이 "글자" "쓴 단어들(2단계 뒤)" [빌릴 상자,..] : 자리마다 작은 계단을 시도하고, 안 되면 한 수 펼쳐 다시 시도하는 나무 탐색. 우리=락을 받은 쪽(이겨야 함)"""
import sys,os,time,subprocess,threading,struct,collections,itertools; sys.path[:0]=['.','lp','cross']; import eng; from naive import acc
SV,T,DP,Y0,PH=sys.argv[1:6]; LENT=[b for b in (sys.argv[6] if len(sys.argv)>6 else '').split(',') if b]; T=float(T); DP=int(DP); K4={'럼푼','뮈쌈','늠급','벅구춤'}; bn='r0b'; TL=float(os.environ.get('TL','100')); EXE='./lp/coreZ48c'; NW=int(os.environ.get('NW','4')); t0=time.time()
P=subprocess.Popen
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; E=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=P; G=E.g; gi=E.gi; ix=E.ix
st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]; blk=[w.split('/')[0] for i in rest for w in st[i-1]]; PRE='꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')
sem=threading.Semaphore(NW); mu=threading.Lock(); ser=itertools.count(); ver=[0]; stop=[False]; LOG=open(f'lp/{SV}.tree','a')
def say(*a):
    with mu: s=f'{time.time()-t0:5.0f}초 '+' '.join(map(str,a)); LOG.write(s+'\n'); LOG.flush()
OPT="SEMI 0;LIVE 60000;"+open('lp/Zopt').read().strip().replace('SMP 1','SMP 0').replace('RACE 4','RACE 1').replace('S0 200','S0 0')+";EXPN 0;EXW 0"
def engine(world,bxs):
    with mu:
        eng.subprocess.Popen=lambda *a,**k:P(*a,**dict(k,stderr=subprocess.DEVNULL)); e=eng.Eng([],EXE,secs=100000,tt=6,opts=OPT); eng.subprocess.Popen=P
    al={gi[w] for w in blk}
    for b in bxs: al|={gi[w.split('/')[0]] for l in open(f'lp/{b}.all') for w in l.split()}
    x=sorted(al); e.p.stdin.write(f"-63 {len(x)} {' '.join(map(str,x))}\n")
    for b in bxs:
        hb=open(f'lp/{b}.ck','rb').read(); m=struct.unpack('<i',hb[:4])[0]; rt=hb[4:12]; t=f'lp/{SV}_{next(ser)}.bx'; open(t,'wb').write(struct.pack('<i',2)+rt+rt+hb[4+8*m:]); e.p.stdin.write(f"-61 {t}\n"); e.p.stdin.flush(); e.p.stdout.readline(); os.remove(t)
    e.pre=[gi[w] for w in PRE]+[gi[w] for w in world for _ in range(len(G[gi[w]]))]; return e
def ask(e,y,ph,s):
    pp=e.pre+[gi[w] for w in ph]; e.p.stdin.write(f"-60 {ix[y]} {len(pp)} {' '.join(map(str,pp))} 0 {s} 20000\n"); e.p.stdin.flush(); return e.p.stdout.readline().split()[0]
def moves(y,ph):
    c=collections.Counter([gi[w] for w in PRE+list(ph)]); return [ws[0] for g,ws in enumerate(G) if y in acc[ws[0]] and c[g]<len(ws) and ws[0] not in K4]
def probe(y,ph,s1,s2):          # 네 묶음만 막은 판: 자리와 그 다음 수들의 답
    with sem:
        e=engine(sorted(K4),[bn]+list(LENT)); a=ask(e,y,ph,s1); r={}
        if a=='?':
            for w in moves(y,ph): r[w]=ask(e,w[-1],ph+[w],s2)
        e.p.kill(); return a,r
def old(y,ph,ws,s):             # 옛 판(모두 막음)에서 이기는 수 고르기
    with sem:
        e=engine([w for w in blk if w not in ph],[bn]); r={w:ask(e,w[-1],ph+[w],s) for w in ws if w not in blk}; e.p.kill(); return r
def ladder(y,ph,T1):
    n=f'{SV}_{next(ser)}'
    with sem:
        if stop[0]: return False
        env=dict(os.environ,ORD='균탁,칭탁,핀쌈,짚홰,깃대춤,팡파짐,폄격,뿔쌈,맹꽁,탐횡,탐청,탐화광접,탁객,럼푼,뮈쌈,템빨',S0='15',CZ=EXE); t=time.time(); us=set(ph)
        P(['bash','lp/pr1.sh',n,y,','.join(ph),str(int(T1+30)),bn,','.join([bn]+list(LENT)),'LT0 10;REP 1;REP1 0.02;REP2 1;REP3 3;REPM 3'],env=env,stdout=subprocess.DEVNULL).wait(); R=None; good=False; res=0; N=0
        while time.time()-t<T1 and not stop[0]:
            time.sleep(1)
            try: s2=[l.split()[1:] for l in open(f'lp/{n}.st')]; N=len(s2); R=[s2[int(i)-1][0].split('/')[0] for i in open(f'lp/{n}.ck.rest').read().split()]; res=N-len(R)
            except Exception: R=None
            if R is not None and set(R)<=K4: good=True; break
            if time.time()-t>45 and res<3: break
            if R is not None and not os.path.exists(f'/proc/{0}') and False: break
        subprocess.run(['bash','lp/stop.sh',n])
        if good or res>=N-6 and N:
            with mu: LENT.append(n)
        else:
            for x in ('ck','ck.rest','ck.tmp','err','o','st','all','pid','bx'):
                try: os.remove(f'lp/{n}.{x}')
                except OSError: pass
        return good,res,N,f'{time.time()-t:.0f}초'+(' 남음 '+' '.join(R[:6]) if R and not good and res>=N-6 else '')
done={}
def key(y,ph): return y+' '+' '.join(sorted(ph))
def node(y,ph,mine,d):           # mine: 우리 차례. 돌려줌: 우리가 이김을 보였나
    if stop[0]: return False
    k=key(y,ph)
    if k in done and (done[k][0] or done[k][1]>=d): return done[k][0]
    tag=('우리' if mine else '상대')+'@'+y+' '+' '.join(ph); a,r=probe(y,ph,2,0.3); want='W' if mine else 'L'
    if a!='?': say('바로',a,tag); done[k]=(a==want,99); return a==want
    if mine and 'L' in r.values(): say('한 수로',tag,[w for w in r if r[w]=='L'][0]); done[k]=(True,99); return True
    if not mine and 'L' in r.values(): say('!! 상대가 이김',tag,[w for w in r if r[w]=='L']); done[k]=(False,99); return False
    q=[w for w in r if r[w]=='?']
    if not (k in done): 
        g=ladder(y,ph,TL); say('계단',g,tag,'| 남은 수',' '.join(q))
        if g and g[0]: done[k]=(True,99); return True
    if d<=0: done[k]=(False,d); return False
    if mine:
        o=old(y,ph,q,1.0); c=[w for w in q if o.get(w)=='L']+[w for w in q if w in blk]+[w for w in q if o.get(w)=='?']; say('후보',tag,c)
        for w in c[:int(os.environ.get('NC','4'))]:
            if node(w[-1],ph+[w],False,d-1): done[k]=(True,99); say('이김',tag,w); return True
        done[k]=(False,d); return False
    R={}; th=[threading.Thread(target=lambda w=w:R.__setitem__(w,node(w[-1],ph+[w],True,d-1))) for w in q]; [t.start() for t in th]; [t.join() for t in th]; v=all(R.get(w) for w in q); say('상대 수 결과',tag,{w:'이김' if R.get(w) else '모름' for w in q}); done[k]=(v,99 if v else d); return v
def clock():
    while time.time()-t0<T and not stop[0]: time.sleep(1)
    stop[0]=True
threading.Thread(target=clock,daemon=True).start(); v=node(Y0,PH.split(),os.environ.get('MINE','0')=='1',DP); say('끝',v,'빌려 줄 상자',','.join(LENT)); stop[0]=True
