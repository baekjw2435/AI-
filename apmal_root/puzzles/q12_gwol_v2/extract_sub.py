#!/usr/bin/env python3
"""solver_v5 증명서(R008_U019, 534단어)에서 문제 국면이 뿌리인 부분 증명서를 그대로 잘라 낸다.

계산기는 다시 돌리지 않는다. 뿌리에서 닿는 줄만 골라 번호만 0부터 다시 매기고(자식 < 부모 순서 유지),
결과(r)·수(m)·static 표시는 그대로 둔다. 그 뒤 verify_q12v2.py가 verify_v4로 새 국면 파일과 함께 검증한다.
usage: extract_sub.py KEY=WORD,WORD,... [KEY=...]   (WORD는 원래 방향, U019 국면 [혼궐, 빙혼] 뒤에 이어지는 단어들)
"""
import gzip, json, sys
from array import array
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'verifier_v4'))
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'verifier_v3'))
import verify_v4 as V

OUT = Path(__file__).resolve().parent
SRC = REPO / 'apmal_root' / 'results' / 'roots_split'
UNIT = 'R008_U019'
model = V.ModelV3((REPO / 'apmal_root' / 'words_534.txt').read_bytes(), 534)
base = json.load(open(SRC / 'pos' / f'{UNIT}_0.json'))
cert = V.Certificate(SRC / 'proof' / f'{UNIT}.v4.gz', len(model.edges), len(model.keys), None)
header = cert.header
for spec in sys.argv[1:]:
    key, words = spec.split('=')[0], spec.split('=')[1].split(',')
    rv, counts, _ = model.position(base)
    cur, cnt = rv, model.normalize(rv, counts)[0]
    nid = len(cert.results) - 1
    def moves(i):
        lo, hi = 2 * cert.offsets[i], 2 * cert.offsets[i + 1]
        return {cert.flat[j]: cert.flat[j + 1] for j in range(lo, hi, 2)}
    for w in words:
        g = model.group[model.word_group_key[w[::-1]]]
        m = moves(nid)
        assert g in m, f'{w}: not a certificate move at node {nid}'
        cur, cnt, _ = model.child(cur, cnt, g)
        nid = m[g]
    pos = {'initial_syllable': '궐', 'history': [x[::-1] for x in ['혼궐', '빙혼'] + words]}
    prv, pcounts, _ = model.position(pos)
    assert prv == cur and model.normalize(prv, pcounts)[0] == cnt, 'position state differs from certificate node state'
    # reachable set
    reach = bytearray(len(cert.results)); reach[nid] = 1; stack = [nid]
    while stack:
        i = stack.pop()
        for c in moves(i).values():
            if not reach[c]:
                reach[c] = 1; stack.append(c)
    newid = array('i', [-1]) * len(cert.results)
    k = 0
    for i in range(nid + 1):
        if reach[i]:
            newid[i] = k; k += 1
    proof = OUT / f'proof_{key}.v4.gz'
    h = {kk: v for kk, v in header.items() if kk not in ('root', 'input_sha256')}
    h['root'] = k - 1
    with gzip.open(proof, 'wt', compresslevel=6) as f:
        f.write(json.dumps(h, separators=(',', ':')) + '\n')
        for i in range(nid + 1):
            if not reach[i]:
                continue
            line = {'id': newid[i], 'r': 'W' if cert.results[i] else 'L'}
            if i in cert.static_claims:
                line['k'] = 'static'
            line['m'] = [[g, newid[c]] for g, c in moves(i).items()]
            f.write(json.dumps(line, separators=(',', ':')) + '\n')
    (OUT / f'pos_{key}.json').write_text(json.dumps(pos, ensure_ascii=False))
    (OUT / f'in_{key}.txt').write_bytes(model.numeric_input(prv, pcounts))
    print(json.dumps({'key': key, 'words': words, 'source_node': nid, 'sub_nodes': k,
                      'root_result': 'W' if cert.results[nid] else 'L', 'source_proof': f'{UNIT}.v4.gz'}, ensure_ascii=False))

