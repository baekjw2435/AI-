from real import *
import sys
rec=[l.split() for l in open('../c/rec.txt') if l.strip()]
top=rec[2][1].split(',')
def lab_of(words,y,strict=True):
    w={}; p=Pos(words); lab,R=p.label(ix[y],w,strict); return p,lab,R,w
for extra in ([],['못둑'],['눅십'],['눅십','섭육십'],['못둑','둑슨','슨몽']):
    for st in (True,False):
        p,lab,R,w=lab_of(top+extra,'톱',st); print('톱 + 쓴 것',extra,'엄격' if st else '보통','지킴',p.guard(),'톱',lab.get(ix['톱']),w.get(ix['톱']),'못이 산 길',MT in R and MT not in lab)
# 9자리: 못둑 뒤에 바뀌는 이름표
for l in open('../c/left3.txt'):
    a,b=l.split(); y=a[0]; p,lab,R,w=lab_of(b.split(','),y); n=p.n; ub=list(n)
    for k in (gD,gS,gM): ub[k]=max(0,ub[k]-1)
    lT,RT=ilabel(ub,ub,MO,{KW:1}); ch=[SL[s]+'LW'[lab[s]]+'LW'[lT[s]] for s in lab if s in lT and lab[s]!=lT[s]]
    print(a,'바뀜',ch,'주 세계 못으로',[nm(k) for k in INN[MT] if n[k] and any(t in R and t not in lab for t in src[k])],'십으로',[nm(k) for k in INN[ix['십']] if n[k] and any(t in R and t not in lab for t in src[k])],'못 이름표',lab.get(MT))
# 팡
for ws in (['톤팡질팡'],['톤팡질팡','겅궤','죽궤'],['톤팡질팡','궤팡'],['톤팡질팡','틀가락','틀톱','틀기름']):
    base=rec[5][1].split(','); q=base+[w for w in ws if w not in base]
    for st in (True,False):
        p,lab,R,w=lab_of(q,'팡',st); inn=[nm(k) for k in INN[ix['팡']] if p.n[k] and any(t!=ix['팡'] and t in R and t not in lab for t in src[k])]
        print('팡',ws,'엄격' if st else '보통',lab.get(ix['팡']),'산 채로 팡에 오는 단어',inn)
