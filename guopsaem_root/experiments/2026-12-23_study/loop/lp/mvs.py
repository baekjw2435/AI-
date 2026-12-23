"""묶음 표: mvs.py 증명서이름 > 표"""
import sys; sys.path[:0]=['.','lp']; from naive import acc
n=sys.argv[1]; S={x:i for i,x in enumerate(open(f'lp/{n}.syl').read().split())}
for l in open(f'lp/{n}.grp'): w=l.split()[0]; a=[S.get(x,-1) for x in acc[w]]; print(S.get(w[-1],-1),len(a),*a)
