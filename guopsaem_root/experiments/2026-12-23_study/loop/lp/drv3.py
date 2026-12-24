"""drv3.py 이름 일꾼수 옛증명 초 새증명서 바탕 : drv2 + 길잡이 상자에 조건을 붙이고(비슷한 상자 찾기), XH=증명이름,.. 다른 바탕의 증명도 길잡이로 싣는다(coreP13).
환경 WORD=되살릴 단어, DIRECT=바로 풀 글자, XH, SAVE, LIB"""
import sys,signal
s=open('lp/drv2.py').read(); i=s.index("    with open('lp/'+nm+'.hint'"); j=s.index("    EXT=Proof(); EXT.Y=[]; EXT.R=[]"); s=s[:i]+"    hint()\n"+s[j:]
def hint():
    """길잡이 파일: 줄마다 '글자 답 수의수 (무리 자식)* 조건수 (무리 아래 위)*'. 되살릴 단어의 조건은 뺀다"""
    wg={gi[w] for w in wd if w in gi}; out=[]; 
    for i in range(len(P0.Y)):
        k=P0.KD[i]; cs=[c for c in struct.unpack(f'<{len(P0.CS[i])//4}I',P0.CS[i]) if (c&0xffff) not in wg]
        out.append(f"{P0.Y[i]} {P0.R[i]} {len(k)//2} {' '.join(map(str,k))} {len(cs)} "+' '.join(f"{c&0xffff} {c>>16&255} {-1 if c>>24==255 else c>>24}" for c in cs))
    for cn in ev('XH','').split(','):
        if not cn: continue
        G2=[l.split() for l in open(f'lp/{cn}.grp')]; S2=open(f'lp/{cn}.syl').read().split(); ded=set(open(f'lp/{cn}.q').read().split()[2:])
        mg=[next((gi[w] for w in g if w in gi and w not in ded),next((gi[w] for w in g if w in gi),-1)) for g in G2]; dg=[all(w in ded for w in g) for g in G2]; my=[B.ix.get(x,-1) for x in S2]; rows=[]; ix={}; o=len(out)
        for l in lzma.open(f'lp/{cn}.cert.xz','rt'): h,k=l.rstrip('\n').split('|',1); f=h.split(); ix[f[0]]=o+len(rows); rows.append((f,k))
        for f,k in rows:
            K=[]
            for t in k.split(): g,c=t.split(','); K+=[mg[int(g)],ix[c]]
            cs=[]
            for c in f[4:]:
                g,lo,hi=map(int,c.split(','))
                if dg[g] or mg[g]<0 or mg[g] in wg: continue
                if hi>=0 and len([w for w in G2[g] if w in ded]): continue # 판이 달라 수가 어긋날 수 있는 무리
                cs+=[mg[g],lo,hi]
            out.append(f"{my[int(f[1])]} {int(f[2])&1} {len(K)//2} {' '.join(map(str,K))} {len(cs)//3} {' '.join(map(str,cs))}")
        P('길잡이 더함',cn,len(rows))
    with open('lp/'+nm+'.hint','w') as f: f.write(f'{len(out)}\n'+'\n'.join(out)+'\n')
exec(s)
