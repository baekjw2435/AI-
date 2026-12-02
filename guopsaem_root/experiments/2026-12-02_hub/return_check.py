"""Exact bounded 'return-or-win' check on the verify_v3 canonical game (lazy children).
P = strategy holder; Q = opponent. Success: Q to move at 면 (return), static label decides for P.
Failure: static label decides for Q, or ply budget exhausted. Depletion exact (normalize at every node)."""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/AI-/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
m = ModelV3(open('/home/user/AI-/guopsaem_root/words_3683.txt','rb').read(), 3683)
H = m.vertex_of('면')
# vertices with a canonical word into 면 are computed per node (depletion-aware)
class Timeout(Exception): pass
st_ = {'n': 0, 'kids': 0}
memo = {}
DL = [0.0]
def leaf_value(child_mover_is_P, stat):
    return (stat == 1) if child_mover_is_P else (stat == 0)
def search(cur, canon, p, depth):
    # node: `cur`, mover is P if p; not a return node (handled by caller); depth >= 1 plies left
    key = (cur, canon, p, depth)
    r = memo.get(key)
    if r is not None: return r
    st_['n'] += 1
    if time.time() > DL[0]: raise Timeout()
    moves = [g for g in m.available[cur] if canon[g]]
    if p:
        # 1) direct returns into 면 first (child Q at 면): success unless static says Q wins there
        order = sorted(moves, key=lambda g: 0 if m.edges[g][1] == H else 1)
        res = False
        for g in order:
            tgt, cc, stat = m.child(cur, canon, g); st_['kids'] += 1
            if stat != -1:
                ok = leaf_value(False, stat)
            elif tgt == H:
                ok = True
            elif depth - 1 == 0:
                ok = False
            else:
                ok = search(tgt, cc, False, depth - 1)
            if ok: res = True; break
    else:
        # Q: try moves into vertices with no canonical word back to 면 first (likely escapes)
        def esc(g):
            t = m.edges[g][1]
            if t == H: return 2   # handing 면 to P
            return 0 if not any(canon[g2] and m.edges[g2][1] == H for g2 in m.available[t]) else 1
        order = sorted(moves, key=esc)
        res = True
        for g in order:
            tgt, cc, stat = m.child(cur, canon, g); st_['kids'] += 1
            if stat != -1:
                ok = leaf_value(True, stat)
            elif depth - 1 == 0:
                ok = False
            else:
                ok = search(tgt, cc, True, depth - 1)
            if not ok: res = False; break
    memo[key] = res
    return res
def run(history, p_to_move, depth, secs):
    cur, counts, used = m.position({'initial_syllable': '면', 'history': history})
    canon, stat = m.normalize(cur, counts)
    if stat != -1: return ('static', stat)
    memo.clear(); st_['n'] = 0; st_['kids'] = 0
    DL[0] = time.time() + secs; t = time.time()
    try: r = search(cur, canon, p_to_move, depth)
    except Timeout: r = 'timeout'
    return (r, st_['n'], st_['kids'], round(time.time() - t, 2))
core = [('면회객','객'),('면겅','겅'),('면긍','긍'),('면플란넬','넬'),('면사포구름','늠'),('면벚','벚'),('면벨벳','벳'),('면억','억'),('면인정쟁','쟁'),('면접착','착'),('면역첩','첩'),('면대칭','칭'),('면접시험','험'),('면혜','혜'),('면흉','흉')]
if __name__ == '__main__':
    mode, depth, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    for w, x in core:
        if only and x not in only: continue
        r = run([w], mode == 'loop', depth, secs)
        print(mode, depth, w, '->', x, r, flush=True)
