# hourly.sh 부터시각(HH:MM) : 한 시간 확인을 한 번에 본다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; TZ=Asia/Seoul date '+%F %T'; pgrep -af "^python3 lp/[h]ub6|^bash lp/[n]ightk|^bash lp/[w]atch|^python3 lp/[k]pn|^bash lp/[n]yl|^bash lp/[a]utochk|^bash lp/[n]extw|^bash lp/[l]eaf" | cut -c1-60; grep "남은" lp/gr2.hlog | tail -n 1 | cut -c1-70; echo "길목 $(wc -l < lp/gr2.crits) 뉘 $(awk '$2=="뉘"' lp/gr2.crits | wc -l)"
# 막힌 잎이 풀려 본 계산기 안에서 바로 닫힌 길목도 검사할 목록에 넣는다(autochk.sh 가 본다)
for c in $(grep "| 넘김" lp/leafk.log | sed 's/.* 길목 \([0-9]*\) .*/\1/' | sort -u); do grep -q "^$c " lp/gr2.crits || grep -qx "$c" lp/n2.ok || { echo $c >> lp/n2.ok; echo "$c $(date +%s)" >> lp/n2.imp; echo "$(TZ=Asia/Seoul date '+%m-%d %T') $c 뉘 1 0 | 막힌 잎 길게 풀기 | 길목 $(wc -l < lp/gr2.crits) | 넘김(본 계산기 안에서 닫힘)" >> lp/night9.log; echo "검사할 목록에 넣음 $c"; }; done
python3 - "$1" <<'P'
import re,collections,sys,time
N=time.time()+32400; F=lambda t:time.strftime('%m-%d %H:%M',time.gmtime(t)); D=F(N)[:5]; s0=D+' '+sys.argv[1]; s0=s0 if s0<=F(N) else F(N-86400)[:5]+' '+sys.argv[1]; p=set(re.findall(r'^(\d+) 통과.*fail 0',open('lp/chk3.log',errors='replace').read(),re.M)); s=open('lp/night9.log',errors='replace').read(); z=[(m.group(2),m.group(1),m.group(3)) for m in re.finditer(r'(\d\d-\d\d \d\d:\d\d):\d\d (\d+) (\S).*넘김',s)]; z=[a for a in z if a[1]>=F(N-86400)]
w={a[0]:a for a in z if a[1]>=s0}; print('그 뒤 새로 푼 길목',len(w),'뉘',sum(a[2]=='뉘' for a in w.values()),'검사 안 된 것',[a for a in z if a[0] not in p]); print('뉘 모두',len(set(re.findall(r'(\d+) 뉘 1 .*넘김',s))),'그중 검사 통과',len(set(re.findall(r'(\d+) 뉘 1 .*넘김',s))&p))
a=collections.defaultdict(lambda:[0,0,0,0.0])
for l in open('lp/nyleaf.ch'): k,v,t=l.split(); a[k][0]+=v=='1'; a[k][1]+=v=='-1'; a[k][2]+=v=='0'; a[k][3]+=float(t)
print([(k,v[:3],round(v[3])) for k,v in sorted(a.items(),key=lambda q:-q[1][3])[:6]])
P
free -m | sed -n 2p; df -m /tmp | tail -n 1; grep '!!' lp/watch.log | tail -n 3 | cut -c1-100
