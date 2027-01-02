import json,glob,math,collections
g=lambda v:math.exp(sum(map(math.log,v))/len(v)) if v else float('nan'); med=lambda v:sorted(v)[len(v)//2] if v else None
EX=[json.loads(l) for f in sorted(glob.glob('ex_*.js')) for l in open(f)]; EM=[json.loads(l) for f in sorted(glob.glob('em_*.js')) for l in open(f)]
ok=lambda r,k:k in r and r[k]['답']!='모름' and not('더할단어없음'==r[k].get('말'))
for kind in('han','gue'):
    X=[r for r in EX if r['kind']==kind]; s=[r for r in X if r.get('turn') is not None]; print('==',kind,'판',len(X),'온전히 풀린 판',len(s))
    for k in('hist','hist2','whole','last','rand','known'):
        b=[r for r in s if k in r]; w=[r for r in b if r[k]['답']=='우리승']; print('  ',k,'풀림',len(w),'/',len(b),'자리 배수(온전히 풀기 대비, 풀린 것만)',round(g([r[k]['자리']/r['full']['자리'] for r in w]),2),'준단어',med([r[k]['준단어'] for r in w]))
    u=[r for r in X if r.get('turn') is None and 'full' in r]; print('   온전히 못 푼 판',len(u),'그중 hist 풀림',sum(r['hist']['답']!='모름' for r in u),'hist2',sum(r['hist2']['답']!='모름' for r in u),'whole 풀림',sum(any(r.get('whole'+t,{}).get('답')=='우리승' for t in '01') for r in u))
    M=[r for r in EM if r['kind']==kind]; print('   유리한 조건 판',len(M),'다 지워 본 판',sum(r['min끝'] for r in M))
    if M:
        print('     온전히/hist/배운단어만/지울수있는만큼지움 자리',*(round(g([r[k]['자리'] for r in M])) for k in('full','hist','base','min')),'| batch 풀림',sum(r['batch']['답']=='우리승' for r in M),'배수',round(g([r['batch']['자리']/r['full']['자리'] for r in M if r['batch']['답']=='우리승']),1))
        print('     전략 단어',med([r['hist'].get('전략',0) for r in M]),'→',med([r['min'].get('전략',0) for r in M]),'한판 최대',med([r['min'].get('한판',0) for r in M]),'기억 최대',med([r['min'].get('기억',0) for r in M]),'기억 평균',round(sum(r['min'].get('기억평균',0) for r in M)/len(M),2))
    P=collections.defaultdict(dict); last=None; c=0
    for r in M:
        if last and not(r['s']==last['s'] and r['n']>last['n'] and r['sd']==last['sd']): c+=1
        P[c][r['k']]=r; last=r
    for k in('full','hist','base','min'):
        q=[d[a+1][k]['자리']/d[a][k]['자리'] for d in P.values() for a in d if a+1 in d]; print('     한 걸음(5.9%) 늘 때 배수',k,round(g(q),2),'표본',len(q))
