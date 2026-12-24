"""bw.py 이름 뿌리 쓴단어,.. [둑이름표=W] : 넓힌 한 번 문 규칙으로 줄인 판. '이기는 글자(이름표 W)로 가는 단어'와 지운 겹말만 막을 단어로 lp/이름.u에 적는다(내면 이기는 단어는 산 채로 둔다)"""
import sys; sys.path.insert(0,'lp'); from red10 import *
nm,r,E=sys.argv[1],sys.argv[2],[w for w in sys.argv[3].split(',') if w]; dk=sys.argv[4] if len(sys.argv)>4 else 'W'
b=red4(r,E,{'둑':dk} if dk!='-' else {}); lv=b['live']|{r}; print(nm,'산 글자',len(b['live']),'산 단어',len(b['words']),'답',b['ans'],'못','산' if '못' in b['live'] else b['lab'].get('못'),'둑','산' if '둑' in b['live'] else b['lab'].get('둑'),'꽝','산' if '꽝' in b['live'] else b['lab'].get('꽝'))
W0=set(w for g in open('lp/ha_17.grp') for w in g.split()); full=red4(r,[],{'둑':dk} if dk!='-' else {},None,())['lab']; dead={w for w in D if w not in b['words'] and w not in E and b['lab'].get(w[-1])!='L' and full.get(w[-1])!='L' and out.get(w[-1])}
if b['lab'].get('둑')=='W': dead|={w for w in out['둑']}
used=[w for w in E if w in W0]+sorted(w for w in dead if w in W0); print('막을 단어',len(dead),'그 가운데 바탕에 이미 없는 것',len([w for w in dead if w not in W0]),'쓴 단어',len(E)); open(f'lp/{nm}.u','w').write(','.join(used))
