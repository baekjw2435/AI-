"""fin5.py 이름 새증명 : 안쪽 문제(이름, 바탕 BASE)가 다 풀리면 증명 하나로 묶고 vchk3 로 검사한다. 통과하면 바깥 문제의 조각으로 넣을 수 있다. 환경 BASE PRE CLS Y(글자) UW(실제로 쓴 단어, 겹치는 묶음은 서로 다른 단어로)"""
import os,sys,subprocess,json
A,N=sys.argv[1:3]; L='lp/'; E=dict(os.environ); Y=E['Y']; ex=[b for b in E.get('MORE','').split(',') if b]
blk=subprocess.run(['python3','lp/cls.py',E['CLS']],capture_output=True,text=True,env=E).stdout.strip(); J=json.load(open(L+A+'.lj')); bx=','.join([open(L+A+'.cur').read().strip()]+[g for g in J['good'] if os.path.exists(f'{L}{g}.ck')][-80:]+ex)
r=subprocess.run(['python3','lp/hd2.py',N,Y,'','300',bx,'S0 0'],env=dict(E,BLK=blk),capture_output=True,text=True); print('묶기',r.stdout.strip().replace('\n',' ')[-300:],r.stderr[-200:],flush=True)
if not os.path.exists(f'{L}{N}.ck'): print('NO'); sys.exit()
fam={g.split('/')[0]:g for l in open(L+E['BASE']+'.st') for g in l.split()[1:]}; b=[w for w in blk.split(',') if w]
open(f'{L}{N}.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(b))+'\n'); open(f'{L}{N}.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(b)))+'\n')
r=subprocess.run(['python3','lp/ckconv.py',N,Y,E.get('V','W'),E['UW'],'',N],capture_output=True,text=True); ok='ALL PROVED' in r.stdout and 'fail 0' in r.stdout; print('검사',r.stdout.strip().replace('\n',' ')[-300:],r.stderr[-200:],flush=True)
f=f'{L}cv_{N}.cert'; os.path.exists(f) and not E.get('KEEP') and os.remove(f); print('OK' if ok else 'NO')
