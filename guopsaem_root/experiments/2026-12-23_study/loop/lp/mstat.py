"""증명서에서 이기는 쪽이 글자마다 쓴 수를 센다 -> json {글자:{대표단어:횟수}}"""
import sys,lzma,json,collections
n=sys.argv[1]; g=[l.split() for l in open(f'lp/{n}.grp')]; S=open(f'lp/{n}.syl').read().split(); C=collections.defaultdict(collections.Counter); st=collections.Counter(); N=0
op=lzma.open(f'lp/{n}.cert.xz','rt') if len(sys.argv)<3 else open(f'lp/{n}.cert')
for l in op:
    a,b=l.split('|'); h=a.split(' ',4); N+=1
    if h[2]!='1': continue
    k=b.split()
    if k: C[S[int(h[1])]][g[int(k[0].split(',')[0])][0]]+=1
    else: st[S[int(h[1])]]+=1
json.dump({y:dict(c) for y,c in C.items()},open(f'lp/{n}.mv','w'),ensure_ascii=False); print('상자',N,'글자',len(C),'수 종류',sum(map(len,C.values())),'닫힘 승',sum(st.values()))
tot=[(y,sum(c.values()),len(c),c.most_common(1)[0][1]/sum(c.values())) for y,c in C.items()]; print('첫째 수 하나로 덮는 비율(가중)',round(sum(t[1]*t[3] for t in tot)/sum(t[1] for t in tot),3))
for k in (2,3,5,8): print('상위',k,round(sum(sum(v for _,v in c.most_common(k)) for c in C.values())/sum(t[1] for t in tot),3),end=' | ')
print(); 
for y in '팡덕균궐현획객첩름락벽': print(y,sum(C[y].values()),C[y].most_common(8))
