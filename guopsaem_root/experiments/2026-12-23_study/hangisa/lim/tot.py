# 총시간: 고르기·되풀이·실패한 시도까지 넣고, 못 푼 판도 한도만큼 넣는다. 이기는 쪽을 미리 모르면 양쪽을 다 해야 하므로 두 배도 적는다
import json,glob
for kind in('han','gue'):
    X=[json.loads(l) for f in glob.glob(f'ex_{kind}_*.js') for l in open(f)]; s=[r for r in X if r.get('turn') is not None and 'whole' in r]; u=[r for r in X if r.get('turn') is None]
    print(kind,'ex 온전히 풀린 판',len(s),'온전히',round(sum(r['full']['초'] for r in s),1),'초 | 하나씩(진 길 전체)',round(sum(r['whole']['초'] for r in s),1),'풀림',sum(r['whole']['답']=='우리승' for r in s),'| 마지막 자리만',round(sum(r['last']['초'] for r in s),1),'풀림',sum(r['last']['답']=='우리승' for r in s),'| 아무거나',round(sum(r['rand']['초'] for r in s),1),'풀림',sum(r['rand']['답']=='우리승' for r in s),'|| 온전히 못 푼 판',len(u),'새 방법으로 풀림',sum(any(r.get('whole'+t,{}).get('답')=='우리승' for t in '01') for r in u))
    M=[json.loads(l) for f in glob.glob(f'em_{kind}_*.js') for l in open(f)]; w=[r for r in M if r['batch']['답']=='우리승']
    print('   em 판',len(M),'온전히',round(sum(r['full']['초'] for r in M),1),'초 | 여러 개씩',round(sum(r['batch']['초'] for r in M),1),'초 풀림',len(w),'준 단어 가운데값',sorted(r['batch']['준단어'] for r in w)[len(w)//2],'필요했던 단어',sorted(r['min'].get('전략',0) for r in w)[len(w)//2],'고르는 데 든 비율',round(sum(r['batch']['고르는초'] for r in M)/sum(r['batch']['초'] for r in M),2))
