import sys; sys.path[:0]=['.','lp','cross']
from naive import acc
for y in sys.argv[1]: print(y,'→',' '.join(w for w in acc if y in acc[w])[:400],'| →'+y,' '.join(w for w in acc if w[-1]==y)[:300])
