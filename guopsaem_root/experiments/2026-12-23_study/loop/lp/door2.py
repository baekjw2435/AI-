"""door.py 이름 일꾼수 증명서 총초 새묶음 바탕 "살릴단어,.." : 증명에서 ~꽝을 낼 수 있는 자리마다 '~꽝을 내면 진다'(꽝을 받은 쪽 승)를 먼저 풀어 상자 묶음으로 남긴다"""
import sys,pickle
s=open('lp/climb11.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; ws=sys.argv[7].split(','); cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; D=deps(pf,cnt).tolist(); skip=bytearray(len(pf.Y)); dg=set(cnt)|DS; assert set(cnt)<=DS,'DOORS에 살릴 단어를 넣는다'
for b in D: skip[b]=1
pre=collections.Counter(pf.pre); pre.subtract(cnt); pre=list(pre.elements()); av0=cap.copy(); np.subtract.at(av0,pre,1); Q={}; big=0
def tree(y,p):
    """규칙으로 끝난 자리를 펼쳐 문 자리를 모은다"""
    S,wit,av=clos(pre+list(p)); o=[]
    if y not in S: return None
    st=[(y,())]; vis=set()
    while st:
        x,q=st.pop(); k=(x,tuple(sorted(q)))
        if k in vis: continue
        vis.add(k)
        if len(vis)>300: return None
        u=collections.Counter(q)
        if S[x]=='V': st.append((TOG[wit[x]],q+(wit[x],))); continue
        for g in OUTG[x]:
            if av[g]-u[g]>0: (o if g in DS else st).append((TOG[g],q+(g,)))
    return o
for b in D:
    if pf.p[b] is None: continue
    y=pf.Y[b]; p=pf.p[b]
    for g in dg:
        if pf.R[b]==0 and y in src[g] and av0[g]-p.count(g)>0: Q.setdefault((TOG[g],tuple(sorted(p+(g,)))),b)
    if not pf.KD[b] and time.time()-t0<60:
        r=tree(y,p)
        if r is None: big+=1
        else: [Q.setdefault((z,tuple(sorted(p+q))),b) for z,q in r]
Q=sorted(Q,key=lambda t:len(t[1])); P('물을 자리',len(Q),collections.Counter(SL[z] for z,_ in Q),'펼치지 못한 규칙 자리',big); C=Cores(pf,skip); NR[0]=None; done_=[]; hard=[]; lk=threading.Lock(); it=iter(Q); cc=collections.Counter(); err=[]; last=[time.time()]
def show(p): return ' '.join(B.g[g][0] for g in p)
def work(j):
    try:
        while time.time()<t0+T:
            with lk: q=next(it,None)
            if q is None: return
            r,i=C.ask(j,q[0],pre+list(q[1]),.7)
            with lk:
                cc[r]+=1
                if r=='?': hard.append(q)
                else:
                    done_.append((j,i))
                    if r=='L':
                        cc['문이 이김']+=1
                        if cc['문이 이김']<=5: P('  !! 문이 이기는 자리',SL[q[0]],show(q[1]))
                if time.time()-last[0]>15: last[0]=time.time(); P(' ',dict(cc),f'메모리 {C.mem():.1f}G')
    except Exception as e: err.append(e)
th=[threading.Thread(target=work,args=(j,)) for j in range(N)]; [t.start() for t in th]; [t.join() for t in th]
if err: raise err[0]
P('1차',dict(cc),'남은 것',len(hard)); n=0
def save():
    a=Lib.put(dump(pf,list(dict.fromkeys(done_)),True)[0]); pickle.dump((Lib.Y,Lib.R,Lib.CS,Lib.KD),open(f'lp/{out}.pkl','wb')); P('묶음 저장',a,len(Lib.Y))
for z,q in hard:
    if time.time()>t0+T: break
    x=team(z,pre+list(q),2,t0+T) or xfer(z,pre+list(q),min(t0+T,time.time()+20),1) or deep(z,pre+list(q),min(t0+T,time.time()+float(ev('DT','45')))); n+=1; cc['깊이 '+(x[0] if x else '?')]+=1; x and done_.append((x[1],x[2]))
    if not x and cc['깊이 ?']<=12: P('  못 풂',SL[z],show(q))
    if x and x[0]=='L': P('  !! 문이 이기는 자리',SL[z],show(q))
    if time.time()-last[0]>30: last[0]=time.time(); P(' ',n,'/',len(hard),dict(cc),f'메모리 {C.mem():.1f}G')
save(); P('끝',dict(cc)); C.stop()
