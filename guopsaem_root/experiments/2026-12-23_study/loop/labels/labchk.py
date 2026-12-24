"""labchk.py 증명서 씨앗증명서 막은단어,.. 모르는글자 : 이름표 정리 검사.
줄인 판의 증명(증명서 .q에 '쓴 단어'로 적힌 것이 지운 단어)이 온전한 판에서도 같은 답이 되는지 단어표만 보고 확인한다.
씨앗증명서 = 온전한 판에서 '씨앗 글자를 받으면 이긴다'는 상자(보통 검사기로 따로 확인). 이 프로그램은 그 뿌리 상자의 조건이 줄인 판의 어떤 수로도 깨지지 않는지만 본다."""
import sys,lzma,collections
cn,sd,BL,HOLE=sys.argv[1:5]; B=set(BL.split(',')); D=open('dict.txt').read().split(); assert len(D)==2276==len(set(D)) and B<=set(D)
def conv(c):
    o=ord(c)-0xAC00; l,m,t=o//588,o%588//28,o%28
    if l==5: l=11 if m in (2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else 5
    elif l==2 and m in (6,12,17,20): l=11
    return chr(0xAC00+l*588+m*28+t)
SY={w[0] for w in D}|{w[-1] for w in D}|{c for w in D for c in w}; first=collections.defaultdict(list); [first[w[0]].append(w) for w in D]
ALL=set(open(f'lp/{cn}.syl').read().split())|SY; out={s:first[s]+(first[conv(s)] if conv(s)!=s else []) for s in ALL}; src=collections.defaultdict(set); [src[w].add(s) for s in out for w in out[s]]
q=open(f'lp/{cn}.q').read().split(); root,res,U=q[0],q[1],q[2:]; assert len(U)==len(set(U)); U=set(U); print('뿌리',root,res,'지운 단어',len(U),'그중 정말 막은 단어',len(U&B)); assert B<=U,B-U
# 1. 줄인 판에서 닿는 글자(모르는 글자에서 멈춘다)
live={root}; st=[root]; hw=set()
while st:
    for w in out[st.pop()]:
        if w in U: continue
        t=w[-1]
        if t==HOLE: hw.add(w)
        elif t not in live: live.add(t); st.append(t)
LW={w for s in live for w in out[s] if w not in U}; print('산 글자',len(live),'산 단어',len(LW),'모르는 글자로 가는 단어',sorted(hw))
# 2. 씨앗 상자의 조건
G=[l.split() for l in open(f'lp/{sd}.grp')]; S=open(f'lp/{sd}.syl').read().split(); f=next(iter(lzma.open(f'lp/{sd}.cert.xz','rt'))).split('|')[0].split(); z0=S[int(f[1])]; assert f[2]=='1' and z0==HOLE; key={}
for t in f[4:]:
    g,lo,hi=map(int,t.split(',')); hi=len(G[g]) if hi<0 else hi; ws=set(G[g]); b=len(ws&B)
    assert hi>=len(ws)-b, ('씨앗 조건이 더 막힌 단어를 바란다',G[g]) # 지금 남은 수가 위 한계 안
    if lo>0: key[tuple(G[g])]=lo; assert len(ws)-b>=lo
print('씨앗',z0,'열쇠',{k[0]:(v,len(k)) for k,v in key.items()})
# 3. 이름표
lab={z0:'W'}; rk={z0:0}; why={z0:'씨앗'}; n=1; ch=True; bad=[]
while ch:
    ch=False
    for y in sorted(ALL):
        if y in lab or y in live: continue
        o=[w for w in out[y] if w not in B]; g=[w for w in o if lab.get(w[-1])=='L' and not (src[w]&live)]
        if g: lab[y]='W'; why[y]=g[0]
        elif all(lab.get(w[-1])=='W' for w in o): lab[y]='L'; why[y]=f'{len(o)}개 모두'
        elif all(w[-1]==y or lab.get(w[-1])=='W' for w in o) and all(src[w]=={y} for w in o if w[-1]==y): k=sum(w[-1]==y for w in o); lab[y]='LW'[k%2]; why[y]=f'고리 {k}'
        else: continue
        rk[y]=n; n+=1; ch=True
print('이름표 W',sum(v=='W' for v in lab.values()),'L',sum(v=='L' for v in lab.values()))
# 4. 지운 단어는 모두 (살아 있는 글자에서 낼 때) 받는 쪽이 이기는 글자로 간다. 씨앗까지 가는 길에 열쇠가 깨지지 않는다
for w in sorted(U-B):
    s=src[w]&live
    if s and lab.get(w[-1])!='W': bad.append(('이름표 없는 단어를 지웠다',w,sorted(s)))
for w in LW:
    if w[-1]!=HOLE and w[-1] in lab: bad.append(('이름표 있는 글자로 가는 산 단어',w))
hole=set()
for k,lo in key.items():
    a=[w for w in k if w not in B]; e=[w for w in a if src[w]&live]  # 줄인 판에서 낼 수 있는 열쇠
    if len(a)-len(e)<lo:
        if set(e)<=hw: hole|=set(e)
        else: bad.append(('산 단어가 열쇠',k,e))
    # 이름표 길에서 쓰일 수 있는 열쇠: 이름표 글자(씨앗 말고)에서 내는 단어. 한 길에서 한 글자는 한 번만 지난다
    c=[s for s in lab if s!=z0 for w in a if s in src[w] and why[s].startswith('고리')]+[s for s in lab if s!=z0 and not why[s].startswith('고리') and any(s in src[w] for w in a) and (lab[s]=='L' or why[s] in a)]
    if len(a)-len(e)-len(c)<lo and not(e and set(e)<=hw): bad.append(('이름표 길에서 열쇠가 쓰인다',k,c))
    elif c: print('  길에서 쓰일 수 있는 열쇠',k,c,'남는 수',len(a)-len(c),'필요',lo)
    if set(e)<=hw and e and c: bad.append(('모르는 글자 열쇠가 길에서도 쓰인다',k,c))
print('모르는 자리로 다루는 열쇠',sorted(hole),'| 모르는 글자로 가는 단어와 같음',hole==hw)
if hole!=hw: bad.append(('모르는 단어 불일치',hole,hw))
for b in bad[:20]: print('  !!',*b)
print('LABELS OK' if not bad else f'LABELS BAD {len(bad)}')
