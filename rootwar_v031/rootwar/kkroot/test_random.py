#!/usr/bin/env python3
"""무작위 소규모 단어 목록으로 엔진을 교차검증.
  1) 엔진(기본) 결과 == 완전탐색 결과
  2) 엔진(--plain) 결과 == 완전탐색 결과
  3) 엔진이 낸 증명이 모두 verify.py 통과
두음 대상 음절(락/낙, 려/녀/여, 리/니/이, 류/뉴/유 등)과 루프·중복 쌍을 일부러 많이 넣는다.
사용법: python3 test_random.py <kkroot 실행파일> [반복수=200] [시드=1]"""
import os
import random
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
POOL = list('락낙녀여려리니이류뉴유라나가례예룡용')


def rand_instance(rng):
    n = rng.randint(3, int(os.environ.get("KK_MAXN", "13")))
    ws = set()
    while len(ws) < n:
        a, b = rng.choice(POOL), rng.choice(POOL)
        if rng.random() < 0.15:
            b = a
        mid = ''.join(chr(0xAC00 + rng.randrange(11172)) for _ in range(rng.randint(0, 1)))
        ws.add(a + mid + b)
    return sorted(ws)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print('명령 실패:', ' '.join(cmd), r.stderr[-2000:])
        sys.exit(2)
    return r.stdout


def engine(exe, path, out, extra):
    run([exe, path, '--out', out, '--quiet'] + extra)
    res = {}
    for line in open(os.path.join(out, 'results.tsv'), encoding='utf-8').readlines()[1:]:
        p = line.rstrip('\n').split('\t')
        res[p[0]] = p[1]
    return res


def main():
    exe = sys.argv[1]
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    tmp = tempfile.mkdtemp()
    stats = {'inst': 0, 'starts': 0, 'win': 0, 'loss': 0, 'proofs': 0}
    try:
        for it in range(reps):
            ws = rand_instance(rng)
            path = os.path.join(tmp, 'w.txt')
            open(path, 'w', encoding='utf-8').write('\n'.join(ws) + '\n')
            for sd in (True, False):
                flag = [] if sd else ['--no-start-dueum']
                ref = {}
                for line in run([sys.executable, os.path.join(HERE, 'brute.py'), path] + flag).splitlines():
                    s, v = line.split('\t')
                    ref[s] = v
                for mode in ([], ['--plain'], ['--eps', '0', '--no-wpns'], ['--no-inc'], ['--lemma'], ['--lemma', '--no-inc']):
                    out = os.path.join(tmp, 'o')
                    shutil.rmtree(out, ignore_errors=True)
                    got = engine(exe, path, out, flag + mode)
                    if got != ref:
                        print('불일치!', ws, 'start_dueum=', sd, 'mode=', mode)
                        for s in sorted(set(ref) | set(got)):
                            if ref.get(s) != got.get(s):
                                print('  ', s, '기준', ref.get(s), '엔진', got.get(s))
                        sys.exit(1)
                    v = subprocess.run([sys.executable, os.path.join(HERE, 'verify.py'), path, os.path.join(out, 'proofs')] + flag, capture_output=True, text=True)
                    if v.returncode != 0:
                        print('증명 검증 실패!', ws, sd, mode)
                        print(v.stdout[-3000:], v.stderr[-2000:])
                        sys.exit(1)
                    stats['proofs'] += v.stdout.count('\nOK') + v.stdout.startswith('OK')
                stats['starts'] += len(ref)
                stats['win'] += sum(1 for x in ref.values() if x == 'WIN')
                stats['loss'] += sum(1 for x in ref.values() if x == 'LOSS')
            stats['inst'] += 1
        print('전부 일치:', stats)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
