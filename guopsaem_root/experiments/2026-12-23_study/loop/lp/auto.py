"""auto.py 이름 일꾼수 한바퀴초 끝나는시각(UTC 초) 목표.. : 목표 자리들을 돌아가며 par3로 함께 풀고, 푼 상자에서 두루 통하는 것만 골라 다음 바퀴에 다시 싣는다. 목표는 TG 표에 있다. lp/이름.stop 파일이 생기면 바퀴 끝에 멈춘다"""
import sys,os,subprocess,time
nm,N,T,END=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); todo=sys.argv[5:]; K7='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'; t0=time.time(); P=lambda *a: print(time.strftime('%H:%M',time.gmtime(time.time()+9*3600)),*a,flush=True)
A=dict(HOLE='둑',BLOCK='춤가락,'+K7,CAND='lp/rs.cand',VCHK='vchkS'); D=dict(CAND='lp/d0b.cand',VCHK='vchk3'); F=dict(VCHK='vchk3')
# 이름: (환경, 바탕, 이름표용 증명, 글자, 막은 단어, 쓴 단어, K)
TG={'P':(A,'lp/rsh.txt','sa_0','면','춤가락,'+K7,'',10),
    'T':(D,'lp/d0.txt','el_12','락','','',10),
    'K':(F,'lp/root17.txt','pb6','꽝','팡청현,춤가락','둑슨,슨몽,몽둥이춤,춤알못,못둑,둑지꽝',10)}
rnd=int(os.environ.get('RND0','1'))
while todo and time.time()<END-60:
    for g in list(todo):
        if os.path.exists(f'lp/{nm}.stop') or time.time()>END-60: todo=[]; break
        e,base,cert,y,qb,qu,K=TG[g]; env={k:v for k,v in os.environ.items() if k not in ('HOLE','BLOCK','CAND','LIB')}; env.update(e,LEM='2',XOPT='SEMI 0',EXEP='./lp/coreP12j',QY=y,QB=qb,QU=qu,SAVE=f'{nm}{g}{rnd}'); gen=f'{nm}{g}'
        if os.path.exists(f'lp/{gen}.gen'): env['GEN']=gen
        out=f'{nm}{g}_{rnd}'; lg=f'lp/{out}.log'; subprocess.run(['python3','lp/par3.py',f'{nm}{g}',N,cert,T,out,base],env=env,stdout=open(lg,'w'),stderr=subprocess.STDOUT)
        L=open(lg,errors='ignore').read().split('\n'); a=[l.strip()[:90] for l in L if ' 답 ' in l]; P(g,rnd,'|',' ; '.join(x.split('답 ')[1] for x in a)); ok=any(x.split('답 ')[1].split()[1] in 'WL' for x in a)
        [P('   ',l.strip()[:160]) for l in L if '저장' in l or 'PROVED' in l or 'REJECT' in l]
        if ok: P('!! 풀림',g,out); todo.remove(g); open(f'lp/{nm}.solved','a').write(f'{g} {out}\n')
        env.pop('GEN',None); r=subprocess.run(['python3','lp/mkgen.py',gen,str(K),base,cert,','.join(x for x in (qb,qu) if x),f'gen:{gen}',f'{nm}{g}{rnd}'],env=env,capture_output=True,text=True).stdout; P('   고른 상자',[l for l in r.split('\n') if '끝' in l][-1:]); subprocess.run('rm -f /dev/shm/%s%s.*'%(nm,g),shell=True)
    rnd+=1
P('끝',todo)
