"""nb.py 자리작업 새이름 자리번호 초 이웃수 : 쓴 단어가 조금만 다른 풀린 자리의 증명을 뽑아 이 자리로 옮기고 vchk3 로 검사한다. 마지막 줄이 OK 면 새이름.ck 를 빌려줘도 된다. 환경 BASE PRE CLS"""
import sys,os,json,pickle,subprocess,time,shutil
sys.path[:0]=['.','lp','cross']; import base,eng
A,N,x,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; K=int(sys.argv[5]) if len(sys.argv)>5 else 0; L='lp/'; E=dict(os.environ); PRE=E['PRE']; t0=time.time(); X=[w for w in E.get('EXT','').split(',') if w]
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); eng.subprocess.Popen=_P
B,root,par=base.load(L+E['BASE']+'.ck'); S=pickle.load(open(L+A+'.state','rb')); J=json.load(open(L+A+'.lj')); cur=open(L+A+'.cur').read().strip(); good=[g for g in J['good'] if g not in J['part'].values() and os.path.exists(f'{L}{g}.ck')]
def ms(v):
    d={}
    for g in base.path(par,v): d[g]=d.get(g,0)+1
    return d
ux=ms(x); nm=lambda v:[e.g[g][0] for g in base.path(par,v)]+X; dist=lambda a,b:sum(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b))
c=[]
for z in S['ok']:
    if z!=x and B[z][0]==B[x][0] and B[z][1]==B[x][1]:
        u=ms(z); d=dist(ux,u); d<=8 and c.append((d+0.3*sum(max(0,u[k]-ux.get(k,0)) for k in u),z))
c.sort(); ZL=[int(v) for v in E.get('ZL','').split(',') if v]; c=[(0,z) for z in ZL] or c; y=X[-1][-1] if X else e.S[B[x][0]]; blk=subprocess.run(['python3','lp/cls.py',E['CLS']],capture_output=True,text=True,env=E).stdout.strip(); fam={g.split('/')[0]:g for l in open(L+E['BASE']+'.st') for g in l.split()[1:]}; b=blk.split(','); u=','.join(PRE.split(',')[5:]+nm(x)); T0=0 if X else int(E.get('T0','60')); T,K=(str(min(int(T),int(E.get('TMAX','90')))),min(K,2)) if X else (T,K); E2={k:v for k,v in E.items() if k not in ('BASE','PRE','CLS','EXT','ZL','GL','LEND')}
import sel as sel_; E['KEEPL']=E2['KEEPL']=blk
def watch(lim):   # 첫 단계가 끝날 때까지 기다렸다가 멈추고 검사한다
    t=time.time(); q=[]
    while time.time()-t<lim+25:
        time.sleep(1.5)
        try: q=[l.split() for l in open(L+N+'.err',errors='replace') if l.startswith('## 묶음')]
        except OSError: q=[]
        if len(q)>1 or (q and time.time()-t>lim+20) or subprocess.run(['pgrep','-f',f'[l]p/ld.py {N} '],stdout=subprocess.DEVNULL).returncode: break
    try: q=[l.split() for l in open(L+N+'.err',errors='replace') if l.startswith('## 묶음')]
    except OSError: pass
    w=len(q)>1 and q[1][3]!='?'
    if w: time.sleep(4)
    subprocess.run(['bash','lp/stop.sh',N]); sel_.keep(N,b)
    if not w: print(' 못 옮김',f'{time.time()-t0:.0f}초',flush=True); return False
    r=subprocess.run(['python3','lp/nbck.py',N,str(x)],env=E,capture_output=True,text=True); print(' 옮김',q[1][3],r.stdout[:60].strip(),f'{time.time()-t0:.0f}초',flush=True); f=f'{L}cv_{N}.cert'; os.path.exists(f) and os.remove(f); return ' 통과 ' in r.stdout
def clean():
    for s_ in ('z.ck','g.ck'): os.path.exists(f'{L}{N}{s_}') and os.remove(f'{L}{N}{s_}')
LB=','.join([cur]+good[-12:])
if T0:   # 0) 이 자리의 바탕 증명을 밑그림으로, 이미 풀린 상자를 빌려 살릴 무리만 되살리기
    st=[l.split()[1:] for l in open(L+E['BASE']+'.st')]; al=[g.split('/')[0] for i in open(L+E['BASE']+'.ck.rest').read().split() for g in st[int(i)-1]]; new=[w for w in al if w not in b]
    r=subprocess.run(['python3','lp/hd2.py',N+'z',y,','.join(nm(x)),'40',E['BASE'],'S0 0'],env=dict(E,BLK=','.join(al)),capture_output=True,text=True)
    if new and "'?'" not in r.stdout and os.path.exists(f'{L}{N}z.ck'):
        open(f'{L}{N}z.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(al))+'\n'); open(f'{L}{N}z.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(al)))+'\n'); open(f'{L}{N}.stf','w').write(' '.join(new)+'\n'+' '.join(b)+'\n'); print('바탕 증명으로',flush=True)
        subprocess.run(['bash','lp/rp.sh',N,N+'z',y,u,str(T0+30),LB,'0','',f'LT0 {T0+30};CKS 0'],env=dict(E2,STF=f'{L}{N}.stf'),stdout=subprocess.DEVNULL)
        if watch(T0): clean(); print('OK'); sys.exit()
for i,(ds,z) in enumerate(c[:K]):
    uz=ms(z); print('이웃',i,'/',len(c),'차이',round(ds,1),'이 자리만',[e.g[k][0] for k in ux if ux[k]>uz.get(k,0)],'이웃만',[e.g[k][0] for k in uz if uz[k]>ux.get(k,0)],f'{time.time()-t0:.0f}초',flush=True)
    GL=E.get('GL','').split(',')
    if i<len(GL) and GL[i] and os.path.exists(f'{L}{GL[i]}.ck'):
        for s_ in ('.ck','.all'): shutil.copy(f'{L}{GL[i]}{s_}',f'{L}{N}z{s_}')
        class r: stdout='밑그림'; stderr=''
    else: r=subprocess.run(['python3','lp/hd2.py',N+'z',y,','.join(nm(z)),('4' if X else '40'),LB,'S0 0'],env=dict(E,BLK=blk),capture_output=True,text=True)
    if "'?'" in r.stdout or not os.path.exists(f'{L}{N}z.ck'): print(' 이웃 증명 못 뽑음',r.stdout.strip()[-60:],r.stderr[-100:],f'{time.time()-t0:.0f}초',flush=True); continue
    open(f'{L}{N}z.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(b))+'\n'); open(f'{L}{N}z.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(b)))+'\n')
    r=subprocess.run(['python3','lp/mv.py',N+'g',N+'z'],env=dict(E,PRE=PRE+','+','.join(nm(x))),capture_output=True,text=True)
    if 'TR=' not in r.stdout: print(' 밑그림 실패',r.stderr[-200:]); continue
    TR=r.stdout.split('TR=')[1].strip(); subprocess.run(['bash','lp/xf.sh',N,N+'g',y,u,str(int(T)+30),(cur if E.get('LEND','1')=='1' else '')],env=dict(E2,X1=TR),capture_output=True,text=True)
    if watch(int(T)): clean(); print('OK'); sys.exit()
[os.path.exists(f'{L}{N}{s_}') and os.remove(f'{L}{N}{s_}') for s_ in ('z.ck','g.ck','.ck')]; print('NO')
