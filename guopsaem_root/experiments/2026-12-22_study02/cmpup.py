import re,sys; sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/indep/r2')
import os; R='/home/user/AI-/.work/research/guopsaem_root/'; os.chdir('/tmp/claude-0/s/277957607726/scratchpad/indep/r2')
from facts2 import conv
t=open('/root/.claude/uploads/2401d150-dd76-525a-a003-834c39d611b3/9f4c5529-______________________20261222190942.txt').read()
L=[]; row={}; odd=[]
for ln in t.splitlines():
    if not ln.strip(): continue
    if ':' not in ln: odd.append(ln[:60]); continue
    h,b=ln.split(':',1); ws=[w.strip() for w in b.split(',') if w.strip()]; row.setdefault(h.strip(),[]).extend(ws); L+=ws
    odd+=[(h,w) for w in ws if not re.fullmatch('[가-힣]+',w) or w[0]!=h.strip()]
S=set(L); print('줄',len(row),'단어',len(L),'서로 다른',len(S),'이상한 것',odd[:10]); dup=sorted({w for w in L if L.count(w)>1}); print('중복',len(dup),dup[:20])
for n,p in (('2280','words_2280.txt'),('2948','experiments/2026-12-19_dict_465170/words_2948.txt'),('2964','experiments/2026-12-19_dict_465170/words_2964.txt'),('2942','experiments/2026-12-19_testset_v1/words_2942.txt'),('3436','words_3436.txt'),('3683','words_3683.txt')):
    D=set(open(R+p).read().split()); a=sorted(S-D); b=sorted(D-S); print(n,len(D),'| 올린 것에만',len(a),a[:12],'| 우리 것에만',len(b),b[:12])
E={w[-1] for w in S}; print('끝 음절',len(E),'막힌 끝(낼 단어 없음)',sorted(x for x in E if not any(w[0] in (x,conv(x)) for w in S)),'들어올 수 없는 첫 글자',sorted(h for h in row if not any(h in (x,conv(x)) for x in E)))
print('면',[w for w in L if w[0]=='면']); open('up.txt','w').write('\n'.join(sorted(S))+'\n')
