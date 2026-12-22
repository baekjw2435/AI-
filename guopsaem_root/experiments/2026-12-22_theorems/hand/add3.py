from add2 import *
base=[w for w in F if w not in X]
cur=list(base)
for grp in (['격쇄','견본쇄','견쇄','곽인쇄','륜전인쇄','맹인인쇄','억쇄','엿쇄','청쇄'],['또꼬냥꽝','또꼬망꽝','멩꽝','푼체꽝','학산꽝'],['춤알못'],['면플란넬','면후란넬'],['첩운'],['객창'],['균핵']):
    r=rs(cur+grp,'1',9); ok=r.startswith('restricted L'); print(len(cur)+len(grp),grp,r,'KEEP' if ok else 'drop',flush=True)
    if ok: cur+=grp
print(len(cur), 'missing from full:',sorted(set(F)-set(cur)))
open('L_big.txt','w').write('\n'.join(sorted(cur))+'\n')
