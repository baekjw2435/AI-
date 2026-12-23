"""python3 dead.py 입력 출력 "원래 남긴 첫 단어 글자" : 증명서를 고쳐 써서 늘 지는 첫 단어 넷(면플란넬 면후란넬 면벨벳 면흉)을 자유롭게 남긴다. 상태: P(문 안 쓰임: 슨몽·둑슨·몽꾼·넬슨 남음) Q(슨몽 쓰임, 넬슨 남음) K(몽꾼이 쓰인 뒤 네 글자 안) S(둑슨 뒤 슨)"""
import sys,collections; inp,out,XS=sys.argv[1:4]; G=[l.split() for l in open(inp+'.grp')]; Y=open(inp+'.syl').read().split(); gi={w:g for g,ws in enumerate(G) for w in ws}; ix={s:i for i,s in enumerate(Y)}
NEL,NS,SM,DS,MK=gi['면플란넬'],gi['넬슨'],gi['슨몽'],gi['둑슨'],gi['몽꾼']; assert len(G[NS])==len(G[SM])==len(G[DS])==len(G[MK])==1
BE,HU,BJ,PP,HH,XX=[gi[w] for w in ('면벨벳','면흉','벳짚','뽈뽈','홰홰','흉흉')]; assert all(len(G[g])==1 for g in (BE,HU,BJ,PP,HH,XX)); D3={BJ:(1,-1),PP:(1,-1),HH:(1,-1),XX:(1,-1)}
line={}
for l in open(inp+'.cert'):
    if l[0]!='R' and l.strip(): line[int(l.split(None,1)[0])]=l
ST={'P':{SM:(1,-1),DS:(1,-1),MK:(1,-1),NS:(1,-1)},'Q':{SM:(0,0),NS:(1,-1)},'K':{SM:(1,-1),DS:(1,-1),NS:(1,-1)},'S':{SM:(1,-1),NS:(1,-1)}}
for v in ST.values(): v.update(D3)
spec={NS,SM,DS,MK,NEL,BE,HU,*D3}; fo=open(out+'.cert','w'); memo={}; nid=[0]; bad=collections.Counter(); ex={}
def emit(y,r,cs,ks): nid[0]+=1; fo.write(f"{nid[0]} {y} {r} {len(cs)} {' '.join(cs)} |{''.join(f' {g},{b}' for g,b in ks)}\n"); return nid[0]
def con(d): return [f'{g},{lo},{hi}' for g,(lo,hi) in d.items()]
n넬,n슨,n몽=ix['넬'],ix['슨'],ix['몽']
m0=emit(n몽,1,con({SM:(0,0),DS:(1,-1),MK:(1,-1)}),[])                         # 몽: 슨몽 쓰임 → 몽꾼, 꾼둑, 둑슨, 막힘
s0=emit(n슨,0,con({SM:(1,-1),DS:(1,-1),MK:(1,-1)}),[(SM,m0)])
NP=emit(n넬,1,con({NS:(1,-1),SM:(1,-1),DS:(1,-1),MK:(1,-1)}),[(NS,s0)]); NQ=emit(n넬,1,con({NS:(1,-1),SM:(0,0)}),[])
n짚,n벳,n흉=ix['짚'],ix['벳'],ix['흉']; J0=emit(n짚,0,con({PP:(1,-1),HH:(1,-1)}),[]); WB=emit(n벳,1,con({BJ:(1,-1),PP:(1,-1),HH:(1,-1)}),[(BJ,J0)]); WH=emit(n흉,1,con({XX:(1,-1),HU:(0,0)}),[])
def nxt(s,g):
    if g==NS: return 'N'
    if g==SM: return 'Q'
    if s=='P' and g==DS: return 'S'
    if s=='P' and g==MK: return 'K'
    if s=='K' and g==DS: return 'S'
    if s=='K' and Y[tgt(g)] not in '꾼둑슨': return 'X'
    return s
def tgt(g): return ix.get(G[g][0][-1])
def parse(i):
    a,_,k=line[i].partition('|'); a=a.split(); return int(a[1]),int(a[2]),a[4:],[tuple(map(int,t.split(','))) for t in k.split()]
def head(cs,s):
    """특별한 단어 조건을 합친다. 모순이면 None"""
    d=dict(ST[s]); o=[]; nel=None; fre=[]
    for t in cs:
        g=int(t[:t.index(',')])
        if g in spec:
            _,lo,hi=map(int,t.split(','))
            if g in (NEL,BE,HU): 
                if g==NEL: nel=(lo,hi)
                elif hi!=0: bad['조건 이상',G[g][0]]+=1
                fre.append(g); continue
            if g in d:
                l2,h2=d[g]; lo=max(lo,l2); hi=min([h for h in (hi,h2) if h>=0],default=-1)
            if hi>=0 and lo>hi: return None
            d[g]=(lo,hi)
        else: o.append(t)
    return d,o,nel,fre
def build(root,s0_):
    st=[(root,s0_)]
    while st:
        i,s=st[-1]
        if (i,s) in memo: st.pop(); continue
        y,r,cs,ks=parse(i); h=head(cs,s)
        if h is None: memo[i,s]=0; st.pop(); continue
        if y==n넬 and s in 'PQ': memo[i,s]=(NP if s=='P' else NQ) if r==1 else -1; bad['넬 L']+=r==0; st.pop(); continue
        if y==n짚: memo[i,s]=J0 if r==0 else -1; bad['짚 W']+=r==1; st.pop(); continue
        if Y[y] in '뽈홰벳흉': bad['뜻밖',Y[y]]+=1
        d,o,nel,fre=h; need=[]
        for g,b in ks:
            if g in d and d[g][1]==0: continue
            t=nxt(s,g)
            if t in 'NX': bad['상태 '+t,Y[y]]+=1; ex.setdefault((t,Y[y]),(i,s)); continue
            need.append((g,b,t))
        w=[(b,t) for g,b,t in need if (b,t) not in memo]
        if w: st+=w; continue
        k2=[]
        for g,b,t in need:
            m=memo[b,t]
            if m>0: k2.append((g,m))
            else: bad['자식 없음',Y[y],t]+=1
        if nel is not None and nel[1]!=0: bad['넬 조건 이상',nel]+=1
        if Y[y]=='면' and r==0 and ks:
            if s in 'PQ': k2+=[(g,{NEL:NP if s=='P' else NQ,BE:WB,HU:WH}[g]) for g in fre]
            else: bad['면 상태',s]+=1
        memo[i,s]=emit(y,r,con(d)+o,k2); st.pop()
import itertools
NM={'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객','절':'면절정쟁','대':'면대칭'}; A5={NM.get(c,'면'+c) for c in XS}; FW=[w for w in gi if w[0]=='면']; full=[len(w) for w in G]
fr=full[:]
for w in FW:
    if w not in A5: fr[gi[w]]-=1
PRE=sys.argv[4].split() if len(sys.argv)>4 else []
for w in PRE: fr[gi[w]]-=1
root=[]
for i,l in line.items():
    a=l.split(None,4)
    if int(a[1])==ix['면'] and a[2]=='0':
        y,r,cs,ks=parse(i)
        if all(int(lo)<=fr[int(g)] and (int(hi)<0 or fr[int(g)]<=int(hi)) for g,lo,hi in (t.split(',') for t in cs)): root.append(i)
print('뿌리',root[:3],flush=True); build(root[0],'P'); fo.close()
print('새 상자',nid[0],'상태별',collections.Counter(s for (i,s),v in memo.items() if v),'이상',dict(bad),{k:v for k,v in list(ex.items())[:5]})
import shutil
for e in ('grp','syl'): shutil.copy(inp+'.'+e,out+'.'+e)
keep=A5|{'면플란넬','면후란넬','면벨벳','면흉'}; open(out+'.q','w').write('면 L '+' '.join([w for w in FW if w not in keep]+PRE)+'\n')
