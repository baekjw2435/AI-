"""ret2.py plus: print the forcing tree of a True case (P = the side that sends the other back to 면)."""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import return_check as ret2
from collections import defaultdict
m = ret2.m
gw = defaultdict(list)
for x in m.words:
    gw[m.word_group(x)].append(x)
H = ret2.H
def tree(cur, canon, p, depth, used, ind=0, out=None):
    moves = [g for g in m.available[cur] if canon[g]]
    if p:
        order = sorted(moves, key=lambda g: 0 if m.edges[g][1] == H else 1)
        for g in order:
            tgt, cc, stat = m.child(cur, canon, g)
            if stat != -1:
                ok = ret2.leaf_value(False, stat)
            elif tgt == H:
                ok = True
            elif depth - 1 == 0:
                ok = False
            else:
                ret2.memo.clear(); ret2.DL[0] = time.time() + 60
                ok = ret2.search(tgt, cc, False, depth - 1)
            if ok:
                w = sorted(x for x in gw[g] if x not in used)[0]
                tag = ' (상대가 면을 받음)' if tgt == H and stat == -1 else (f' (정적 판정 {stat})' if stat != -1 else '')
                out.append('  ' * ind + f'P: {w}{tag}')
                if stat == -1 and tgt != H:
                    tree(tgt, cc, False, depth - 1, used | {w}, ind + 1, out)
                return
    else:
        for g in moves:
            tgt, cc, stat = m.child(cur, canon, g)
            w = sorted(x for x in gw[g] if x not in used)[0]
            out.append('  ' * ind + f'Q: {w}' + (f' (정적 판정 {stat})' if stat != -1 else ''))
            if stat == -1:
                tree(tgt, cc, True, depth - 1, used | {w}, ind + 1, out)
if __name__ == '__main__':
    word, depth = sys.argv[1], int(sys.argv[2])
    cur, counts, used = m.position({'initial_syllable': '면', 'history': [word]})
    canon, stat = m.normalize(cur, counts)
    out = []
    tree(cur, canon, True, depth, {word}, 0, out)
    print(f'면 → {word} 뒤, 다음 사람(P)이 {depth}수 안에 상대를 다시 면으로 보내는 전략:')
    print('\n'.join(out))
