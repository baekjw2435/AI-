"""되살리기 운전: 떠 있는 psrv3(이름)에 명령을 넣어, 막은 단어를 풀리는 것부터 누적해 되살린다.
rid.py 서버이름 총초 짧은초 팀초 쓴단어,..>글자 기대(W|L) 막은단어파일 기록이름"""
import sys,time,re,json
sv,T,sec,tm,tg,want,bf,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7],sys.argv[8]
a,y=tg.split('>'); X=[w for w in a.split(',') if w]; B=open(bf).read().strip().split(','); t0=time.time(); P=lambda *z: print('%5.0f'%(time.time()-t0),*z,flush=True); n=0
def send(cmd,key):
    f=f'lp/{sv}.log'; off=len(open(f,'rb').read()); open(f'lp/{sv}.cmd','a').write(cmd+'\n')
    while True:
        time.sleep(.3)
        for l in open(f,'rb').read()[off:].decode('utf-8','replace').split('\n')[:-1]:
            if '>>' not in l[:12] and key in l: return l
def many(D,t): # 이름->쓴단어목록 ; 결과 dict
    global n; n+=1; R={}; ks=list(D)
    l=send(f's {t} '+' '.join(f'{n}_{k}={",".join(D[k]+X)}>{y}' for k in ks),f' {n}_{ks[0]}')
    for m in re.finditer(r' (\d+)_(\S+?)([WL?])(?= )',l): R[m.group(2)]=m.group(3)
    return R
def team(b,t): u=','.join(b+X); l=send(f'q {t} {u}>{y}',f' {u}>{y} 받는 쪽'); return 'W' if '받는 쪽 승' in l else 'L' if '받는 쪽 패' in l else '?'
hard={}; seq=[w for w in (sys.argv[9].split(',') if len(sys.argv)>9 else [])]
while B and time.time()-t0<T:
    C=sorted(B,key=lambda w:hard.get(w,0)); ok=[]
    if len(C)<=6: # 몇 개 안 남으면 모두가 한 물음에 집중
        for w in C:
            if time.time()-t0>T: break
            r=team([x for x in B if x!=w],max(10,sec*4)); P('   집중',w,r)
            if r==want: ok=[w]; break
            if r!='?': P('!! 반대로 나옴',w); sys.exit()
    else:
      for i in range(0,len(C),24): # 조금씩 훑고, 풀린 것이 여섯 이상이면 바로 되살린다
          if time.time()-t0>T: break
          c=C[i:i+24]; R=many({w:[x for x in B if x!=w] for w in c},sec); ok+=[w for w in c if R.get(w)==want]; bad=[w for w in c if R.get(w,'?') not in ('?',want)]
          for w in c: hard[w]=hard.get(w,0)+(R.get(w)=='?')
          if bad: P('!! 반대로 나옴',bad); sys.exit()
          if len(ok)>=6: break
    P('막은 단어',len(B),'하나씩 되살려 풀린 것',len(ok),' '.join(ok)[:200],'물음 %.1f초'%sec)
    if not ok: sec*=2; continue
    G=ok
    while G:
        r=team([w for w in B if w not in G],tm)
        if r==want: B=[w for w in B if w not in G]; P('== 되살림',len(G),'남은 막은 단어',len(B)); json.dump(B,open(f'lp/{out}.json','w'),ensure_ascii=False); break
        if r!='?': P('!! 함께 되살리니 반대',G); sys.exit()
        P('   함께는 못 풂',len(G)); G=G[:len(G)//2]
P('끝. 남은 막은 단어',len(B),' '.join(B)[:600])
