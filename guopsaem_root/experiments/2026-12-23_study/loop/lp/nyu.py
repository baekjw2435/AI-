"""nyu.py : 뉘 둘레의 낱말 그래프(이 단계에서 살아 있는 묶음만). 멸·앙으로 들어오는 말과, 릿·엿·춤에서 나가는 말까지"""
import sys,os,collections; sys.path[:0]=['.','lp','cross']; import hl
eng=hl.eng; eng.subprocess.Popen=hl.P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); E=os.environ
use=collections.Counter(E['PRE'].split(',')+E.get('BLK','').split(',')); al=collections.Counter()
for g,ws in enumerate(e.g):
    al[g]=len(ws)
for w in E['PRE'].split(',')+[w for w in E['BLK'].split(',') if w]:
    if w in e.gi: al[e.gi[w]]-=1
S=e.S; out=lambda y:[(ws[0]+(f'x{al[g]}' if al[g]>1 else ''),ws[0][-1] in e.ix) for g,ws in enumerate(e.g) if y in [q if isinstance(q,str) else S[q] for q in eng.acc[ws[0]]] and al[g]>0]
inn=lambda y:[ws[0]+(f'x{al[g]}' if al[g]>1 else '') for g,ws in enumerate(e.g) if ws[0][-1]==y and al[g]>0]
print('acc 예',[ (q if isinstance(q,str) else S[q]) for q in eng.acc[e.g[0][0]]][:4])
for y in '뉘춤볕멸앙릿엿': print(y,'나가는 말',[w for w,_ in out(y)],'| 들어오는 말',inn(y))
for y in ('격','사','괴','고'): pass
seen=set('뉘춤볕멸앙릿엿')
for y in '멸앙릿엿':
    for w,_ in out(y):
        t=w.split('x')[0][-1]
        if t not in seen: seen.add(t); print('  ',y,'->',w,'| 그 뒤',t,[a for a,_ in out(t)][:14])
    for w in inn(y):
        t=w[0]
        if t not in seen: seen.add(t); print('  ',w,'->',y,'| 그 앞',t,'로 들어오는 말',inn(t)[:14])
