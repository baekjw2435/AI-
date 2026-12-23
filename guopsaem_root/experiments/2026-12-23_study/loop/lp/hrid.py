"""어려운 단어부터 되살리기(자동). 끝까지 못 되살린 단어를 '먼저 되살릴 묶음' H에 넣고 바탕부터 다시. 배운 상자는 서버에 남는다.
hrid.py 서버 총초 짧은초 팀초 쓴단어,..>글자 기대 막은단어파일 기록이름 [처음 H]"""
import sys,time,re,json
sv,T,sec0,tm0,tg,want,bf,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7],sys.argv[8]; H=[w for w in (sys.argv[9].split(',') if len(sys.argv)>9 else []) if w!='-']
a,y=tg.split('>'); X=[w for w in a.split(',') if w]; A=[w for w in open(bf).read().strip().split(',') if w not in X]; t0=time.time(); n=0; TR=int(__import__('os').environ.get('TRIM','0')); PT=float(__import__('os').environ.get('PT','12')); PM=float(__import__('os').environ.get('PMAX',PT)); B0=__import__('os').environ.get('B0'); tag=str(int(t0)%100000)
def P(*z): print('%5.0f'%(time.time()-t0),*z,flush=True)
def send(cmd,key):
    f=f'lp/{sv}.log'; off=len(open(f,'rb').read()); open(f'lp/{sv}.cmd','a').write(cmd+'\n')
    while True:
        time.sleep(.15)
        for l in open(f,'rb').read()[off:].decode('utf-8','replace').split('\n')[:-1]:
            if '>>' not in l[:12] and key in l: return l
def many(D,t):
    global n; n+=1; k0=f'{tag}.{n}_'; ks=list(D); l=send(f's {t} '+' '.join(f'{k0}{k}={",".join(D[k]+X)}>{y}' for k in ks),f' {k0}{ks[0]}'); R={}
    for m in re.finditer(r' '+re.escape(k0)+r'(\S+?)([WL?])(?= )',l): R[m.group(1)]=m.group(2)
    return R
def bad(r,b): P('!! 반대로 나옴. 막은 단어',len(b),' '.join(b)[:300]); json.dump(b,open(f'lp/{out}_flip.json','w'),ensure_ascii=False); sys.exit()
def team(b,t):
    u=','.join(b+X); l=send(f'q {t} {u}>{y}',f' {u}>{y} 받는 쪽' if b+X else '>면 받는 쪽'); r='W' if '받는 쪽 승' in l else 'L' if '받는 쪽 패' in l else '?'
    if r not in ('?',want): bad(r,b)
    if r==want and TR: open(f'lp/{sv}.cmd','a').write(f'trim 1 {TR}\n')  # 증명에 쓰인 상자 우선으로 정리
    return r==want
def order(B):
    """방금 푼 증명에서 기대는 상자가 적은 단어부터"""
    if not TR: return list(B)
    import subprocess
    if not team(B,20): return list(B)
    send(f'save {out}_s 1',f'저장 {out}_s'); r=subprocess.run(['python3','lp/dep.py',out+'_s',','.join(B)],capture_output=True,text=True).stdout.split('\n'); d={l.split()[0]:int(l.split()[1]) for l in r[1:] if l.strip()}; P('  기대는 상자',r[0],' '.join(f'{w}{d.get(w,0)}' for w in sorted(B,key=lambda w:d.get(w,0)))); return sorted(B,key=lambda w:d.get(w,0))
tm=tm0; best=len(A)
while time.time()-t0<T:
    B=json.load(open(B0))['B'] if B0 else [w for w in A if w not in H]; B0=None
    if not team(B,tm): # 바탕이 안 풀리면: H에서 마지막에 넣은 것을 잠시 다시 막고 배운 뒤 되돌린다
        P('바탕 안 풀림. 막은 단어',len(B),'H',' '.join(H),'팀 %.0f초'%tm); tm*=2; continue
    P('바탕 풀림. 막은 단어',len(B),'H',' '.join(H)); sec=sec0; st=0
    while B and time.time()-t0<T:
        ok=[]
        for i in range(0,len(B),24):
            c=B[i:i+24]; R=many({w:[x for x in B if x!=w] for w in c},sec); ok+=[w for w in c if R.get(w)==want]
            if any(R.get(w,'?') not in ('?',want) for w in c): bad(0,[w for w in B if R.get(w,'?') in ('?',want)])
            if len(ok)>=6: break
        G=ok; done=False
        while G:
            if team([w for w in B if w not in G],min(tm,20)): B=[w for w in B if w not in G]; done=True; break
            G=G[:len(G)//2]
        if len(B)<best: best=len(B); json.dump(dict(B=B,H=H),open(f'lp/{out}.json','w'),ensure_ascii=False)
        if done: P('  되살림',len(G),'남은',len(B),' '.join(B)[:120] if len(B)<20 else ''); st=0; continue
        if len(B)<=14: # 몇 개 안 남으면 하나씩 모두가 집중
            for w in order(B):
                if time.time()-t0>T: break
                if team([x for x in B if x!=w],PT): B.remove(w); done=True; P('  집중 되살림',w,'남은',len(B),' '.join(B)); best=min(best,len(B)); json.dump(dict(B=B,H=H),open(f'lp/{out}.json','w'),ensure_ascii=False)
            if done: st=0; continue
            if PT*2<=PM: PT*=2; P('  한 바퀴 돌아도 없음 → 단어마다 %.0f초로'%PT); continue
            break
        st+=1; sec*=2
        if st>=2: break
    if not B: P('*** 모두 되살림: 막은 단어 0개 ***'); break
    H+=B[:6] if len(B)>6 else B; P('막힘. 남은',len(B),' '.join(B)[:200],'→ 먼저 되살릴 묶음에 더함')
P('끝. 최고 기록: 남은 막은 단어',best)
