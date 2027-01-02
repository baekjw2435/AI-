"""nyt0.py : 잎 훑기 기록에서 잎마다 마지막으로 물은 때(초)를 뽑아 lp/nyleaf.t0 에 적는다(1월 2일 14:10 전 기록에는 때가 따로 없었다)"""
import re,time,os
S=open('lp/nyleaf.log',errors='replace').read().split('\n'); T={}; day=0; pt=None; h=0
for l in S:
    t=re.match(r'(\d\d):(\d\d):(\d\d) ',l)
    if not t: continue
    h=int(t[1])*3600+int(t[2])*60+int(t[3])
    if pt is not None and h<pt-43200: day+=86400
    pt=h; h+=day; m=re.match(r'\S+ (\d{6,}) (\S) (\d) (\d+) (\S+) (\S+) ([\d.]+)초 한도',l)
    if m: T[m[1]]=h
d=time.time()-h
with open('lp/nyleaf.t0.t','w') as f: f.writelines(f'{x} {int(v+d)}\n' for x,v in T.items())
os.replace('lp/nyleaf.t0.t','lp/nyleaf.t0'); print(len(T),'하루',day/86400,'가장 오래된 것',round((h-min(T.values()))/3600,1),'시간 전')
