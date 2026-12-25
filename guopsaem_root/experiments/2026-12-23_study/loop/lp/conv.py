"""conv.py 이름 글자 답 "쓴단어(뿌리 자리)" : ld.py 가 적은 상자(lp/이름.box)를 vchk3 입력(lp/이름.grp .syl .cert .q)으로 바꾸고 검사한다. 남은(막힌) 단어는 .err 에서 읽어 쓴 단어로 넣는다"""
import sys,subprocess,time; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
_P=eng.subprocess.Popen; eng.subprocess.Popen=P0; nm,y,r,U=sys.argv[1:5]; e=eng.Eng([],'x',secs=1,tt=6,opts=''); SY,si,G2,add=e.frame(); eng.subprocess.Popen=_P; U=[w for w in U.split(',') if w]
st={int(l.split()[0]):l.split()[1:] for l in open(f'lp/{nm}.st')}; rem=[int(i) for l in open(f'lp/{nm}.err') if l.startswith('## 남은 묶음') for i in l.split()[3:]]
blk=[w for i in rem for ws in st[i] for w in ws.split('/')]; U+= [w for w in blk if w not in U]
open(f'lp/{nm}.grp','w').write('\n'.join(' '.join(w) for w in G2)+'\n'); open(f'lp/{nm}.syl','w').write(' '.join(SY)+'\n'); n=0
with open(f'lp/{nm}.cert','w') as f:
    for l in open(f'lp/{nm}.box'):
        a,_,b=l.rstrip('\n').partition(' |'); t=a.split(); c=t[4:]; assert len(c)==int(t[3]); f.write(f"{t[0]} {si[e.S[int(t[1])]]} {t[2]} {len(c)+len(add)} {' '.join(c+add)} |{b}\n"); n+=1
open(f'lp/{nm}.q','w').write(f"{y} {r} {' '.join(U)}\n"); t0=time.time(); print('상자',n,'막힌 단어',len(blk),blk[:40])
eng.subprocess.Popen=_P; import os; D='lp/dictV.txt'; os.path.exists(D) or open(D,'w').write('\n'.join(eng.WW)+'\n')
p=subprocess.run(['../r5_chk/vchk3',D,f'lp/{nm}.grp',f'lp/{nm}.syl',f'lp/{nm}.cert'],stdin=open(f'lp/{nm}.q'),capture_output=True,text=True); print(p.stdout[-700:],p.stderr[-300:],f'{time.time()-t0:.0f}초')
