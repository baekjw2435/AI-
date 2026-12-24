"""loop1.py 바탕(지운 단어 목록) 뿌리 [되살릴단어,..] : 줄인 판에서 산 글자·산 단어를 세고, '한 번만 들어올 수 있는 글자 + 안 쓴 겹말' 규칙이 걸리는 글자를 찾는다"""
import sys,collections
D=open('dict.txt').read().split()
def conv(c):
    o=ord(c)-0xAC00; l,m,t=o//588,o%588//28,o%28
    if l==5: l=11 if m in (2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else 5
    elif l==2 and m in (6,12,17,20): l=11
    return chr(0xAC00+l*588+m*28+t)
first=collections.defaultdict(list); [first[w[0]].append(w) for w in D]
SY={w[0] for w in D}|{w[-1] for w in D}; out={s:first[s]+(first[conv(s)] if conv(s)!=s else []) for s in SY}
def load(p):
    if p.endswith('.q'): return set(open(p).read().split()[2:])
    U=set()
    for t in open(p).read().replace('\n',',').split(','):
        if t[:1]=='%': pre=t[1:].split('.'); U|={('면'+x) for x in pre}
        elif t: U.add(t)
    return U
if __name__=='__main__':
    U=load(sys.argv[1]); root=sys.argv[2]; R=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set(); print('목록',len(U),'사전에 없는 것',[w for w in U if w not in D][:5]); U-=R
    live={root}; st=[root]
    while st:
        for w in out[st.pop()]:
            if w not in U and w[-1] not in live: live.add(w[-1]); st.append(w[-1])
    L=[w for s in live for w in out[s] if w not in U]; print('산 글자',len(live),'산 단어',len(set(L)))
    inn=collections.defaultdict(set); [inn[w[-1]].add(w) for w in L]
    for s in sorted(live):
        lo=[w for w in out[s] if w not in U and w[-1]==s]; o=[w for w in inn[s] if w not in lo]
        if lo or s in '팡톤촉킬락현': print(s,'겹말',lo,'들어옴',len(o),sorted(o)[:8],'나감',len([w for w in out[s] if w not in U])-len(lo),[w for w in out[s] if w not in U and w not in lo][:8])
