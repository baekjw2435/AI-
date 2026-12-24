"""ply.py 뿌리 쓴단어,.. 이름표 [깊이2] : 받은 쪽의 수마다 줄인 판 크기와 상대의 산 답 수를 재어 작은 순서로 보여 준다. 이름표만으로 답이 나오면 그 답도"""
import sys; sys.path.insert(0,'lp'); from red10 import *
r,E,lab=sys.argv[1],[w for w in sys.argv[2].split(',') if w],{t[0]:t[1] for t in sys.argv[3].split(',') if t}
def ev(s,U):
    if s in lab: return lab[s],0,0,0,[]
    b=red4(s,U,lab); return b['ans'],len(b['live']),len(b['words']),sum(1 for w in b['words'] if s in SRC[w]),[w for w in b['words'] if s in SRC[w]]
b=red4(r,E,lab); mv=[w for w in b['words'] if r in SRC[w]]; R=[]
for m in mv:
    a,l,w,k,rep=ev(m[-1],E+[m]); R.append((0 if a=='L' else 1,w,m,a,l,k,rep))
R.sort(); print('뿌리',r,'답',b['ans'],'판',len(b['live']),len(b['words']))
for _,w,m,a,l,k,rep in R[:22]: print(f"  {m} 답 {a} 판 {l}/{w} 상대 수 {k}",rep[:9])
