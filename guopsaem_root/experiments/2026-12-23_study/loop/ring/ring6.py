"""ring4.py 자리파일 초 나올파일 : 못 푼 자리마다 묶는 방식을 여러 가지로 바꿔 되돌이 묶기 판을 푼다"""
import sys,os,json,time; sys.path[:0]=['.','lp','cross']; from ringr import *; from ringb import *; from concurrent.futures import ThreadPoolExecutor
secs=float(sys.argv[2]); Q=json.load(open(sys.argv[1])); out=open(sys.argv[3],'w')
VAR=[tuple(v.split('/')) for v in E.get('VAR','/ 탁/ 탁룩/ /긍급형 탁/긍 탁룩틀휼/').split(' ')]
def go(q):
    x,y,ws=q; r=[]; seen=set()
    for ban,keep in VAR:
        try: z=setup6(ws,y,ban or '없','',keep,.01,5)
        except Exception as ex: r.append('!'+str(ex)[:20]); continue
        if z is None: r.append('-'); continue
        b,S,P,rest=z; k=(frozenset(S),tuple(sorted(P)))
        if k in seen: r.append('='); continue
        seen.add(k); o=solve6(b,S,P,b.ix[y],1,secs); a=(o[0][:2] or '!').strip(); r.append(f"{a}{len(P)}/{len(rest)}")
        if a=='P승': json.dump([x,y,ban,keep,len(P)],out,ensure_ascii=False); out.write('\n'); out.flush(); break
    return x,len(ws),r
with ThreadPoolExecutor(int(E.get('J','3'))) as ex:
    for x,n,r in ex.map(go,Q): print(x,n,' '.join(r),flush=True)
