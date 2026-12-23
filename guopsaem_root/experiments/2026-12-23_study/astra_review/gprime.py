"""G' = '몽으로 들어가는 쪽이 진다'로 고친 판. 17개 첫 단어 증명서(꾼둑·꾼둑꾼둑이 쓰인 판, 상자 510,404개)를 G'로 옮긴다.
옮기는 규칙: 꾼·둑·슨·몽·셸 상자는 버리고(상수), 나머지 상자의 '꾼둑 묶음 0' 조건을 '몽으로 들어오는 단어 전부 쓰임 + 둑슨 남음'으로 바꾼다.
G'에서 네 글자의 값: 몽=승(들어간 쪽이 짐) → 슨(슨몽뿐)=패 → 둑(둑슨)=승 → 꾼(둑으로만)=패. 원래 증명서가 쓴 상수와 같다."""
import sys
src,grp,syl,o=sys.argv[1:5]; G=[l.split() for l in open(grp)]; S=open(syl).read().split(); gi={w:g for g,ws in enumerate(G) for w in ws}
W=[w for ws in G for w in ws]; ent=sorted({gi[w] for w in W if w[-1]=='몽'}); kk=gi['꾼둑']; C={str(S.index(y)) for y in '꾼둑슨몽셸'}
for g in ent: assert all(w[-1]=='몽' for w in G[g])
drop=n=need=0; f=open(o+'.cert','w'); lows={}
for l in open(src):
    if l[0]=='R' or not l.strip(): continue
    a,_,k=l.rstrip('\n').partition('|'); a=a.split()
    if a[1] in C: drop+=1; continue
    cs=[]
    for x in a[4:]:
        g,lo,hi=map(int,x.split(','))
        if g==kk: assert (lo,hi)==(0,0); continue
        if g in ent:
            if lo>0: need+=1; lows[G[g][0]]=lows.get(G[g][0],0)+1
            continue
        cs.append((g,lo,hi))
    have={g for g,_,_ in cs}; ds=gi['둑슨']
    cs=[(g,max(lo,1),hi) if g==ds else (g,lo,hi) for g,lo,hi in cs]+([] if ds in have else [(ds,1,-1)])+[(g,0,0) for g in ent]
    f.write(' '.join([a[0],a[1],a[2],str(len(cs))]+[f'{g},{lo},{hi}' for g,lo,hi in cs])+' |'+k+'\n'); n+=1
f.close(); open(o+'.q','w').write('면 L '+' '.join(w for w in W if w[-1]=='몽')+'\n'); print('상자',n,'버린',drop,'몽 입구 단어가 남아 있기를 요구한 상자',need,lows)
