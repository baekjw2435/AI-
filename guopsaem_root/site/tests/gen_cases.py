import json, random, hashlib, sys
sys.path.insert(0, '/home/user/AI-/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
m = ModelV3(open('/home/user/AI-/guopsaem_root/words_2280.txt','rb').read(), 2280)
rnd = random.Random(7); cases = []
syls = sorted(m.starts)
for i in range(300):
    init = rnd.choice(syls)
    used = rnd.sample(m.words, rnd.choice([0, 0, 5, 40, 300]))
    pos = {'initial_syllable': init, 'history': [], 'initial_used_words': used}
    cur, cnt, u = m.position(pos)
    for ply in range(rnd.randint(0, 60)):
        legal = [w for w in m.words if w not in u and w[0] in m.keys[cur]]
        if not legal: break
        w = rnd.choice(legal); pos['history'].append(w)
        cur, cnt, u = m.position(pos)
    core, st = m.normalize(cur, cnt)
    cases.append({'pos': pos, 'cur': cur, 'inp': hashlib.sha256(m.numeric_input(cur, cnt)).hexdigest(),
                  'stat': st, 'core': hashlib.sha256(core).hexdigest(), 'nv': len(m.keys), 'ng': len(m.edges)})
json.dump(cases, open('cases.json', 'w'), ensure_ascii=False)
print(len(cases), sum(c['stat'] == -1 for c in cases), 'undecided', len(m.keys), len(m.edges))
