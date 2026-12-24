"""door.py 이름 일꾼수 증명서 총초 새묶음 바탕 "살릴단어,.." : 증명에서 ~꽝을 낼 수 있는 자리마다 '~꽝을 내면 진다'(꽝을 받은 쪽 승)를 먼저 풀어 상자 묶음으로 남긴다"""
import sys,pickle
s=open('lp/climb10.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=sys.argv[7].split(','); cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; dg=set(cnt)|{gi['둑지꽝']}; D=deps(pf,cnt).tolist(); skip=bytearray(len(pf.Y))
for b in D: skip[b]=1
pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); av0=cap.copy(); np.subtract.at(av0,pre,1); Q={}
Q[()]=0
for b in D:
    if pf.p[b] is None: continue
    y=pf.Y[b]; p=pf.p[b]
    for g in dg:
        if y in src[g] and av0[g]-p.count(g)>0 and gi['꽝쇄'] not in p: Q.setdefault(tuple(sorted(p+(g,))),b)
Q.pop(()); Q=[(0,(g,)) for g in dg]+[(1,q) for q in sorted(Q,key=len)]; P('물을 자리',len(Q)); C=Cores(pf,skip); NR[0]=None; y=B.ix['꽝']; done_=[]; hard=[]; lk=threading.Lock(); it=iter(Q); cc=collections.Counter(); err=[]; last=[time.time()]
def show(p): return ' '.join(B.g[g][0] for g in p)
for k,q in Q[:len(dg)]:
    x=team(y,pre+list(q),4,t0+T) or deep(y,pre+list(q),min(t0+T,time.time()+90)); P('  처음',show(q),x and x[0]); x and done_.append((x[1],x[2])); cc[x[0] if x else '?']+=1
def work(j):
    try:
        while time.time()<t0+T:
            with lk: q=next(it,None)
            if q is None: return
            r,i=C.ask(j,y,pre+list(q[1]),.7)
            with lk:
                cc[r]+=1
                if r=='?': hard.append(q[1])
                else: done_.append((j,i)); r=='L' and cc['진 자리 %s'%show(q[1][-1:])]
                if time.time()-last[0]>15: last[0]=time.time(); P(' ',dict(cc),f'메모리 {C.mem():.1f}G')
    except Exception as e: err.append(e)
th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [t.start() for t in th]; [t.join() for t in th]
if err: raise err[0]
P('1차',dict(cc),'남은 것',len(hard)); n=0
def save():
    a=Lib.put(dump(pf,list(dict.fromkeys(done_)),True)[0]); pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD),open(f'lp/{out}.pkl','wb')); P('묶음 저장',a,len(Lib.Y))
for q in hard:
    if time.time()>t0+T: break
    x=team(y,pre+list(q),2,t0+T) or deep(y,pre+list(q),min(t0+T,time.time()+45)); n+=1; cc['깊이 '+(x[0] if x else '?')]+=1; x and done_.append((x[1],x[2]))
    if not x and cc['깊이 ?']<=6: P('  못 풂',show(q))
    if time.time()-last[0]>30: last[0]=time.time(); P(' ',n,'/',len(hard),dict(cc),f'메모리 {C.mem():.1f}G')
save(); P('끝',dict(cc)); C.stop()
