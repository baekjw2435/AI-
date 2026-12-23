import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('ret.py').read())
dead=('둑슨','슨몽','꾼둑')
for nm,goal,d in (('문 뒤, 목표 면+둑',{'면','둑'},dead),('문 뒤, 목표 면+둑+춤',{'면','둑','춤'},dead),('진짜 판, 목표 면+둑',{'면','둑'},()),('진짜 판, 목표 면+짚(늘 짐)',{'면','짚'},())):
    GA,GB,why=fix(goal,d); print('==',nm,'| A에게 주면 되는 글자',sorted(GA,key=GA.get))
    for w in FW: print('  ',w,GB.get(w[-1]),'|',why.get(w[-1],[])[:8])
# 되돌리기 나무: 각 첫 단어마다 A가 고를 수 있는 갈래와 드는 단어
GA,GB,why=fix({'면'})
def tree(s,who,d,p):
    if who=='B':
        for w in why[s][:4]: print('  '*d+'B',w); tree(w[-1],'A',d+1,p)
    else:
        if s=='면': return
        o=out[s]
        if not o: print('  '*d+'A 낼 단어 없음')
        for w in o: print('  '*d+'A',w); d<5 and tree(w[-1],'B',d+1,p)
for f in ('면긍','면혜','면접시험','면착'): print('---',f); tree(f[-1],'B',1,())
