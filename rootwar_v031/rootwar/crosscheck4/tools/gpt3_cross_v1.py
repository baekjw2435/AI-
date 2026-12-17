#!/usr/bin/env python3
"""[1차판 복원] GPT v0.3 조건부 증명 재사용 반례 탐색 — 2차 보고서의 600국면 시험(시드 5, 150회) 설정.
무작위 소규모 인스턴스 + 무작위 중간 국면(사용 단어 집합)에서 후보 첫 단어별 승/패를
'단어 하나하나를 따로 다루는' 완전탐색과 비교. 두음 공유 단어·같은 (첫,끝) 묶음 다수를 일부러 많이 만든다."""
import json, random, subprocess, sys
from functools import lru_cache
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'kkroot'))
from verify import dueum
POOL = list('락낙녀여려리니이류뉴유라나례예룡용')
def acc(c):
    d = dueum(c); return {c, d} if d else {c}
def inst(rng):
    n = rng.randint(4, 15); ws = set()
    pairs = [(rng.choice(POOL), rng.choice(POOL)) for _ in range(rng.randint(3, 8))]
    while len(ws) < n:
        a, b = rng.choice(pairs) if rng.random() < 0.6 else (rng.choice(POOL), rng.choice(POOL))
        ws.add(a + chr(0xAC00 + rng.randrange(11172)) * rng.randint(0, 2) + b)
    return sorted(ws)
def brute(words, start, used0):
    idx = {w: i for i, w in enumerate(words)}
    @lru_cache(maxsize=None)
    def win(syl, used):
        for i, w in enumerate(words):
            if not (used >> i) & 1 and w[0] in acc(syl):
                if not win(w[-1], used | (1 << i)): return True
        return False
    u0 = 0
    for w in used0: u0 |= 1 << idx[w]
    res = {}
    for i, w in enumerate(words):
        if not (u0 >> i) & 1 and w[0] in acc(start):
            res[w] = 'loss' if win(w[-1], u0 | (1 << i)) else 'win'
    return res
def main():
    reps, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
    cases, refs = [], []
    for _ in range(reps):
        ws = inst(rng); syls = sorted({w[0] for w in ws} | {w[-1] for w in ws})
        for _ in range(4):
            k = rng.randint(0, max(0, len(ws) // 2))
            used = sorted(rng.sample(ws, k)); start = rng.choice(syls)
            cases.append({'words': ws, 'input': start, 'used': used, 'seconds': 3})
            refs.append(brute(ws, start, used))
    r = subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gpt3_harness.js'), sys.argv[3]], input=json.dumps(cases, ensure_ascii=False), capture_output=True, text=True)
    got = json.loads(r.stdout)
    stat = {'positions': len(cases), 'candidates': 0, 'mismatch': 0, 'unknown': 0, 'error': 0}
    for c, ref, g in zip(cases, refs, got):
        if 'ERROR' in g: stat['error'] += 1; print('ERROR', c, g); continue
        for w, v in ref.items():
            stat['candidates'] += 1
            gv = g.get(w, 'missing')
            if gv == 'unknown': stat['unknown'] += 1
            elif gv != v:
                stat['mismatch'] += 1
                if stat['mismatch'] <= 5: print('불일치', c['words'], c['input'], c['used'], w, '기준', v, 'GPT', gv)
    print(stat)
main()
