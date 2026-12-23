import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('ret.py').read())
dead=('둑슨','슨몽','꾼둑','둑지꽝','꽝꽝','꽝쇄')
GA,GB,why=fix({'면'},dead); print('쇄',GB.get('쇄'),why.get('쇄')); print('A에게 주면 되는 글자',' '.join(f'{s}{GA[s]}' for s in sorted(GA,key=GA.get))); print('B가 되돌리는 첫 단어',[w for w in FW if w[-1] in GB])
def tree(s,who,d,mx=9):
    if who=='B':
        for w in why[s][:3]: print('  '*d+'B',w); tree(w[-1],'A',d+1,mx)
    else:
        if s=='면': print('  '*d+'=> A가 면'); return
        o=[w for w in out[s] if w not in dead]
        if not o: print('  '*d+'A 막힘')
        for w in o: print('  '*d+'A',w); d<mx and tree(w[-1],'B',d+1,mx)
if '쇄' in GB: tree('쇄','B',1)
