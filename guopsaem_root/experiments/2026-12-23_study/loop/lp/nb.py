"""nb.py 자리작업 새이름 자리번호 초 이웃수 : 쓴 단어가 조금만 다른 풀린 자리의 증명을 뽑아 이 자리로 옮기고 vchk3 로 검사한다. 마지막 줄이 OK 면 새이름.ck 를 빌려줘도 된다. 환경 BASE PRE CLS"""
import sys,os,json,pickle,subprocess,time
sys.path[:0]=['.','lp','cross']; import base,eng
A,N,x,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; K=int(sys.argv[5]) if len(sys.argv)>5 else 0; L='lp/'; E=dict(os.environ); PRE=E['PRE']; t0=time.time()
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
ux=ms(x); nm=lambda v:[e.g[g][0] for g in base.path(par,v)]; dist=lambda a,b:sum(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b))
c=[]
for z in S['ok']:
    if z!=x and B[z][0]==B[x][0] and B[z][1]==B[x][1]:
        u=ms(z); d=dist(ux,u); d<=8 and c.append((d+0.3*sum(max(0,u[k]-ux.get(k,0)) for k in u),z))
c.sort(); y=e.S[B[x][0]]; blk=subprocess.run(['python3','lp/cls.py',E['CLS']],capture_output=True,text=True,env=E).stdout.strip(); fam={g.split('/')[0]:g for l in open(L+E['BASE']+'.st') for g in l.split()[1:]}; b=blk.split(','); u=','.join(PRE.split(',')[5:]+nm(x)); E2={k:v for k,v in E.items() if k not in ('BASE','PRE','CLS')}
for i,(ds,z) in enumerate(c[:K]):
    uz=ms(z); print('이웃',i,'/',len(c),'차이',round(ds,1),'이 자리만',[e.g[k][0] for k in ux if ux[k]>uz.get(k,0)],'이웃만',[e.g[k][0] for k in uz if uz[k]>ux.get(k,0)],f'{time.time()-t0:.0f}초',flush=True)
    r=subprocess.run(['python3','lp/hd2.py',N+'z',y,','.join(nm(z)),'40',','.join([cur]+good[-25:]),'S0 0'],env=dict(E,BLK=blk),capture_output=True,text=True)
    if "'?'" in r.stdout or not os.path.exists(f'{L}{N}z.ck'): print(' 이웃 증명 못 뽑음',r.stdout.strip()[-100:],r.stderr[-150:]); continue
    open(f'{L}{N}z.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(b))+'\n'); open(f'{L}{N}z.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(b)))+'\n')
    r=subprocess.run(['python3','lp/mv.py',N+'g',N+'z'],env=dict(E,PRE=PRE+','+','.join(nm(x))),capture_output=True,text=True)
    if 'TR=' not in r.stdout: print(' 밑그림 실패',r.stderr[-200:]); continue
    TR=r.stdout.split('TR=')[1].strip(); subprocess.run(['bash','lp/xf.sh',N,N+'g',y,u,str(int(T)+30),cur],env=dict(E2,X1=TR),capture_output=True,text=True); t=time.time(); q=[]
    while time.time()-t<int(T)+25:
        time.sleep(1.5)
        try: q=[l.split() for l in open(L+N+'.err',errors='replace') if l.startswith('## 묶음')]
        except OSError: q=[]
        if len(q)>1 or (q and time.time()-t>int(T)+20) or subprocess.run(['pgrep','-f',f'[l]p/ld.py {N} '],stdout=subprocess.DEVNULL).returncode: break
    if len(q)>1 and q[1][3]!='?': time.sleep(4)
    subprocess.run(['bash','lp/stop.sh',N])
    if len(q)>1 and q[1][3]!='?':
        r=subprocess.run(['python3','lp/nbck.py',N,str(x)],env=E,capture_output=True,text=True); print(' 옮김',q[1][3],q[1][5][:20],r.stdout[:60].strip(),f'{time.time()-t0:.0f}초'); f=f'{L}cv_{N}.cert'; os.path.exists(f) and os.remove(f)
        if ' 통과 ' in r.stdout: [os.path.exists(f'{L}{N}{s_}.ck') and os.remove(f'{L}{N}{s_}.ck') for s_ in 'zg']; print('OK'); sys.exit()
    else: print(' 못 옮김',f'{time.time()-t0:.0f}초',flush=True)
[os.path.exists(f'{L}{N}{s_}') and os.remove(f'{L}{N}{s_}') for s_ in ('z.ck','g.ck','.ck')]; print('NO')
