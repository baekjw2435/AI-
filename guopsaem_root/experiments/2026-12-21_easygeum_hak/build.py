"""Build the 이지금룰 model dictionary from the user's per-syllable list (2026-12-21 00:44 upload).
List line format: '<syllable> : w1, w2, ...'. Writes words_easygeum_6738.txt (unique words, sorted).
ModelV3 accepts Hangul syllables only; the two words with a middle 'ㅅ' (U+3145) get '시' instead
(only the first and last syllables matter for play): 듕ㅅ돗 -> 듕시돗, 몸ㅅ공 -> 몸시공."""
import sys, collections, hashlib, json
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3, conv
src = sys.argv[1]
L = {}
for l in open(src, encoding='utf-8'):
    l = l.rstrip('\n\r')
    if not l.strip(): continue
    k, v = l.split(' : ', 1); L[k.strip()] = [w.strip() for w in v.split(',') if w.strip()]
SUB = {'듕ㅅ돗': '듕시돗', '몸ㅅ공': '몸시공'}
W0 = sorted({w for ws in L.values() for w in ws})
assert not (set(SUB.values()) & set(W0))
W = sorted(SUB.get(w, w) for w in W0)
name = 'words_easygeum_%d.txt' % len(W)
open(name, 'w', encoding='utf-8').write('\n'.join(W) + '\n')
M = ModelV3(open(name, 'rb').read(), len(W))
starts = collections.defaultdict(set)
for w in W0: starts[w[0]].add(w)
mism = [s for s, ws in L.items() if set(ws) != (starts[s] | (starts[conv(s)] if conv(s) else set()))]
info = {'source_sha256': hashlib.sha256(open(src, 'rb').read()).hexdigest(), 'lines': len(L),
        'entries': sum(map(len, L.values())), 'words': len(W), 'dict_sha256': hashlib.sha256(open(name, 'rb').read()).hexdigest(),
        'vertices': len(M.keys), 'groups': len(M.edges), 'max_group_population': max(M.full_counts),
        'line_rule_mismatches': mism, 'end_syllables_outside_lines': sorted({w[-1] for w in W0} - set(L)),
        'substituted': SUB}
json.dump(info, open('dict_info.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(info, ensure_ascii=False))
