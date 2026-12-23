"""move.py 이름 일꾼수 증명서 총초 새증명서 바탕 "더쓴단어,.." "되살릴단어,.." : 증명서의 뿌리 글자를 그대로 두고, 쓴 단어가 달라진 자리로 증명을 옮긴다."""
import sys
s=open('lp/climb6.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); pf=parse(cert0); more=[w for w in sys.argv[7].split(',') if w]; back=[w for w in (sys.argv[8] if len(sys.argv)>8 else '').split(',') if w]; assert all(w in pf.U for w in back)
U=[w for w in pf.U if w not in back]+more; pre=[gi[w] for w in U if w in gi]; C=Cores(pf,bytearray(len(pf.Y))); EXT=pf; P('불러옴',cert0,len(pf.Y),pf.y,pf.r,'막음',pf.nblk,'더 쓴',more,'되살림',back)
x=repair(pf,None,t0+T,0,'옮기기',mv=pre)
if x and x[1]>=0:
    P('답',x[0]); nw=build(dump(pf,(x[1],x[2])),pf.y,U,x[0],True); p=write(nw,out); P('저장',out,'상자',len(nw.Y),p.communicate()[0].strip())
else: P('답',x and x[0] or '?')
C.stop()
