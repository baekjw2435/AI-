#!/usr/bin/env python3
"""2강(죄 보호막전) 애니메이션 강의 HTML 만들기.

usage: python3 eoinjeong_root/lecture/lecture2/build_lecture2.py
in : script_KO.txt            대본(첫 줄 제목, 그 뒤 한 줄 = 슬라이드 한 장, 【 】는 제목 장면)
     data_joe.json            extract_joe.py 가 ~죄 보호막 증명서와 전체 사전에서 뽑은 단어 목록
     ../lecture1/template.html 1강 슬라이드 엔진(무대·자막·불꽃·넘김)
     scenes2.js               2강 장면(보호막 방패, 수순 흐름, 이을 단어 수 눈금, 승패표 …)
out: lecture2.html
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / 'data_joe.json').read_text(encoding='utf-8'))
L1 = json.loads((HERE.parent / 'lecture1' / 'lines_zeu.json').read_text(encoding='utf-8'))
LINES = [l.strip() for l in (HERE / 'script_KO.txt').read_text(encoding='utf-8').split('\n')[1:] if l.strip()]

RES = {1: 'W', 2: 'W', 3: 'L', 4: 'L', 5: 'L', 6: 'L', 7: 'W', 8: 'L', 9: 'W', 10: 'L', 11: 'W', 12: 'L'}
KEY = {3: '죄칩', 4: '죄칩', 5: '죄칩', 6: '죄칩', 12: '죄칩', 8: '죄의밑바닥', 10: '죄의밑바닥'}


def cells(upto=12):
    return {n: {'r': RES[n], 'key': KEY.get(n, '')} for n in range(1, upto + 1)}


def T(kind, **data):
    return dict({'type': kind}, **data)


def m(word, who, sh, **k):
    return dict({'m': word, 'who': who, 'sh': sh}, **k)


def d(syl, **k):
    return dict({'d': syl}, **k)


def moves(key):
    return D[key]['moves']


joe6 = ['죄칩'] + [w for w in D['joe6'] if w not in ('죄칩', '죄의밑바닥')]

SPECS = [
    T('title', big='반갑습니다', sub='표준사전 어인정 루트'),
    T('title2', ep='2강', big='죄 보호막전', sub='표준사전 어인정 루트', syl='죄'),
    T('recap', words=L1['A'][7]['lose']),
    T('shieldrow'),
    T('players', chip='~죄'),
    'chapter',
    T('countdown'),
    T('gichado'),
    T('gate'),
    T('count', syl='샷', words=D['words']['샷'], dueum='름으로 시작 0개 + 늠으로 시작 35개 → 름은 35개'),
    T('limit', word='칩샷', end='샷', k=9),
    T('limit', word='칩튠', end='튠', k=0),
    T('nomove', syl='쳅', sh=2, words=[['쳅모리슨', '슨으로 이을 단어 1개 < 보호막 2']]),
    T('zero'),
    T('meaning', sh=3),
    T('table', title='~죄 제시 · 보호막별 결과', cells=cells()),
    T('keys'),
    'chapter',
    T('seq', title='보호막 1에서 ~죄 제시', items=[m('○○죄', 'pres', 1), d('죄', cap='받은 쪽 · 보호막 0')]),
    T('cell', n=1, r='W', why='보호막 0의 죄는 1강 그대로', filled=cells(1)),
    T('fan', syl='죄', sh=1, who='recv', head='낼 수 있는 수 96가지', words=D['joe2'], max=32),
    T('fan', syl='죄', sh=1, who='recv', head='무엇을 내든', words=D['joe2'], max=20, zone=True),
    T('seq', items=[m('죄칩', 'recv', 1), d('칩'), m('칩튠', 'pres', 0, st='win', tag='한방'),
                    d('튠', v='L', cap='이을 단어 0개')], end={'text': '한방!', 'v': 'W'}),
    T('seqs', rows=[[m('죄감', 'recv', 1), d('감'), m('감겁', 'pres', 0, st='win')],
                    [m('죄의밑바닥', 'recv', 1), d('닥'), m('닥터왓슨', 'pres', 0, st='win')]]),
    T('cell', n=2, r='W', why='96가지 모두 지는 수', filled=cells(2)),
    'chapter',
    T('seq', title='보호막 3에서 ~죄 제시', items=[m('○○죄', 'pres', 3), d('죄'), m('죄칩', 'recv', 2),
                                               d('칩', cap='제시한 쪽 · 보호막 1')]),
    T('seq', items=[d('칩', cap='제시한 쪽 · 보호막 1'), m('칩튠', 'pres', 1, st='blocked', tag='한방', note='튠 0개 < 보호막 1')],
      end={'text': '칩튠 못 냄', 'v': 'L'}),
    T('all', syl='칩', sh=1, who='pres', head='칩으로 낼 수 있는 수 14가지', moves=moves('chip1'), pick=['칩샷'], tone=''),
    T('seq', items=[m('칩샷', 'pres', 1), d('샷'), m('샷클락바이얼레이션', 'recv', 0, st='win'), d('션', v='L')]),
    T('limit', word='샷클락바이얼레이션', end='션', k=3, sh=0),
    T('seqs', labels=['보호막 4', '보호막 5', '보호막 6'],
      rows=[[m('○○죄', 'pres', n), d('죄'), m('죄칩', 'recv', n - 1), d('칩', cap=f'제시한 쪽 · 보호막 {n - 2}')] for n in (4, 5, 6)]),
    T('seqs', labels=['보호막 4', '보호막 5', '보호막 6'],
      rows=[[m('칩샷', 'pres', n - 2), d('샷'), m('샷클락바이얼레이션', 'recv', n - 3, st='win', note=f'션 3개 ≥ {n - 3}')] for n in (4, 5, 6)]),
    T('all', syl='칩', sh=4, who='pres', head='보호막 6 · 칩으로 낼 수 있는 14가지와 받아치는 수', moves=moves('chip4'), ans=True,
      pick=['칩거', '칩수', '칩충'], stamp='모두 지는 수'),
    T('cell', n=3, label='3~6', r='L', ns=[3, 4, 5, 6], why='받은 쪽의 죄칩', filled=cells(6)),
    'chapter',
    T('seq', title='보호막 7에서 ~죄 제시', items=[m('○○죄', 'pres', 7), d('죄', cap='받은 쪽 · 보호막 6')]),
    T('seq', items=[m('죄칩', 'recv', 6), d('칩'), m('칩샷', 'pres', 5), d('샷', cap='받은 쪽 · 보호막 4')]),
    T('limit', word='샷클락바이얼레이션', end='션', k=3, sh=4),
    T('all', syl='샷', sh=4, who='recv', head='샷으로 낼 수 있는 수와 받아치는 수', moves=moves('shot4'), ans=True,
      blocked=[['샷클락바이얼레이션', '션 3개 < 4'], ['샷클록바이얼레이션', '션 3개 < 4']], stamp='모두 지는 수'),
    T('seq', items=[m('샷건러버즈', 'recv', 4), d('즈', tag='1강의 주인공'), m('즈브스킨', 'pres', 3, st='win'), d('킨', v='L')]),
    T('compare2', mid='보호막 +1',
      left={'sh': 6, 'title': '보호막 6', 'v': 'L', 'res': '죄칩 통함 → 제시한 쪽 패',
            'lines': [{'sh': 5, 't': '받은 쪽 죄칩'}, {'sh': 4, 't': '제시한 쪽 칩샷'}, {'sh': 3, 't': '받은 쪽 샷클락바이얼레이션', 'ok': True}]},
      right={'sh': 7, 'title': '보호막 7', 'v': 'W', 'res': '죄칩 막힘 → 제시한 쪽 승',
             'lines': [{'sh': 6, 't': '받은 쪽 죄칩'}, {'sh': 5, 't': '제시한 쪽 칩샷'}, {'sh': 4, 't': '받은 쪽 샷클락바이얼레이션', 'ok': False}]}),
    T('fan', syl='죄', sh=6, who='recv', head='받은 쪽이 낼 수 있는 96가지', words=joe6, total=96, max=32, pick='죄칩', tone='l', stamp='모두 지는 수'),
    T('cell', n=7, r='W', why='죄칩이 칩샷에 막힘', filled=cells(7)),
    'chapter',
    T('seq', title='보호막 8에서 ~죄 제시', items=[m('○○죄', 'pres', 8), d('죄', cap='받은 쪽 · 보호막 7')]),
    T('seq', items=[m('죄칩', 'recv', 7), d('칩'), m('칩샷', 'pres', 6, st='win'), d('샷', v='L', cap='받은 쪽 · 보호막 5')],
      end={'text': '죄칩 실패', 'v': 'L'}),
    T('seq', items=[m('죄의밑바닥', 'recv', 7, st='win'), d('닥', cap='제시한 쪽 · 보호막 6')]),
    T('all', syl='닥', sh=6, who='pres', head='닥으로 낼 수 있는 수 47가지', moves=moves('dak6'), pick=['닥터두리틀'],
      blocked=[['닥터왓슨', '슨 1개 < 6']], tone=''),
    T('seq', items=[m('닥터두리틀', 'pres', 6), d('틀'), m('틀톱', 'recv', 5, st='win'), d('톱', cap='제시한 쪽 · 보호막 4')]),
    T('all', syl='톱', sh=4, who='pres', head='톱으로 낼 수 있는 수 55가지', moves=moves('top4'), pick=['톱스핀'], stamp='모두 지는 수'),
    T('seq', items=[m('톱스핀', 'pres', 4), d('핀'), m('핀급', 'recv', 3, st='win'), d('급', cap='제시한 쪽 · 보호막 2')]),
    T('seq', items=[d('급', cap='제시한 쪽 · 보호막 2'), m('급수꾼', 'pres', 1, st='ghost', note='보호막이 1이었다면'), d('꾼', v='L')]),
    T('limit', word='급수꾼', end='꾼', k=1, sh=2),
    T('seq', items=[m('급급', 'pres', 2, tag='회문'), d('급', cap='받은 쪽 · 보호막 1'), m('급수꾼', 'recv', 1, st='win', note='꾼 1개 ≥ 1'), d('꾼', v='L')]),
    T('all', syl='급', sh=2, who='pres', head='급으로 낼 수 있는 수 193가지', moves=moves('geup2'), blocked=[['급수꾼', '꾼 1개 < 2']],
      stamp='모두 지는 수', max=60),
    T('seq', items=[m('닥닥', 'pres', 6, tag='회문'), d('닥', cap='받은 쪽 · 보호막 5'), m('닥터두리틀', 'recv', 5, st='win'),
                    d('틀', v='L', cap='제시한 쪽 · 보호막 4')]),
    T('cell', n=8, r='L', why='받은 쪽의 죄의밑바닥', filled=cells(8)),
    T('cell', n=9, r='W', why='죄칩도 죄의밑바닥도 막힘', filled=cells(9)),
    T('seqs', rows=[[m('죄칩', 'recv', 8), d('칩'), m('칩샷', 'pres', 7, st='win'), d('샷', v='L', cap='받은 쪽 · 보호막 6')],
                    [m('죄의밑바닥', 'recv', 8), d('닥'), m('닥터두리틀', 'pres', 7, st='win'), d('틀', v='L', cap='받은 쪽 · 보호막 6')]]),
    T('seq', items=[m('틀톱', 'recv', 6), d('톱'), m('톱스핀', 'pres', 5, st='win'), d('핀', cap='받은 쪽 · 보호막 4')]),
    T('seq', items=[m('핀급', 'recv', 4), d('급'), m('급급', 'pres', 3, tag='회문', st='win'), d('급', cap='받은 쪽 · 보호막 2'),
                    m('급수꾼', 'recv', 2, st='blocked', note='꾼 1개 < 2')], end={'text': '받은 쪽 패', 'v': 'L'}),
    T('compare2', mid='보호막 +1',
      left={'sh': 8, 'title': '보호막 8', 'v': 'L', 'res': '톱스핀 = 지는 수',
            'lines': [{'sh': 4, 't': '제시한 쪽 톱스핀'}, {'sh': 3, 't': '받은 쪽 핀급'}, {'sh': 2, 't': '제시한 쪽 급수꾼', 'ok': False}]},
      right={'sh': 9, 'title': '보호막 9', 'v': 'W', 'res': '톱스핀 = 이기는 수',
             'lines': [{'sh': 5, 't': '제시한 쪽 톱스핀'}, {'sh': 4, 't': '받은 쪽 핀급'}, {'sh': 3, 't': '제시한 쪽 회문 급급', 'ok': True},
                       {'sh': 2, 't': '받은 쪽 급수꾼', 'ok': False}]}),
    T('seq', title='보호막 10에서 ~죄 제시', items=[m('○○죄', 'pres', 10), d('죄'), m('죄의밑바닥', 'recv', 9, st='win'),
                                                d('닥', cap='제시한 쪽 · 보호막 8')]),
    T('seq', items=[m('죄칩', 'recv', 9), d('칩'), m('칩샷', 'pres', 8, st='win'), d('샷', v='L', cap='받은 쪽 · 보호막 7')],
      end={'text': '죄칩 실패', 'v': 'L'}),
    T('seq', items=[d('닥', cap='제시한 쪽 · 보호막 8'), m('닥터두리틀', 'pres', 8), d('틀'), m('틀려도괜찮아어때', 'recv', 7, st='win'),
                    d('때', cap='제시한 쪽 · 보호막 6')]),
    T('all', syl='때', sh=6, who='pres', head='때로 낼 수 있는 수 53가지', moves=moves('ttae6'), stamp='모두 지는 수'),
    T('cell', n=11, r='W', why='칩샷과 닥터두리틀이 둘 다 통함', filled=cells(11)),
    T('limit', word='칩샷', end='샷', k=9, sh=9),
    'chapter',
    T('seq', title='보호막 12에서 ~죄 제시', items=[m('○○죄', 'pres', 12), d('죄'), m('죄칩', 'recv', 11),
                                                d('칩', cap='제시한 쪽 · 보호막 10')]),
    T('limit', word='칩샷', end='샷', k=9, sh=10),
    T('all', syl='칩', sh=10, who='pres', head='칩으로 낼 수 있는 수 13가지와 받아치는 수', moves=moves('chip10'), ans=True,
      blocked=[['칩샷', '샷 9개 < 10']], pick=['칩거', '칩수'], stamp='모두 지는 수'),
    T('cell', n=12, r='L', why='받은 쪽의 죄칩', filled=cells(12)),
    'chapter',
    T('table', title='~죄 제시 · 보호막별 결과', cells=cells()),
    T('table', title='죄칩이 통하는 보호막', cells=cells(), keys=True, hl=[3, 4, 5, 6, 12], dimOthers=True,
      notes=['3~6 · 칩샷이 샷클락바이얼레이션에 막힘', '12 · 칩샷을 낼 수 없음(샷 9개 < 10)']),
    T('table', title='죄의밑바닥이 통하는 보호막', cells=cells(), keys=True, hl=[8, 10], dimOthers=True,
      notes=['8 · 닥터두리틀이 틀톱에 막힘', '10 · 닥터두리틀이 틀려도괜찮아어때에 막힘']),
    T('table', title='제시한 쪽이 이기는 보호막', cells=cells(), hl=[1, 2, 7, 9, 11], dimOthers=True),
    T('limits', rows=[['샷', 9], ['션', 3], ['꾼', 1], ['슨', 1], ['튠', 0]]),
    T('next2'),
    T('thanks'),
]

assert len(SPECS) == len(LINES), (len(SPECS), len(LINES))
S = []
for spec, text in zip(SPECS, LINES):
    if spec == 'chapter':
        assert text.startswith('【'), text
        title = text.strip('【】')
        S.append({'type': 'chapter', 'text': title, 'title': title, 'sub': ''})
    else:
        assert not text.startswith('【'), text
        S.append(dict(spec, text=text))

import sys
sys.path.insert(0, str(HERE.parent / 'tools'))
from engine2 import build
build(S, title='죄 보호막전', brand='2강 죄 보호막전', scene_files=[HERE / 'scenes2.js'], out=HERE / 'lecture2.html')
print(f'{len(S)} slides → {HERE / "lecture2.html"}')
