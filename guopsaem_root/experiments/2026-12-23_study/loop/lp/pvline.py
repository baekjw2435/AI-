"""pvline.py 이름 바탕 글자 : 가장 싼 증명의 큰 줄기. 이김 쪽은 고른 답 옆에 다음 답들의 값, 짐 쪽은 남은 답들의 값을 함께 보인다"""
import sys,os; sys.argv=sys.argv[:4]+['1']; exec(open('lp/tview.py').read().split("if __name__")[0])
xs=sorted((two(x)[int(R[x])],x) for x in spl if x<n0 and V[x]<0 and L[x] and e.S[Y[x]] in G)[:int(os.environ.get('N','2'))]
H=dict(zip(d['hfk'].tolist(),d['hfv'].tolist())); TX=d['xtr']
for v,x in xs:
    print('■',e.S[Y[x]],'LW'[R[x]],'짐 %.1f 이김 %.1f'%two(x),'나눔',sub(x),'|',' '.join(e.g[g][0] for g in path(x))[-60:]); g=int(R[x]); y=x
    # 가장 싼 증명의 갈래 수
    def lv(z,g):
        if V[z]>=0: return []
        if z not in spl: return [two(z)[g]]
        q=[w for w in K(z) if V[w]<0]
        return lv(min(q,key=lambda w:two(w)[0]),0) if g else [a for w in q for a in lv(w,1)]
    a=sorted(lv(x,g),reverse=True); print('   싼 증명의 갈래',len(a),'큰 것부터',[round(v,1) for v in a[:14]],'합',round(sum(a),1))
    for _ in range(60):
        if y not in spl: print('   갈래',two(y),[round(v,1) for v in H.get(y,[])],'쓴 시간',round(float(TX[y-n0]),3)); break
        q=[w for w in K(y) if V[w]<0]
        if not q: break
        if g: q.sort(key=lambda w:two(w)[0]); print('   이김 쪽:',' '.join(f'{word(y,w)}({two(w)[0]:.1f},{sub(w)})' for w in q[:7]),'… 모두',len(q))
        else: q.sort(key=lambda w:-two(w)[1]); print('   짐 쪽:  ',' '.join(f'{word(y,w)}({two(w)[1]:.1f},{sub(w)})' for w in q[:9]),'… 모두',len(q),'막은 것',sum(V[w]==1 for w in K(y)))
        y=q[0]; g=1-g
