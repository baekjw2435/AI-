"""pilot.py : 사람(나) 없이 차례로 이어 돌리는 실행기. 단계마다 leaf.py 를 돌리고, 풀리면 증명 하나로 묶어(hd2) vchk3 로 검사하고 저장소에 올린다. lp/pilot.stop 이 있으면 단계 사이에서 멈춤"""
import os,sys,time,subprocess,json,shutil
L='lp/'; R='/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-23_study/loop/certs/leaf/'; HE='낙면,면혜,혜휼,휼형,형틀,틀톱,톱톱,톱니형'; P5='꾼둑,둑슨,슨몽,몽생미셸,셸락'; C0=P5+','+HE+',형형,형개이삭,삭둑,둑지꽝,꽝꽝,꽝쇄,쇄쇄,쇄락'
def log(*a): s=time.strftime('%m-%d %H:%M:%S',time.gmtime(time.time()+9*3600))+' '+' '.join(map(str,a)); open(L+'pilot.log','a').write(s+'\n')
def sh(c,env=None,t=None): return subprocess.run(c,shell=isinstance(c,str),env=dict(os.environ,**(env or {})),capture_output=True,text=True,timeout=t)
def fin(A,base,cls,pre,y,new):
    env=dict(BASE=base,PRE=pre); blk=sh(['python3','lp/cls.py',cls],env).stdout.strip(); J=json.load(open(L+A+'.lj')); bx=','.join([open(L+A+'.cur').read().strip()]+[g for g in J['good'] if os.path.exists(f'{L}{g}.ck')][-80:])
    r=sh(['python3','lp/hd2.py',new,y,'','400',bx,'S0 0'],dict(env,BLK=blk),900); log('묶기',new,r.stdout.strip().replace('\n',' ')[:200],r.stderr[-200:])
    if not os.path.exists(f'{L}{new}.ck'): return False
    fam={g.split('/')[0]:g for l in open(L+base+'.st') for g in l.split()[1:]}; b=[w for w in blk.split(',') if w]
    open(f'{L}{new}.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(b))+'\n'); open(f'{L}{new}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(b)))+'\n'); return True
def save(n,y,pre):
    try:
        r=sh(['nice','-n','5','python3','lp/ckconv.py',n,y,'W',pre,'',n],t=1500); ok='ALL PROVED' in r.stdout and 'fail 0' in r.stdout; log('검사',n,'통과' if ok else '떨어짐',r.stdout.strip().replace('\n',' ')[-260:]); f=f'{L}cv_{n}.cert'; os.makedirs(R,exist_ok=True)
        sh(f'nice -n 5 xz -T2 -4 -k -f {f}',t=1500)
        if ok and os.path.getsize(f+'.xz')<40e6:
            shutil.copy(f+'.xz',R+n+'.cert.xz'); [shutil.copy(f'{L}cv_{n}.{x}',R+f'{n}.{x}') for x in ('grp','q','syl')]; log('올리기',sh(['/tmp/claude-0/s/277957607726/scratchpad/push.sh',f'add checked certificate {n}'],t=600).stdout.strip().replace('\n',' ')[-80:])
        for g in (f,f+'.xz'):
            if os.path.exists(g): os.remove(g)
    except Exception as x: log('저장 문제',n,repr(x)[:200])
def leaf(A,base,cls,pre,bx,hours,**ex):
    if os.path.exists(L+A+'.done'): return True
    log('시작',A,'바탕',base,'살림',cls); subprocess.run(['python3','lp/leaf.py',A,str(int(hours*3600)),bx],env=dict(os.environ,BASE=base,CLS=cls,PRE=pre,HARD='hardw',**ex),stdout=open(L+A+'.lo','a'),stderr=subprocess.STDOUT); d=os.path.exists(L+A+'.done'); log('끝',A,'★ 풀림' if d else '못 끝냄',sh(f'grep 덮임 lp/{A}.hist | tail -1').stdout.strip()[:150]); return d
def go(A,base,cls,pre,y,bx,hours,new,**ex):
    if os.path.exists(L+'pilot.stop'): log('멈춤'); sys.exit()
    if os.path.exists(f'{L}{new}.ck.rest'): return new
    if leaf(A,base,cls,pre,bx,hours,**ex) and fin(A,base,cls,pre,y,new): save(new,y,pre); return new
    return None
os.path.exists(R+'gcb16.cert.xz') or save('gcb16','락',C0)
while subprocess.run(['pgrep','-f','[l]p/leaf.py gcx20'],stdout=subprocess.DEVNULL).returncode==0: time.sleep(20)
a=go('gcx20','gcb16','면회객',C0,'락','gcb16',5,'gp1'); b=a or 'gcb16'
c=go('gn1',b,'늠급',C0,'락',b,5,'gp2') or b
if os.path.exists(L+'hh1M10.ck.xz') and not os.path.exists(L+'hh1M10.ck'): sh('xz -d -k lp/hh1M10.ck.xz',t=900)
PH=P5+','+HE; k=[x for x in ('k3','k2','k1') if os.path.exists(f'{L}{x}.ck')][:1]
h=go('hh1','a_he_4','학',PH,'형',','.join(['a_he_4',c]+k),10,'hp1',KST='m1k',W='3',FW='2')
if h:
    b=h
    for i,q in enumerate(('회','행','청','짐','굿','춤','접,향','갱,쟁','락,빨,응','싹,또,홰,급,푼,꼽,딴,삽,쌈,몽,뭉,샅,윷,탐,웅,촉,멩')):
        b=go(f'hc{i}',b,q,PH,'형',f'{b},{c}',4,f'hq{i}',KST='m1k',W='3',FW='3') or b
log('모든 단계 끝')
