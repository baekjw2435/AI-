"""e34.py 이름 뿌리 쓴단어,.. 이름표(꽝W,둑L..) : 한 번 문 규칙으로 얻은 줄인 판을, 값싼 규칙(R1,R2)만으로 똑같이 만들려면 어떤 단어를 막아야 하는지 구해 lp/이름.e에 적는다(이름표 글자로 가는 산 단어도 함께)"""
import sys; sys.path.insert(0,'lp'); from red10 import *
nm,r,E0=sys.argv[1],sys.argv[2],[w for w in sys.argv[3].split(',') if w]; lab0={t[0]:t[1] for t in sys.argv[4].split(',') if t} if len(sys.argv)>4 else {}
b=red4(r,E0,lab0); T={s for s,v in b['why'].items() if '한 번' in str(v) or '두 번' in str(v)}|{s for s,v in lab0.items() if v=='W'}; dl={w for k in b['why'] if str(k).startswith('지움 ') for w in k[3:].split(',')}
E=set(dl)
while True:
    a=red4(r,E0+sorted(E),{},None,()); L=a['words']; n={w for w in L if w[-1] in T and any(s in a['live'] and s not in T for s in SRC[w])}
    if n<=E: break
    E|=n
print(nm,'줄인 판',len(b['live']),len(b['words']),'답',b['ans'],'| 막을 단어',len(E),sorted(E)); print('  값싼 규칙만으로',len(a['live']),len(L),'차이',sorted(L-b['words'])[:12],sorted(b['words']-L)[:12]); print('  이름표',' '.join(f"{k}{b['lab'].get(k,'?' if k in b['live'] else '-')}" for k in '둑꽝쇄못꾼춤몽락낙톤팡궤틀름면겅뚱슴뻑현홍삭형'))
open(f'lp/{nm}.e','w').write(','.join(sorted(E)))
