"""nyadv.py : 잎 훑기 기록(lp/nyleaf.log)에서, 앞서 물은 한도·가까움 비·지난 시간마다 다음 물음이 풀린 비율과 한 번 푸는 데 든 초를 센다"""
import re,collections
S=open('lp/nyleaf.log',errors='replace').read().split('\n'); last={}; day=0; pt=None; out=[]
for l in S:
    t=re.match(r'(\d\d):(\d\d):(\d\d) ',l)
    if not t: continue
    h=int(t[1])+int(t[2])/60
    if pt is not None and h<pt-12: day+=24
    pt=h; h+=day; m=re.match(r'\S+ (\d{6,}) (\S) (\d) (\d+) (\S+) (\S+) ([\d.]+)초 한도 (\d+)',l)
    if not m: continue
    x=m[1]; r=re.search(r'가까움 (\d+):(\d+)',l); ra=(int(r[2])+1)/(int(r[1])+1) if r else None; ok='주인' in l and '넘김' in l; p=last.get(x); out.append((int(m[8]),float(m[7]),ok,p and (h-p[0],p[1],p[2]),'반대 메모리' in l)); last[x]=(h,int(m[8]),ra)
B=[0,.3,1,3,5,8,15,1e9]; c=collections.defaultdict(lambda:[0,0,0.,0])
for T,s,ok,p,bd in out:
    if not p or not p[2]: continue
    b=max(i for i in range(7) if p[2]>=B[i]); k=(p[1] if p[1]<80 else 80,T if T<80 else 80,b); c[k][0]+=1; c[k][1]+=ok; c[k][2]+=s; c[k][3]+=bd
print('앞 한도→이번 한도, 앞의 비: 번, 푼 것, 반대, 한 번 푸는 데 든 초')
for k,v in sorted(c.items()):
    if v[0]>=5 or v[1]: print(f'{k[0]}→{k[1]} 비 {B[k[2]]}~{B[k[2]+1] if k[2]<6 else ""}:',v[0],v[1],v[3],round(v[2]/v[1]) if v[1] else f'- ({v[2]:.0f}초)')
