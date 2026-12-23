"""필승법 좁히기: 온전한 a형에서 B가 이긴다고 보는 자리 하나를 놓고, B가 못 쓰는 단어를 계속 늘린다. 못 이기게 되면(어림) 되돌리고, 모름이면 막은 채 둔다. 'B 승'이 나오면 끝(막은 것이 있어도 진짜 증명).
narrow.py 이름 씨앗 총초 시험초 "쓴단어>글자:차례" [시작 막음 파일]"""
import sys,time,random,json; sys.path[:0]=['lp']; from role import *
name,seed,TT,t1,q=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; rnd=random.Random(seed); a,y=q.split('>'); y,b=y.split(':'); used=[w for w in a.split(',') if w]; b=int(b=='B'); t0=time.time(); u0=set(NM+G)
al=[w for w in WW if w not in u0 and w not in used]; ban=set(json.load(open(sys.argv[6]))) if len(sys.argv)>6 else set(); need=set(); cnt=collections.Counter()
def test(bw,t):
    R=Role('',bw,tt=8,live=150000,opts=f'NOISE 3;SEED {rnd.randrange(1,10**6)}'); r=R.ask(used,y,b,t); R.p.kill(); R.p.wait(); R.p.stdin.close(); R.p.stdout.close(); cnt[r]+=1; test.n=R.nodes; test.s=R.sec; return r
def done(bw,how):
    json.dump(sorted(bw),open(f'lp/{name}.ban','w'),ensure_ascii=False); print('*** B 승! 막은 단어',len(bw),'/',len(al),how,'%.1f초'%test.s,'노드',test.n,'(모두 %.0f초)'%(time.time()-t0),flush=True); sys.exit()
def grp_units(kind):
    d=collections.OrderedDict()
    for w in al:
        if w not in ban: d.setdefault(w[-1] if kind=='to' else (w[0],w[-1]) if kind=='pair' else w,[]).append(w)
    U=[(k,ws) for k,ws in d.items() if not (set(ws)&need)] if kind!='to' else [(k,ws) for k,ws in d.items() if k not in need]; rnd.shuffle(U); return U
r=test(ban,t1); print('처음',r,'%.1f초'%test.s,flush=True)
if r=='B': done(ban,'처음')
for kind in ('to','pair','pair'):
    st=[]; U=grp_units(kind); k=max(1,len(U)//12); st=[U[i:i+k] for i in range(0,len(U),k)][::-1]; lt=time.time()
    while st:
        if time.time()-t0>TT: break
        B=st.pop(); add={w for _,ws in B for w in ws}; r=test(ban|add,t1)
        if r=='B': done(ban|add,kind)
        if r=='?': ban|=add
        elif len(B)==1: need.add(B[0][0]) if kind=='to' else need.update(B[0][1])
        else: h=len(B)//2; st+= [B[h:],B[:h]]
        if time.time()-lt>30: lt=time.time(); print('%5.0f초'%(time.time()-t0),kind,'막은 단어',len(ban),'/',len(al),'꼭 필요',len(need),dict(cnt),'남은 묶음',len(st),flush=True); json.dump(sorted(ban),open(f'lp/{name}.ban','w'),ensure_ascii=False)
    print('-- 끝',kind,'막은 단어',len(ban),'/',len(al),'꼭 필요',len(need),dict(cnt),'%.0f초'%(time.time()-t0),flush=True)
json.dump(sorted(ban),open(f'lp/{name}.ban','w'),ensure_ascii=False)
for t in (10,40):
    if time.time()-t0<TT+60:
        r=test(ban,t); print('마지막 %d초 시험'%t,r,'노드',test.n,flush=True)
        if r=='B': done(ban,'마지막')
        if r=='A': break
