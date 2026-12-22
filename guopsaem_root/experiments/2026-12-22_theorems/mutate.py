# Negative control: remove one condition at random from each theorem; the same exhaustive check must then find errors.
import re,sys
s=open('test_theorems.py').read()
s=s.replace("    for _ in range(400):","    for k in X.store: X.store[k]=[tuple(x for i,x in enumerate(G) if i!=rng.randrange(max(1,len(G)))) for G in X.store[k]]\n    for _ in range(400):",1)
sys.argv=['x','0','20']; exec(s)
