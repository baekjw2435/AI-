"""rec.py 자리작업 초 [고침] : 장부에 풀린 것으로 적힌 경계 자리를, 가진 상자로 정말 증명되는지 다시 묻는다. '고침'이면 증명이 없는 자리를 장부에서 뺀다. 결과 상자는 자리작업Mrec.ck"""
import sys,os; A,T=sys.argv[1],float(sys.argv[2]); FIX=len(sys.argv)>3; SLOW=float(os.environ.get('SLOW','0')); s=open('lp/fv.py').read(); a=s.index("import eng\nI,NN="); b=s.index("od,fr=live(); cov=set(OK)"); import json
J=json.load(open(f'lp/{A}.lj')); pt=set(J['part'].values()); good=[g for g in J['good'] if g not in pt and os.path.exists(f'lp/{g}.ck')]; cur=open(f'lp/{A}.cur').read().strip()
sys.argv=['fv.py','w',A,'0/1',str(T),','.join([cur]+good)]; exec(s[:s.index("if mode=='m':")]+s[a:b]); sv=f'{A}Mrec'; print('읽기',f'{time.time()-t0:.0f}초','상자 파일',len(good)+1,flush=True)
od,fr=live(); rd=[x for x in od if all(z in OK for g,z in B[x][2])]; print('남은',len(od),'경계',len(fr),'아래가 다 풀린',len(rd)); ok={}; lost=[]; new=[]
for x in sorted(fr)+od:
    r=ask(x,0.002)
    if r: ok[x]=r[1]; (x in fr) or new.append((x,r[0]))
print('빠르게 물은 것: 경계',sum(x in ok for x in fr),'/',len(fr),'남은 자리',len(new),f'{time.time()-t0:.0f}초',flush=True)
lost=[x for x in sorted(fr) if x not in ok]
if SLOW:
    for x in list(lost):
        r=ask(x,SLOW)
        if r: ok[x]=r[1]; lost.remove(x)
print('경계 가운데 증명 있음',len(ok),'없음',len(lost),lost[:12],f'{time.time()-t0:.0f}초',flush=True)
if FIX:
    for x in lost: OK.discard(x); S['tr'].pop(x,None)
    for x,v in new: OK.add(x); v!='LW'[B[x][1]] and S.setdefault('fl',set()) is not None and S['fl'].add(x)
    ids=sorted(set(ok.values())); e.p.stdin.write(f"-64 lp/{sv}.ck {len(ids)} {' '.join(map(str,ids))}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sv}.all','w').write('\n'.join(nm(g) for g in x_)); pickle.dump(S,open(SF,'wb')); od,fr=live(); print('고침: 남은',len(od),'경계',len(fr),'상자 파일',os.path.getsize(f'lp/{sv}.ck')>>20,'MB')
e.p.kill()
