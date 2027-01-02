import json,math,glob,collections
g=lambda v:math.exp(sum(map(math.log,v))/len(v)) if v else float('nan')
rd=lambda f:[json.loads(l) for l in open(f)]
for kind in('han','gue'):
    J=[(r,c) for f in sorted(glob.glob(f'em_{kind}_*.js')) for r,c in zip(rd(f),rd(f.replace('em_','cx_')),strict=True)]; assert all((r['sd'],r['s'],r['n'],r['full']['답'])==(c[1],c[2],c[3],c[7]) for r,c in J); print(kind,'판',len(J),'지금 계산기 못 풂',sum(c[4] not in 'WL' for r,c in J)); J=[(r,c) for r,c in J if c[4] in 'WL']
    bad=sum((c[4]=='W')!=(r['full']['답']=='상대승') for r,c in J); print(kind,'견준 판',len(J),'답 어긋남',bad,'| 평균 자리 온전히',round(g([r['full']['자리'] for r,c in J])),'가장 적은 단어',round(g([r['min']['자리'] for r,c in J])),'지금 계산기',round(g([max(1,c[5]) for r,c in J])),'| 평균 초',round(g([max(.001,r['full']['초']) for r,c in J]),3),round(g([max(.001,r['min']['초']) for r,c in J]),3),round(g([max(.001,c[6]) for r,c in J]),4))
    K={(r['sd'],r['s'],r['n']):(r,c) for r,c in J}; st=(508 if kind=='han' else 1733)*.059; q=collections.defaultdict(list)
    L=[(r,c) for r,c in J]
    for (a,ca),(b,cb) in zip(L,L[1:]):
        if a['sd']==b['sd'] and a['s']==b['s'] and b['k']==a['k']+1 and ca[8]==cb[8]: q['온전히'].append(b['full']['자리']/a['full']['자리']); q['가장 적은 단어'].append(b['min']['자리']/a['min']['자리']); q['지금 계산기'].append(max(1,cb[5])/max(1,ca[5]))
    print('   한 걸음 배수',{k:(round(g(v),2),len(v)) for k,v in q.items()})
