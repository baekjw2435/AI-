"""labchk2.py 증명서 모르는글자 : 막은 단어 0개. '모르는 글자를 받은 쪽은 언제나 이긴다'만 가정하고, 증명서에서 지운(쓴 단어로 적은) 단어가 모두 이름표로 설명되는지 단어표만 보고 확인한다."""
import sys,lzma,collections
cn,HOLE=sys.argv[1:3]; B=set(); sd=None; D=open('dict.txt').read().split(); assert len(D)==2276==len(set(D)) and B<=set(D)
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
# 2. 씨앗 대신 가정: 모르는 글자를 받은 쪽은 언제나 이긴다
z0=HOLE; key={}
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
