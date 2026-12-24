"""mkav.py x 1 증명서 0 살릴단어 바탕 : look.py가 쓸 판 정보(남은 수, 묶음 단어, 글자)를 lp/증명서.av.pkl 로 저장"""
import sys
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert0); ws=[w for w in out.split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; pre=collections.Counter(pf.pre); pre.subtract(cnt); av=cap.copy()
for g in pre.elements(): av[g]-=1
pickle.dump(dict(av=av.tolist(),g=[list(x) for x in B.g],src=src,SL=SL,gi=dict(gi)),open(f'lp/{cert0}.av.pkl','wb'))
