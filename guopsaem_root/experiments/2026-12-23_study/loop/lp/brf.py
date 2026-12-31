"""brf.py 이름 바탕 길목 초 : 외길(LN) 뒤에서 모르는 답만 따라 무작위로 내려가며, 깊이마다 모르는 답의 수와 어디서 끝나는지 잰다. 남은 나무의 크기 어림(곱의 평균)도 적는다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','42')); rn=np.random.default_rng(int(os.environ.get('SD','1')))
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
x=int(NM); LN=[e.gi[t] for t in os.environ['LN'].split(',')]; b0=pre+[int(t) for t in path(x)]+LN; T0=time.time(); memo={}; B=collections.defaultdict(list); sizes=[]; ends=collections.Counter(); W_=collections.Counter(); Yc=collections.defaultdict(list); nw=0
def ex(y,b):
    k=(y,tuple(sorted(b)))
    if k not in memo:
        o_=[(g,ask(to[g],b+[g],LM,1)[0]) for g in kids(y,b)]; memo[k]=('W',[]) if any(q=='L' for g,q in o_) else (('L',[]) if all(q=='W' for g,q in o_) else ('?',[g for g,q in o_ if q!='W']))
    return memo[k]
while time.time()-T0<PT:
    b=list(b0); y=to[LN[-1]]; d=0; prod=1.; tot_=1.; nw+=1
    while time.time()-T0<PT:
        v,u=ex(y,b)
        if v!='?': ends[d]+=1; sizes.append(tot_); break
        B[d].append(len(u)); Yc[Sy[y]].append(len(u)); prod*=len(u); tot_+=prod; g=u[rn.integers(len(u))]; W_[nm(g)]+=1; b=b+[g]; y=to[g]; d+=1
print('내려가기',nw,'본 자리',len(memo),'풀린 자리',sum(v!='?' for v,_ in memo.values()),'끝난 깊이',sorted(ends.items())); print('깊이마다 모르는 답 평균',[(d,round(float(np.mean(q)),2),len(q)) for d,q in sorted(B.items())]); print('나무 크기 어림',sorted(round(s) for s in sizes)[-5:],'평균',round(float(np.mean(sizes))) if sizes else '-')
print('글자마다',sorted(((k,round(float(np.mean(v)),1),len(v)) for k,v in Yc.items()),key=lambda t:-t[2])[:26]); print('쓰인 말 종류',len(W_),' '.join(f'{k}{v}' for k,v in W_.most_common(60))); w.close()
