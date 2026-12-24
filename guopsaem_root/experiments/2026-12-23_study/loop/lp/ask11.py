"""ask4.py 이름 일꾼수 증명서 총초 - 바탕파일 : 한 단어만 살리고 나머지 거점 단어를 막은 판에서 몇 자리를 묻는다.
물음은 표준입력: "글자 쓴단어,.. | 살릴단어,.. | 막기(all 또는 cur) | 초" """
import sys,os
s=open('lp/climb11.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); EXT=pf; P('불러옴',len(pf.Y),pf.nblk)
Q=[l.strip() for l in sys.stdin if l.strip()]; last=None
def wid(ws): return [gi[w] for w in ws]
for l in Q:
    a,al,md,sec=[x.strip() for x in l.split('|')]; y,us=(a.split()+[''])[:2]; us=[w for w in us.split(',') if w]; al=[w for w in al.split(',') if w]
    if al!=last:
        if last is not None: C.stop()
        cnt={g:len(pf.ws[g]) for g in {gi[w] for w in al if w in pf.U}}; skip=bytearray(len(pf.Y))
        if cnt:
            for b in deps(pf,cnt).tolist(): skip[b]=1
        C=Cores(pf,skip); last=al
    bl=[w for w in (CAND if md=='all' else pf.U) if w in gi and w not in al and w not in us]; t=time.time()
    x=team(B.ix[y],wid(us)+wid(bl),float(sec),t0+T); P(f'{y} ← {" ".join(us)} | 살림 {",".join(al)} | 막음 {md} {len(bl)} →',x[0] if x else '?',f'{time.time()-t:.1f}초')
C.stop()
