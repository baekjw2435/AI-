"""Independent box checker. Knows nothing about K words, worlds, or how the boxes were made.
game = list of groups (frozenset sources, last, N).  box = (y, 'W'|'L', {g:(lo,hi)}, {g:child id}).
Truth of all boxes follows by induction on the total number of unused words, so cyclic references are harmless."""
def rng(box,g,N):
    lo,hi=box[2].get(g,(0,N)); return max(lo,0),min(hi,N)
def check(game,boxes,ids=None):
    """returns list of (box id, reason)"""
    err=[]
    for b in (range(len(boxes)) if ids is None else ids):
        y,val,cond,ch=boxes[b]
        if any(rng(boxes[b],g,game[g][2])[0]>rng(boxes[b],g,game[g][2])[1] for g in cond): continue   # empty box, vacuous
        def step(g):
            if g not in ch: return 'no child for group %d'%g
            c=boxes[ch[g]]
            if c[1]==val: return 'child has same value'
            if c[0]!=game[g][1]: return 'child syllable'
            for h in set(c[2])|{g}:
                lo,hi=rng(boxes[b],h,game[h][2])
                if h==g: lo,hi=max(lo,1)-1,hi-1
                clo,chi=rng(c,h,game[h][2])
                if not(clo<=lo and hi<=chi): return 'group %d range (%d,%d) not in child (%d,%d)'%(h,lo,hi,clo,chi)
        if val=='W':
            if len(ch)!=1: err.append((b,'W needs exactly one move')); continue
            g=next(iter(ch))
            if y not in game[g][0]: err.append((b,'illegal move')); continue
            if rng(boxes[b],g,game[g][2])[0]<1: err.append((b,'move word may be used up')); continue
            r=step(g)
            if r: err.append((b,r))
        else:
            for g,(S,l,N) in enumerate(game):
                if y in S and rng(boxes[b],g,N)[1]>0:
                    r=step(g)
                    if r: err.append((b,r)); break
    return err
