"""save certificate + groups + queries in WORDS (so that a foreign checker can use them)"""
def save(L,LOG,name):
    ids=[q[0] for q in LOG]; L.dumpall(f'{name}.cert',ids)
    open(f'{name}.grp','w').write('\n'.join(' '.join(ws) for _,ws in L.b.g)+'\n')
    open(f'{name}.syl','w').write(' '.join(L.b.S)+'\n')
    open(f'{name}.q','w').write('\n'.join(f"{s} {'LW'[r]} {' '.join(u)}" for i,s,u,r in LOG)+'\n')
