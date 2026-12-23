"""상주 계단: 명령 파일 lp/이름.cmd 에 줄을 덧붙이면 차례로 한다. 풀이기는 꺼지지 않고 배운 상자를 계속 간직한다.
 st 뺀단어,..|- 총초 목표비율 [이름]   : 그 판의 모든 글자와 목표 셋을 푼다(이름을 주면 증명서 저장)
 q 초 쓴단어,..>글자 ...            : 물음
 opt 이름 값 | quit      srv.py 이름 LIVE tt [옵션;..]"""
import sys,time,os,json,subprocess; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc; import dumpq
name,live,tt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); EXE=os.environ.get('EXE','./core'); C=Climb(EXE,f'LIVE {live};NOISE 3;SEED 1;'+(sys.argv[4] if len(sys.argv)>4 else ''),tt=tt); C.vb=0; u0=NM+G; o=collections.Counter(y for w in WW if w not in set(u0) for y in acc[w]); T0=time.time(); TG=['객객','첩첩','늠름']; prev={}; KEEP={}
def mem(): 
    try: return int([l for l in open(f'/proc/{C.L.p.pid}/status') if l.startswith('VmRSS')][0].split()[1])/2**20
    except Exception: return -1
def P(*a): print('%6.0f'%(time.time()-T0),*a,flush=True)
def save(ids,p):
    if os.path.exists(p+'.cert'): os.remove(p+'.cert')
    os.mkfifo(p+'.cert'); x=subprocess.Popen(f'xz -T1 -1 -c < {p}.cert > {p}.cert.xz',shell=True); dumpq.save(C.L,ids,p); x.wait(); os.remove(p+'.cert')
pcut=None
def gl(c): C.L.p.stdin.write(c+'\n'); C.L.p.stdin.flush(); return C.L.p.stdout.readline().strip()
def stage(cut,T,go,nm):
    global prev,pcut
    if 'coreG' in EXE and pcut is not None:
        bk=sorted({C.L.b.gi[w] for w in set(pcut)-set(cut)}); P('길잡이',gl(f"-21 {len(bk)} {' '.join(map(str,bk))}"))
    pcut=list(cut)
    U=u0+cut; Sy=sorted({w[-1] for w in WW if w not in set(U)}&set(C.L.b.ix),key=lambda s:(o[s],s)); Q=[(s,()) for s in Sy]+[(w[-1],(w,)) for w in TG]; Q.sort(key=lambda q:prev.get(q,9e9)); res={}; sec={}; ids=[]; t0=time.time(); t=.05
    while time.time()-t0<T and len(res)<len(Q)*go:
        for q in Q:
            if q in res or time.time()-t0>T: continue
            C.L.sett(min(t,T-(time.time()-t0)+.1)); r=C.L.ask2(U+list(q[1]),q[0])
            if r!='?': res[q]=r; sec[q]=time.time()-t0; ids.append((C.L.id(),q[0],U+list(q[1]),int(r=='W')))
        P('뺀',len(cut),'%.0f초 물음 %.2f초'%(time.time()-t0,t),'풀림 %d/%d'%(len(res),len(Q)),'승',sum(v=='W' for v in res.values()),'목표',''.join(res.get((w[-1],(w,)),'?') for w in TG),'상자',C.L.nb,'메모리 %.1fG'%mem(),*([gl('-22')] if 'coreG' in EXE else [])); t*=2
    prev=sec; P('== 뺀',','.join(cut) or '없음','| 모름',' '.join(''.join(q[1])+q[0] for q in Q if q not in res)[:400])
    if nm: json.dump({' '.join(q[1])+'>'+q[0]:v for q,v in res.items()},open(f'lp/{nm}.json','w'),ensure_ascii=False); save(ids,f'lp/{nm}'); P('저장',nm)
cf=f'lp/{name}.cmd'; open(cf,'a').close(); pos=0
while True:
    L=open(cf).read().split('\n')[:-1]
    if pos>=len(L): time.sleep(1); continue
    c=L[pos].split(); pos+=1
    if not c: continue
    if c[0]=='quit': break
    P('>>',' '.join(c))
    if c[0]=='opt': C.L.p.stdin.write(f'-20 {c[1]} {c[2]}\n')
    if c[0]=='st': stage([w for w in c[1].split(',') if w and w!='-'],float(c[2]),float(c[3]),c[4] if len(c)>4 else '')
    if c[0]=='q':
        t=float(c[1]); Q=c[2:]; sv=[]
        for q in Q:
            a,y=q.split('>'); U=u0+[w for w in a.split(',') if w]; C.L.sett(t); r=C.L.ask2(U,y); P(q,'받는 쪽',{'W':'승','L':'패','?':'?'}[r],'%.1f초 노드 %dk'%(C.L.sec,C.L.nodes//1000))
P('끝')
