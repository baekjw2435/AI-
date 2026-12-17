#!/usr/bin/env python3
"""규모 실험: 실데이터의 부분 핵심부(노드 n개를 BFS로 골라, 양끝이 그 안에 있는 단어만)를 만들어
엔진의 풀이 비용이 규모에 따라 어떻게 커지는지 잰다.
사용법: python3 scale_exp.py <kkroot> <루트파일> <BFS시작음절> <크기들(쉼표)> <음절당 초>"""
import os, subprocess, sys, collections, tempfile, hashlib
from pathlib import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify import load_words, dueum

exe, path, root, sizes, tl = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(',')], sys.argv[5]
words = load_words(path)
bystart = collections.defaultdict(list)
for w in words: bystart[w[0]].append(w)
def opts(c):
    s = {c}; d = dueum(c)
    if d: s.add(d)
    return [w for x in sorted(s) for w in bystart.get(x, [])]
order, seen = [root], {root}
i = 0
while i < len(order):
    for w in opts(order[i]):
        if w[-1] not in seen: seen.add(w[-1]); order.append(w[-1])
    i += 1
for n in sizes:
    S = set(order[:n])
    # 두음 대상 음절도 노드 집합에 포함된 것으로 취급: 단어의 첫 음절이 S의 어떤 음절의 접근 집합에 들고, 끝 음절이 S에 있으면 포함
    acc = set()
    for c in S:
        acc.add(c); d = dueum(c)
        if d: acc.add(d)
    sub = [w for w in words if w[0] in acc and w[-1] in S]
    with tempfile.TemporaryDirectory(prefix='kkroot-scale-') as work:
        f = Path(work) / f'sub_{n}.txt'
        data = '\n'.join(sub)
        f.write_text(data + '\n', encoding='utf-8')
        digest = hashlib.sha256(data.encode('utf-8')).hexdigest()
        out = Path(work) / 'results'
        subprocess.run([exe, f, '--out', out, '--start', root, '--time', tl,
                        '--tt-mb', '512', '--quiet'], check=True)
        line = (out / 'results.tsv').read_text(encoding='utf-8').splitlines()[1].split('\t')
        if line[1] in ('WIN', 'LOSS'):
            subprocess.run([sys.executable, '-B', Path(HERE)/'verify.py',
                            f, out/'proofs'], check=True)
        elif line[1] != 'UNKNOWN':
            raise RuntimeError(line)
        print(f'{n} {len(sub)} {digest} {line[1]} nodes={line[5]} search_ms={line[6]} export_ms={line[7]}', flush=True)
