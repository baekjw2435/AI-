"""lsd.py - 1 증명서 60 - 바탕 살릴단어 글자,.. : 그 단어에 기대는 상자 가운데 주어진 글자의 자리들을 보여준다"""
import sys
W,YS=sys.argv[7].split(','),sys.argv[8].split(','); s=open('lp/climb13.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); cnt={g:len(pf.ws[g]) for g in {gi[w] for w in W}}; D=deps(pf,cnt).tolist(); c=collections.Counter(SL[pf.Y[b]]+'LW'[pf.R[b]] for b in D); print(len(D),c.most_common(25)); inD=set(D)
for y in YS:
    z=[b for b in D if SL[pf.Y[b]]==y[0] and (len(y)<2 or 'LW'[pf.R[b]]==y[1])]; print(y,len(z))
    for b in sorted(z,key=lambda b:len(pf.p[b] or ()))[:14]:
        print('  ',' '.join(B.g[g][0] for g in pf.p[b] or ()),'| 답수',[(B.g[g][0],'기댐' if k in inD else '') for g,k in zip(pf.KD[b][0::2],pf.KD[b][1::2])][:4])
