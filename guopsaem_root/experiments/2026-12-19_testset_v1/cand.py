import json, sys, hashlib, collections
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3, conv
F = Path('words_2942.txt').read_bytes()
M = ModelV3(F, 2942)
FW = set(M.words)
d = json.load(open('rounds_2942.json'))
cands = {}
skipped = collections.Counter()
for r in d['rounds']:
    if r['skill_mode'] or r['letter_ban_mode'] or any(m['kind'] == 'su' for m in r['markers']):
        skipped['items_or_bans'] += 1; continue
    cur = r['start']; used = []
    for i, mv in enumerate(r['moves']):
        w = mv['word']
        ok_syl = True
        try: M.vertex_of(cur)
        except Exception: ok_syl = False
        if ok_syl:
            pos = {'initial_syllable': cur, 'history': [], 'initial_used_words': list(used)}
            v, cnt, u = M.position(pos)
            core, st = M.normalize(v, cnt)
            if st == -1:
                legal = [g for g in M.available[v] if cnt[g] > 0]
                if len(legal) >= 2:
                    inp = M.numeric_input(v, cnt)
                    h = hashlib.sha256(inp).hexdigest()
                    if h not in cands:
                        buffs = sorted({m['what'] for m in r['markers'] if m['kind'] == 'bc' and m['at_move'] <= i})
                        cands[h] = {'input_sha256': h, 'match_id': r['match_id'], 'round': r['round'], 'ply': i,
                                    'syllable': cur, 'position': pos, 'core_words': sum(core),
                                    'core_groups': sum(1 for x in core if x), 'legal_groups': len(legal),
                                    'legal_words': sum(cnt[g] for g in legal), 'phrase_rule': r['phrase_rule'],
                                    'flood': r['flood'], 'buffs_before': buffs,
                                    'pair_words_used': sum(1 for x in used if x not in W2280)} if False else None
                        cands[h] = {'input_sha256': h, 'match_id': r['match_id'], 'round': r['round'], 'ply': i,
                                    'syllable': cur, 'position': pos, 'core_words': sum(core),
                                    'core_groups': sum(1 for x in core if x), 'legal_groups': len(legal),
                                    'legal_words': sum(cnt[g] for g in legal), 'phrase_rule': r['phrase_rule'],
                                    'flood': r['flood'], 'buffs_before': buffs, 'used_list_words': len(used)}
        # apply the move
        if not (w[0] == cur or w[0] == conv(cur)):
            skipped['illegal_follow'] += 1; break
        if w in FW:
            if w in used: skipped['reused'] += 1; break
            used.append(w)
        cur = w[-1]
json.dump(list(cands.values()), open('candidates.json', 'w'), ensure_ascii=False)
print('candidates', len(cands), dict(skipped))
import statistics
cw = sorted(c['core_words'] for c in cands.values())
print('core_words quantiles', [cw[int(len(cw)*q)] for q in (0, .1, .25, .5, .75, .9, .99)], 'max', cw[-1])
print('matches', len({c['match_id'] for c in cands.values()}))
