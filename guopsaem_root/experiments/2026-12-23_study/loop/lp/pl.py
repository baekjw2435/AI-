"""pl.py 자리작업 새이름 자리 초 : 작은 자리(EXT) 하나를 작은 판에서 새로 풀고 막은 단어를 되살린다. 다 살리면 vchk3 로 검사. 마지막 줄 OK 면 성공. 환경 BASE PRE CLS EXT HARD KST FR(처음부터 살릴 단어)"""
import sys,os,json,subprocess,time
sys.path[:0]=['.','lp','cross']; import base,eng
A,N,x,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); L='lp/'; E=dict(os.environ); X=[w for w in E.get('EXT','').split(',') if w]; t0=time.time()
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
B,root,par=base.load(L+E['BASE']+'.ck'); J=json.load(open(L+A+'.lj')); CLS=E['CLS']; pt=set(J['part'].values())
BLK=set(w for w in subprocess.run(['python3','lp/cls.py',CLS],capture_output=True,text=True,env=E).stdout.strip().split(',') if w)
pw=[e.g[g][0] for g in base.path(par,x)]+X; u=','.join(E['PRE'].split(',')[5:]+pw); y=X[-1][-1] if X else e.S[B[x][0]]
hw=[w for w in open(L+E.get('HARD','m1.left')).read().strip().replace('\n',',').split(',') if w and w not in CLS.split(',')]
env={k:v for k,v in E.items() if k not in ('STF','RESUME','CLS','BASE','PRE','FIRST','LAST','UNB','EXT','BLK')}; env.update(CZ='./lp/coreZ48c',S0='20',CHK=E.get('CHKP','16'),BLKW=','.join(sorted(BLK)),ORD=','.join(w for w in CLS.split(',') if len(w)>1)+','+','.join(hw))
env['KEEPL']=','.join(sorted(BLK)); import sel as sel_
if E.get('FR'): env['CLS']=E['FR']; env['S0']='60'
bx=','.join([g for g in J['good'] if g not in pt and os.path.exists(f'{L}{g}.ck') and os.path.getsize(f'{L}{g}.ck')<40e6][-60:]) if E.get('LEND','1')=='1' else ''
old=E.get('OLD',''); SG=E.get('SG','')
if SG:      # 단어 몇 개(SW)만 막은 같은 자리의 증명에서 출발해 그 단어들만 되살린다
    sw=[w for w in E['SW'].split(',') if w]; al=sw+sorted(BLK); fam={w:'/'.join(e.g[e.gi[w]]) for w in al}
    open(f'{L}{SG}.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(al))+'\n'); open(f'{L}{SG}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(al)))+'\n'); open(f'{L}{N}.stf','w').write('\n'.join(sw)+'\n'+' '.join(sorted(BLK))+'\n')
    [env.pop(k,None) for k in ('CHK','BLKW','ORD','CLS')]; env['STF']=f'{L}{N}.stf'; env['S0']='2'
    subprocess.run(['bash','lp/rp.sh',N,SG,y,u,str(int(T)+30),bx,'0','',f'LT0 {int(T)};CKS 0;'+E.get('X2','')],env=env,stdout=subprocess.DEVNULL)
elif old and os.path.exists(f'{L}{old}.ck') and os.path.exists(f'{L}{old}.ck.rest'):   # 앞서 덜 끝낸 계단을 이어 한다
    subprocess.run(['python3','lp/stf.py',old,'8',','.join(sorted(BLK)) or '-',f'{L}{N}.stf'],stdout=subprocess.DEVNULL); [env.pop(k,None) for k in ('CHK','BLKW','ORD','CLS')]; env['STF']=f'{L}{N}.stf'; env['S0']='20'
    subprocess.run(['bash','lp/rp.sh',N,old,y,u,str(int(T)+30),bx,'0','','LT0 45;'+E.get('X2','')],env=env,stdout=subprocess.DEVNULL)
else: subprocess.run(['bash','lp/pr1.sh',N,y,u,str(int(T)+30),E.get('KST','m1all'),bx,'LT0 15;REP 1;REP1 0.02;REP2 1;REP3 2;REPM 2;KF 150000;'+E.get('X2','')],env=env,stdout=subprocess.DEVNULL)
def rest():
    try: st=[l.split()[1:] for l in open(f'{L}{N}.st')]; return {g.split('/')[0] for i in open(f'{L}{N}.ck.rest').read().split() for g in st[int(i)-1]}
    except Exception: return None
ok=False
while time.time()-t0<T+20:
    time.sleep(1.5); r=rest()
    if r is not None and not r-BLK: ok=True; time.sleep(2); break
    if subprocess.run(['pgrep','-f',f'[l]p/ld.py {N} '],stdout=subprocess.DEVNULL).returncode: time.sleep(1); r=rest(); ok=r is not None and not r-BLK; break
subprocess.run(['bash','lp/stop.sh',N]); sel_.keep(N,BLK); q=[l.split() for l in open(f'{L}{N}.err',errors='replace') if l.startswith('## 묶음')] if os.path.exists(f'{L}{N}.err') else []; r=rest(); print('값',([z[3] for z in q if z[3] in 'WL'] or ['-'])[-1],'단계',len(q),'남은','-' if r is None else len(r-BLK),' '.join(sorted(r-BLK)[:12]) if r else '','LEFT',999 if r is None else len(r-BLK),f'{time.time()-t0:.0f}초',flush=True)
if ok:
    r=subprocess.run(['python3','lp/nbck.py',N,str(x)],env=E,capture_output=True,text=True); print(r.stdout[:120].strip(),flush=True); f=f'{L}cv_{N}.cert'; os.path.exists(f) and os.remove(f); ok=' 통과 ' in r.stdout
print('OK' if ok else 'NO')
