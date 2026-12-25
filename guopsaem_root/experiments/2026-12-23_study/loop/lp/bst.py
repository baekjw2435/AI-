"""bst.py 이름 : 증명 상자의 조건 수(다 쓴 단어 / 남은 단어)를 글자별로 본다"""
import sys,pickle,statistics as st,collections
n=sys.argv[1]; S,g,inv=pickle.load(open(f'lp/{n}.meta','rb')); D=collections.defaultdict(list)
for l in open(f'lp/{n}.box'):
    a,_,b=l.partition(' |'); t=a.split(); y,r,k=int(t[1]),int(t[2]),int(t[3]); lb=ub=0
    for c in t[4:4+k]:
        q,x,u=c.split(','); lb+=x!='0'; ub+=u!='-1'
    D[y,r].append((ub,lb,int(t[0])))
A=[x for v in D.values() for x in v]; print('모두',len(A),'다 쓴 조건',st.mean(x[0] for x in A),'남은 조건',st.mean(x[1] for x in A))
for r in (1,0):
    print('W' if r else 'L',' '.join(f"{S[y]}{len(v)}(쓴{min(v)[0]}~{int(st.median(x[0] for x in v))} 남{int(st.median(x[1] for x in v))})" for (y,q),v in sorted(D.items(),key=lambda t:-len(t[1])) if q==r)[:1500])
