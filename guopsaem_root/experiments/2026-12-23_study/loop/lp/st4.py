"""st4.py 자리작업 새이름 자리 이웃자리 초 [차례(쉼표)] : 이웃 자리(이 자리보다 몇 단어를 더 쓴 풀린 자리)의 증명에서 출발한다.
더 쓴 단어들을 '막은 단어'로 보면 이웃의 증명이 이 자리에 그대로 맞는다. 그 단어들을 하나씩 되살린다. 다 살리면 vchk3 로 검사하고 마지막 줄이 OK. 환경 BASE PRE CLS EXT"""
import sys,os,json,subprocess,time,collections
sys.path[:0]=['.','lp','cross']; import base,eng,sel as sel_
A,N,x,z,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); L='lp/'; E=dict(os.environ); X=[w for w in E.get('EXT','').split(',') if w]; t0=time.time()
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
B,root,par=base.load(L+E['BASE']+'.ck'); J=json.load(open(L+A+'.lj')); cur=open(L+A+'.cur').read().strip()
C=collections.Counter; px,pz=C(base.path(par,x)),C(base.path(par,z)); D=list((pz-px).elements()); assert not px-pz,'이웃이 이 자리의 단어를 다 쓰지 않음'
used=C(e.gi[w] for w in E['PRE'].split(','))+px+C(e.gi[w] for w in X)
for g in D: assert len(e.g[g])-used[g]==1,('한 단어만 남은 묶음이 아님',e.g[g])
nm=lambda v:[e.g[g][0] for g in base.path(par,v)]+X; y=X[-1][-1] if X else e.S[B[x][0]]
b=subprocess.run(['python3','lp/cls.py',E['CLS']],capture_output=True,text=True,env=E).stdout.strip().split(',')
od=[g for g in base.path(par,z) if g in D][::-1]   # 길의 뒤쪽 단어부터
if len(sys.argv)>6: od=[e.gi[w] for w in sys.argv[6].split(',')]; assert sorted(od)==sorted(D)
LB=','.join([cur]+[g for g in sel_.sel(A,J,1000e6)]); f=lambda g:'/'.join(e.g[g])
SG=E.get('SG','')
if not SG:
    r=subprocess.run(['python3','lp/hd2.py',N+'z',y,','.join(nm(z)),'60',LB,'S0 0'],env=dict(E,BLK=','.join(b)),capture_output=True,text=True)
    if "'?'" in r.stdout or not os.path.exists(f'{L}{N}z.ck'): print('이웃 증명 못 뽑음',r.stdout[-200:],r.stderr[-200:]); print('NO'); sys.exit()
    SG=N+'z'
print('이웃 증명',f'{os.path.getsize(L+SG+".ck")/1e6:.0f}MB',f'{time.time()-t0:.0f}초','되살릴 차례',[e.g[g][0] for g in od],flush=True)
ON=E.get('ONLY','').split(',') if E.get('ONLY') else []; od=[g for g in od if e.g[g][0] in ON] if ON else od; al=od+[e.gi[w] for w in b]
open(f'{L}{SG}.st','w').write('\n'.join(f'{i+1} {f(g)}' for i,g in enumerate(al))+'\n'); open(f'{L}{SG}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(al)))+'\n'); open(f'{L}{N}.stf','w').write('\n'.join(e.g[g][0] for g in od)+'\n'+' '.join(b)+'\n')
env={k:v for k,v in E.items() if k not in ('STF','RESUME','CLS','BASE','PRE','FIRST','LAST','UNB','EXT','BLK','CHK','BLKW','ORD')}; env.update(CZ='./lp/coreZ48c',KEEPL=','.join(b),STF=f'{L}{N}.stf',S0='2')
u=','.join(E['PRE'].split(',')[5:]+nm(x)); LT=E.get('LT',str(int(T)))
subprocess.run(['bash','lp/rp.sh',N,SG,y,u,str(int(T)+30),LB,'0','',f'LT0 {LT};CKS 0;'+E.get('X2','LV1 12000000')],env=env,stdout=subprocess.DEVNULL)
B_=set(b)
def rest():
    try: st=[l.split()[1:] for l in open(f'{L}{N}.st')]; return {g.split('/')[0] for i in open(f'{L}{N}.ck.rest').read().split() for g in st[int(i)-1]}
    except Exception: return None
ok=False; seen=0
while time.time()-t0<T+90:
    time.sleep(1.5); r=rest(); q=[l.strip() for l in open(f'{L}{N}.err',errors='replace') if l.startswith('## 묶음')] if os.path.exists(f'{L}{N}.err') else []
    for l in q[seen:]: print(f'{time.time()-t0:.0f}초',l[:160],flush=True)
    seen=len(q)
    if r is not None and not r-B_: ok=True; time.sleep(2); break
    if subprocess.run(['pgrep','-f',f'[l]p/ld.py {N} '],stdout=subprocess.DEVNULL).returncode: time.sleep(1); r=rest(); ok=r is not None and not r-B_; break
subprocess.run(['bash','lp/stop.sh',N]); sel_.keep(N,b); r=rest(); print('남은','-' if r is None else ' '.join(sorted(r-B_)),f'{time.time()-t0:.0f}초',flush=True)
if ok:
    r=subprocess.run(['python3','lp/nbck.py',N,str(x)],env=E,capture_output=True,text=True); print(r.stdout[:200].strip(),flush=True); f_=f'{L}cv_{N}.cert'; os.path.exists(f_) and os.remove(f_); ok=' 통과 ' in r.stdout
print('OK' if ok else 'NO')
