"""증명서의 상자들이 어떤 '쓰인 단어' 조건으로 갈라지는지 센다"""
import sys,lzma,collections
n=sys.argv[1]; g=[l.split() for l in open(f'lp/{n}.grp')]; S=open(f'lp/{n}.syl').read().split(); q=open(f'lp/{n}.q').readline().split()[2:]; base=set(q); cap=[len(x) for x in g]; rem=[sum(w not in base for w in x) for x in g]
used=collections.Counter(); need=collections.Counter(); N=0; bysy=collections.Counter(); ln=collections.Counter(); nu=collections.Counter(); fam=collections.defaultdict(set)
for l in lzma.open(f'lp/{n}.cert.xz','rt'):
    a=l.split('|')[0].split(); N+=1; y=S[int(a[1])]; bysy[y+'LW'[int(a[2])]]+=1; k=[]
    for t in a[4:]:
        i,lo,hi=map(int,t.split(','))
        if hi>=0 and hi<rem[i]: used[i]+=1; k.append((i,hi))
        if lo>0: need[i]+=1
    nu[len(k)]+=1; fam[y].add(tuple(sorted(k)))
print('상자',N,'쓰였어야 하는 단어 수 분포(가운데)',sorted(nu.elements())[N//2],'90%',sorted(nu.elements())[N*9//10])
print('상자가 많은 글자',bysy.most_common(25)); print('쓰였어야 함 조건이 많은 단어'); print(' '.join(f'{g[i][0]}:{c*100//N}%' for i,c in used.most_common(70)))
