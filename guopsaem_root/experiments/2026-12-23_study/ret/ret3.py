import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('ret.py').read())
dead=('둑슨','슨몽','꾼둑'); GA,GB,why=fix({'면','둑'},dead)
def tree(s,who,d,mx=9):
    if who=='B':
        for w in why[s][:2]: print('  '*d+'B',w); tree(w[-1],'A',d+1,mx)
    else:
        if s in '면둑': print('  '*d+'=> A가 '+s); return
        o=[w for w in out[s] if w not in dead]
        if not o: print('  '*d+'A 막힘')
        for w in o: print('  '*d+'A',w); d<mx and tree(w[-1],'B',d+1,mx)
for f in ('면쟁','면긍'): print('---',f,'(문 쓰인 뒤)'); tree(f[-1],'B',1)
print('꽝 나가는',out['꽝'],'쇄 나가는',out['쇄'],'둑',out['둑']); print('꽝 들어옴',[w for w in W if w[-1]=='꽝']); print('쇄 들어옴',[w for w in W if w[-1]=='쇄'])
