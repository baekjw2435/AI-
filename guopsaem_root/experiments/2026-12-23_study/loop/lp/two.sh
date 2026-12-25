# two.sh 최대초 이름.. : 여러 계단을 지켜보다가 하나라도 끝나거나 죽으면(또는 최대초) 요약
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; T=$1; shift
for i in $(seq 1 $((T/5))); do sleep 5; for n in $@; do [ -e /proc/$(cat lp/$n.pid) ] || break 2; grep -q "남은 묶음:" lp/$n.o && break 2; done; done
for n in $@; do python3 - $n <<'P'
import sys,re
n=sys.argv[1]; st=[l.split()[1] for l in open(f'lp/{n}.st')]; ok=set(); bad={}; tm=0; first=True
for l in open(f'lp/{n}.err',errors='replace'):
    if l.startswith('## 묶음'):
        t=l.split(); i=int(t[2]); m=re.search(r'모두 (\d+)초',l); tm=int(m.group(1)) if m else tm
        if first: first=False; val=t[3]; continue
        if t[3]=='?': bad[i]=bad.get(i,0)+1
        else: ok.add(i); bad.pop(i,None); val=t[3]
print(n,'값',val,'되살림',len(ok),'/',len(st),'시간',tm,'초 | 미룸',len(bad),':',' '.join(f'{st[i-1]}{"" if c==1 else "x%d"%c}' for i,c in sorted(bad.items())))
P
done; free -m | sed -n 2p; TZ=Asia/Seoul date
