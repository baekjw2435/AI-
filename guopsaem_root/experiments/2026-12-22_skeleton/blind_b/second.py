from g import *
r=[]
for w in moves('면'):
    if w in('면플란넬','면후란넬','면절정쟁'): continue
    for v in moves(w[-1]): r.append(w+','+v)
print(' '.join(r))
