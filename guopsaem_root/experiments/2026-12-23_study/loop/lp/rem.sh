# rem.sh 이름.. : 계단마다 남은 묶음과 진행
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; for i in "$@"; do python3 - $i <<'P'
import sys
n=sys.argv[1]; st={int(l.split()[0]):l.split(None,1)[1].strip() for l in open(f'lp/{n}.st')}; last={}; R=[]; L=''
for l in open(f'lp/{n}.err'):
    if l.startswith('## 묶음'):
        t=l.split(); last[int(t[2])]=(t[3],t[4],t[8]); L=l.strip()
    elif l.startswith('## 한 바퀴'): R.append(l.strip())
rem=[(st[i],v[1],v[2]) for i,v in last.items() if v[0] not in 'WL' and i]
print('==',n,'본 것',len(last),'남은',len(rem),rem[:12]); print('  ',R[-1] if R else '-'); print('  ',L[:150])
P
done
