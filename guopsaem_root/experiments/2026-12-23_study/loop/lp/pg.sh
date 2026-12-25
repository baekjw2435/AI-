# pg.sh 이름.. : 계단 진행을 짧게(0.0초 단계는 뺌, 마지막 N개). 번호:답 걸린초 모두 뿌리상자
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; for i in "$@"; do python3 - $i ${N:-6} <<'P'
import sys
n,k=sys.argv[1],int(sys.argv[2]); R=[]; t=0; bad=0; cur=''
for l in open(f'lp/{n}.err'):
    if l.startswith('## 묶음'):
        a=l.split(); t+=1; bad+=a[3]=='?'; R.append([a[2],a[3],a[4],a[6].strip(','),'?'])
    elif l.startswith('## 뿌리') and R: R[-1][4]=l.split()[2]
    elif l.startswith('!!'): print(l)
    elif '초 증명상자' in l: cur=l.split('짐작상자')[0]+l.split('메모리')[1][:22]
tot=len(open(f'lp/{n}.st').read().split('\n'))+1; Q=[r for r in R if r[2]!='0.0초']
print('==',n,f'{t}/{tot} 막힘 {bad} |',' '.join(f"{a}:{b} {c} 모두{d} {e};" for a,b,c,d,e in Q[-k:]),'| 지금',cur)
P
done; free -m | awk 'NR==2{print "남은 메모리",$7}'; date -u +%H:%M:%S
