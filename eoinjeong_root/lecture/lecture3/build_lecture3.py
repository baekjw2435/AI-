#!/usr/bin/env python3
"""3강(템과 턴 보호막전) 애니메이션 강의 HTML 만들기.

usage: python3 eoinjeong_root/lecture/lecture3/build_lecture3.py
in : script_KO.txt            대본(첫 줄 제목, 그 뒤 한 줄 = 슬라이드 한 장, 【 】는 제목 장면)
     data_l3.json             extract_l3.py 가 ~템·~턴 보호막 증명서와 전체 사전에서 뽑은 단어 목록
     ../lecture2/scenes2.js   보호막 장면(방패, 수순 흐름, 이을 단어 수 눈금, 승패표 …)
     scenes3.js               3강 장면(딘의 세 종류 단어, 같은 처지, 한 칸 옮기기 …)
out: lecture3.html
화면에 나오는 수순은 만들 때 모두 검사한다: 사전에 있는 단어인지, 끝 음절과 다음 첫 음절(두음 포함)이 이어지는지,
보호막 k에서 낸 단어는 끝 음절로 이을 단어가 k개 이상인지(막힌 수는 k개 미만인지), 보호막이 한 수마다 1씩 주는지.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
sys.path.insert(0, str(HERE.parent.parent / 'shield'))
from engine2 import build  # noqa: E402
from shield_core import Graph  # noqa: E402

D = json.loads((HERE / 'data_l3.json').read_text(encoding='utf-8'))
LINES = [l.strip() for l in (HERE / 'script_KO.txt').read_text(encoding='utf-8').split('\n')[1:] if l.strip()]

TEM = {1: 'L', 2: 'L', 3: 'L', 4: 'L', 5: 'W', 6: 'L', 7: 'L', 8: 'W', 9: 'W', 10: 'W', 11: 'W', 12: 'W'}
TEON = {1: 'W', 2: 'W', 3: 'W', 4: 'W', 5: 'W', 6: 'L', 7: 'W', 8: 'W', 9: 'L', 10: 'L', 11: 'L', 12: 'L'}
JOE = {1: 'W', 2: 'W', 3: 'L', 4: 'L', 5: 'L', 6: 'L', 7: 'W', 8: 'L', 9: 'W', 10: 'L', 11: 'W', 12: 'L'}
# 턴: 받은 쪽 무기가 통하는 보호막(REASONS_KO.md)
SHOOT_OK = [6, 10]
KEYSYS_OK = [6, 9, 10, 11, 12]
assert KEYSYS_OK == [n for n in range(2, 13) if TEM[n - 1] == 'W']


def cells(res, upto=12):
    return {n: {'r': res[n]} for n in range(1, upto + 1)}


def T(kind, **data):
    return dict({'type': kind}, **data)


def m(word, who, sh, **k):
    return dict({'m': word, 'who': who, 'sh': sh}, **k)


def d(syl, **k):
    return dict({'d': syl}, **k)


def cap(who, n):
    return f"{'제시한 쪽' if who == 'pres' else '받은 쪽'} · 보호막 {n}"


DIN = D['words']['딘']
_G = Graph()


def grouped(syl, moves):
    """증명서는 끝 음절이 같은 단어를 한 수로 센다. 화면에는 묶인 단어를 함께 보인다."""
    ends = {}
    for w in _G.moves(syl):
        ends.setdefault(w[-1], []).append(w)
    out = []
    for w, a in moves:
        g = [w] + [x for x in ends[w[-1]] if x != w]
        lab = ' · '.join(g) if len(g) == 1 or len(''.join(g)) <= 14 else f'{w} 외 {len(g) - 1}'
        out.append([lab, a])
    return out

TEONW = D['words']['턴']

SPECS = [
    T('title', big='반갑습니다', sub='표준사전 어인정 루트'),
    T('title3', ep='3강', big='템과 턴 보호막전', sub='표준사전 어인정 루트'),
    T('table', title='2강 · ~죄 제시 · 보호막별 결과', cells=cells(JOE)),
    T('twin'),
    T('seq', title='턴을 받은 쪽의 무기 중 하나', items=[d('턴'), m('턴키시스템', 'recv', None), d('템', cap='제시한 쪽이 받음')]),
    T('thesis'),
    T('players', chip='~템'),
    'chapter',
    T('table', title='~템 제시 · 보호막별 결과', cells=cells(TEM)),
    T('weapons', items=[['템펠', '펠', '받은 쪽이 내면 상대는 펠을 받음']]),
    T('lose0', syl='펠'),
    T('seqs', labels=['보호막 1에서 ~템 제시', '한방도 통함'],
      rows=[[m('○○템', 'pres', 1), d('템', cap=cap('recv', 0)), m('템펠', 'recv', 0, st='win'), d('펠', v='L')],
            [m('템테이션넘버나인오드퍼퓸', 'recv', 0, st='win', tag='한방'), d('퓸', v='L', cap='이을 단어 0개')]]),
    T('seqs', labels=['보호막 2에서 ~템 제시', '템펠은 그대로'],
      rows=[[m('○○템', 'pres', 2), d('템', cap=cap('recv', 1)), m('템테이션넘버나인오드퍼퓸', 'recv', 1, st='blocked', tag='한방', note='보호막 0에서만')],
            [m('템펠', 'recv', 1, st='win'), d('펠', v='L', cap=cap('pres', 0))]],
      end={'text': '제시한 쪽 패', 'v': 'L'}, endPos=[1480, 470]),
    T('seqs', labels=['보호막 3에서 ~템 제시', '펠라르고니딘', '펠로폰네소스전쟁'],
      rows=[[m('○○템', 'pres', 3), d('템'), m('템펠', 'recv', 2), d('펠', cap=cap('pres', 1))],
            [m('펠라르고니딘', 'pres', 1), d('딘'), m('딘헨더슨', 'recv', 0, st='win'), d('슨', v='L')],
            [m('펠로폰네소스전쟁', 'pres', 1), d('쟁'), m('쟁기꾼', 'recv', 0, st='win'), d('꾼', v='L')]]),
    T('seq', title='보호막 4에서 ~템 제시', items=[m('템펠', 'recv', 3), d('펠', cap=cap('pres', 2)), m('펠라르고니딘', 'pres', 2),
                                               d('딘', cap=cap('recv', 1)), m('딘헨더슨', 'recv', 1, st='win'), d('슨', v='L')]),
    T('limit', word='딘헨더슨', end='슨', k=1),
    T('cell', n=1, label='1~4', r='L', ns=[1, 2, 3, 4], why='받은 쪽의 템펠', filled=cells(TEM, 4)),
    'chapter',
    T('seq', title='템 보호막전의 길목', items=[d('템'), m('템펠', 'recv', None), d('펠'), m('펠라르고니딘', 'pres', None), d('딘', tag='승부처')]),
    T('count', syl='딘', words=DIN),
    T('groups', on=1),
    T('groups', on=2),
    T('groups', on=3),
    T('question'),
    'chapter',
    T('cell', n=5, r='W', why='처음으로 제시한 쪽이 이김', filled=cells(TEM, 5)),
    T('seq', title='보호막 5에서 ~템 제시', items=[m('템펠', 'recv', 4), d('펠'), m('펠라르고니딘', 'pres', 3), d('딘', cap=cap('recv', 2))]),
    T('seqs', labels=['딘헨더슨은 못 냄', '딘딘으로 넘기면'],
      rows=[[d('딘', cap=cap('recv', 2)), m('딘헨더슨', 'recv', 2, st='blocked', note='슨 1개 < 2')],
            [m('딘딘', 'recv', 2, tag='회문'), d('딘', cap=cap('pres', 1)), m('딘헨더슨', 'pres', 1, st='win', note='슨 1개 ≥ 1'), d('슨', v='L')]]),
    T('all', syl='딘', sh=2, who='recv', head='딘으로 낼 수 있는 수와 받아치는 수', moves=grouped('딘', D['din2']['moves']), ans=True,
      blocked=[['딘헨더슨', '슨 1개 < 2']], pick=['딘뗑이', '딘레가스 · 딘토마스 · 딘토머스', '딘쿤츠'], stamp='모두 지는 수',
      foot='끝 음절이 같은 단어는 한 칸으로 셉니다'),
    T('seq', title='보호막 6에서 ~템 제시', items=[m('템펠', 'recv', 5, st='win'), d('펠', v='L', cap=cap('pres', 4)), m('펠라르고니딘', 'pres', 4), d('딘', cap=cap('recv', 3))],
      note='펠로 낼 수 있는 43가지가 모두 지는 수', notec='#d8414e'),
    T('seq', items=[d('딘', cap=cap('recv', 3)), m('딘딘', 'recv', 3, tag='회문', st='win'), d('딘', v='L', cap=cap('pres', 2))],
      note='보호막 5에서 받은 쪽이 빠졌던 자리', notec='#b8892b'),
    T('seq', items=[d('딘', cap=cap('pres', 2)), m('딘딘은딘딘', 'pres', 2, tag='회문'), d('딘', cap=cap('recv', 1)),
                    m('딘헨더슨', 'recv', 1, st='win'), d('슨', v='L')], end={'text': '제시한 쪽 패', 'v': 'L'}),
    T('seq', title='보호막 7에서 ~템 제시', items=[m('템펠', 'recv', 6), d('펠'), m('펠라르고니딘', 'pres', 5), d('딘', cap=cap('recv', 4))]),
    T('seq', items=[m('딘딘', 'recv', 4, tag='회문', st='ghost', note='쓴다면'), d('딘', cap=cap('pres', 3)), m('딘딘은딘딘', 'pres', 3, tag='회문', st='win'),
                    d('딘', v='L', cap=cap('recv', 2))], end={'text': '받은 쪽이 보호막 2의 딘에 빠짐', 'v': 'L'}),
    T('all', syl='츠', sh=3, who='pres', head='딘쿤츠 뒤 · 츠로 낼 수 있는 수 34가지와 받아치는 수', moves=D['tsu3']['moves'], ans=True,
      pick=['츠바이', '츠기쿠니미치카츠'], stamp='모두 지는 수', foot=['끝 음절이 같은 단어는 한 가지로 셉니다', '츠로 시작하는 단어 175개']),
    T('limit', word='츠렁츠렁', end='렁', k=2, sh=2),
    T('seq', title='보호막 8에서 ~템 제시', items=[m('템펠', 'recv', 7), d('펠'), m('펠라르고니딘', 'pres', 6), d('딘', cap=cap('recv', 5))],
      note='회문의 짝이 제시한 쪽 편', notec='#b8892b'),
    T('seq', items=[m('딘딘', 'recv', 5, tag='회문'), d('딘', cap=cap('pres', 4)), m('딘딘은딘딘', 'pres', 4, tag='회문', st='win'),
                    d('딘', v='L', cap=cap('recv', 3))], end={'text': '남은 회문 없음 · 5가지 모두 짐', 'v': 'L'}),
    T('seq', items=[m('딘쿤츠', 'recv', 5), d('츠', cap=cap('pres', 4)), m('츠기쿠니미치카츠', 'pres', 4, tag='회문', st='win'),
                    d('츠', v='L', cap=cap('recv', 3))], note='보호막 7에서 제시한 쪽이 빠졌던 자리', notec='#b8892b'),
    'chapter',
    T('cell', n=9, r='W', why='무기가 바뀜', filled=cells(TEM, 9)),
    T('seqs', labels=['보호막 9 · 펠라르고니딘을 내면', ''],
      rows=[[m('펠라르고니딘', 'pres', 7), d('딘', cap=cap('recv', 6)), m('딘딘', 'recv', 6, tag='회문'), d('딘', cap=cap('pres', 5))],
            [m('딘딘은딘딘', 'pres', 5, tag='회문'), d('딘', cap=cap('recv', 4)), m('딘쿤츠', 'recv', 4, st='win'), d('츠', v='L', cap=cap('pres', 3))]],
      end={'text': '펠라르고니딘 실패', 'v': 'L'}, endPos=[960, 735]),
    T('all', syl='쟁', sh=6, who='recv', head='펠로폰네소스전쟁 뒤 · 쟁으로 낼 수 있는 수 67가지', moves=D['jaeng6']['moves'], pick=['쟁틀'],
      stamp='모두 지는 수', max=60, foot=['끝 음절이 같은 단어는 한 가지로 셉니다', '쟁으로 시작하는 단어 86개']),
    T('seq', items=[m('쟁틀', 'recv', 6), d('틀', cap=cap('pres', 5)), m('틀톱', 'pres', 5, st='win', tag='2강'), d('톱', v='L', cap=cap('recv', 4))]),
    T('seqs', labels=['보호막 10 (11도 같은 구조)', '딘딘에는', '딘쿤츠에는'],
      rows=[[m('템펠', 'recv', 9), d('펠', cap=cap('pres', 8)), m('펠라르고니딘', 'pres', 8), d('딘', cap=cap('recv', 7))],
            [m('딘딘', 'recv', 7, tag='회문'), d('딘', cap=cap('pres', 6)), m('딘딘은딘딘', 'pres', 6, tag='회문', st='win'), d('딘', v='L', cap=cap('recv', 5))],
            [m('딘쿤츠', 'recv', 7), d('츠', cap=cap('pres', 6)), m('츠기쿠니미치카츠', 'pres', 6, tag='회문', st='win'), d('츠', v='L', cap=cap('recv', 5))]]),
    T('seq', title='보호막 12에서 ~템 제시', items=[m('○○템', 'pres', 12), d('템'), m('템펠', 'recv', 11), d('펠', cap=cap('pres', 10))]),
    T('limit', word='펠라르고니딘', end='딘', k=10, sh=10),
    T('table3', title='~템 · 제시한 쪽이 이기는 보호막', cells=cells(TEM), hl=[5, 8, 9, 10, 11, 12], dimOthers=True,
      notes=[['g', '5, 8, 10, 11, 12 · 펠라르고니딘으로 딘 넘기기'], ['g', '9 · 펠로폰네소스전쟁']]),
    'chapter',
    T('table', title='~턴 제시 · 보호막별 결과', cells=cells(TEON)),
    T('pick13', syl='턴', head='턴으로 시작하는 단어 13개', words=TEONW, pick=['턴어라운드점프슛', '턴키시스템'], stamp='받은 쪽의 무기 2개'),
    T('limit', word='턴어라운드점프슛', end='슛', k=9),
    T('weapons', items=[['턴어라운드점프슛', '슛', '보호막 9 이하'], ['턴키시스템', '템', '제시한 쪽이 템을 받음']], on=2),
    T('same', labels=['~턴 · 보호막 10에서 제시', '~템 · 보호막 9에서 제시'], eq='같은 처지',
      rows=[[m('○○턴', 'pres', 10), d('턴'), m('턴키시스템', 'recv', 9), d('템', cap=cap('pres', 8))],
            [m('○○템', 'pres', 9, whoText='상대'), d('템', cap=cap('recv', 8))]]),
    T('shift', title='템 결과를 한 칸 옮기면', tem=TEM),
    T('shift', title='템 5, 8, 9, 10, 11 → 턴 6, 9, 10, 11, 12', tem=TEM, hl=True),
    'chapter',
    T('cell', n=1, label='1~5', r='W', ns=[1, 2, 3, 4, 5], why='받은 쪽이 무엇을 내든 막힘', filled=cells(TEON, 5)),
    T('seqs', labels=['보호막 3 · 턴게임에는', '보호막 3 · 턴불에는'],
      rows=[[m('턴게임', 'recv', 2), d('임'), m('임방꾼', 'pres', 1, st='win', note='꾼 1개'), d('꾼', v='L', cap=cap('recv', 0))],
            [m('턴불', 'recv', 2), d('불'), m('불것', 'pres', 1, st='win', note='것 1개'), d('것', v='L', cap=cap('recv', 0))]]),
    T('seqs', labels=['보호막 4 · 턴불블루에는', '보호막 4 · 턴테이블에는'],
      rows=[[m('턴불블루', 'recv', 3), d('루', tag='두음 누'), m('누렁', 'pres', 2, st='win', note='렁 2개'), d('렁', v='L', cap=cap('recv', 1))],
            [m('턴테이블', 'recv', 3), d('블'), m('블루시즌', 'pres', 2, st='win', note='즌 2개'), d('즌', v='L', cap=cap('recv', 1))]]),
    T('seqs', labels=['보호막 5 · 턴게임에는', '보호막 5 · 턴버클에는', '보호막 5 · 턴불에는'],
      rows=[[m('턴게임', 'recv', 4), d('임'), m('임금인플레이션', 'pres', 3, st='win', note='션 3개'), d('션', v='L')],
            [m('턴버클', 'recv', 4), d('클'), m('클럽', 'pres', 3, st='win', note='럽 3개'), d('럽', v='L')],
            [m('턴불', 'recv', 4), d('불'), m('불긋', 'pres', 3, st='win', note='긋 3개'), d('긋', v='L')]]),
    T('seqs', labels=['보호막 5 · 턴어라운드점프슛에는', ''],
      rows=[[m('턴어라운드점프슛', 'recv', 4), d('슛', cap=cap('pres', 3)), m('슛핀', 'pres', 3), d('핀', cap=cap('recv', 2))],
            [m('핀급', 'recv', 2), d('급', cap=cap('pres', 1)), m('급수꾼', 'pres', 1, st='win', note='꾼 1개 ≥ 1'), d('꾼', v='L')]]),
    T('limit', word='급수꾼', end='꾼', k=1, sh=1),
    T('seq', title='보호막 6에서 ~턴 제시', items=[m('○○턴', 'pres', 6), d('턴'), m('턴어라운드점프슛', 'recv', 5, st='win'), d('슛', v='L', cap=cap('pres', 4))]),
    T('seq', items=[m('슛핀', 'pres', 4), d('핀'), m('핀급', 'recv', 3, st='win'), d('급', v='L', cap=cap('pres', 2)),
                    m('급수꾼', 'pres', 2, st='blocked', note='꾼 1개 < 2')], end={'text': '193가지 모두 지는 수', 'v': 'L'}),
    T('all', syl='슛', sh=4, who='pres', head='슛으로 낼 수 있는 수 8가지와 받아치는 수', moves=grouped('슛', D['shoot4']['moves']), ans=True,
      pick=['슛더비스트', '슛오프더드리블', '슛반드시빅리그'], stamp='모두 지는 수', foot='끝 음절이 같은 단어는 한 칸으로 셉니다'),
    T('same', labels=['~턴 · 보호막 6에서 제시', '~템 · 보호막 5에서 제시'], eq='같은 처지',
      rows=[[m('○○턴', 'pres', 6), d('턴'), m('턴키시스템', 'recv', 5, st='win'), d('템', v='L', cap=cap('pres', 4))],
            [m('○○템', 'pres', 5, whoText='상대', st='win'), d('템', v='L', cap=cap('recv', 4))]],
      foot='템을 보호막 4에서 받으면 짐', footc='#d8414e'),
    T('seq', title='보호막 7에서 ~턴 제시', items=[m('핀급', 'recv', 4), d('급', cap=cap('pres', 3)), m('급급', 'pres', 3, tag='회문', st='win'),
                                               d('급', v='L', cap=cap('recv', 2))]),
    T('compare2', mid='보호막 +1',
      left={'sh': 6, 'title': '보호막 6', 'v': 'L', 'res': '급의 함정 → 제시한 쪽',
            'lines': [{'sh': 3, 't': '받은 쪽 핀급'}, {'sh': 2, 't': '제시한 쪽 급수꾼', 'ok': False}]},
      right={'sh': 7, 'title': '보호막 7', 'v': 'W', 'res': '급의 함정 → 받은 쪽',
             'lines': [{'sh': 4, 't': '받은 쪽 핀급'}, {'sh': 3, 't': '제시한 쪽 회문 급급', 'ok': True}, {'sh': 2, 't': '받은 쪽 급수꾼', 'ok': False}]}),
    T('seqs', labels=['보호막 8 · 핀급에는', '턴키시스템에는', ''],
      rows=[[m('핀급', 'recv', 5), d('급'), m('급여소득', 'pres', 4, st='win'), d('득', v='L', cap=cap('recv', 3))],
            [m('턴키시스템', 'recv', 7), d('템'), m('템펠', 'pres', 6), d('펠', cap=cap('recv', 5))],
            [m('펠라르고니딘', 'recv', 5), d('딘'), m('딘쿤츠', 'pres', 4, st='win'), d('츠', v='L', cap=cap('recv', 3))]]),
    'chapter',
    T('seq', title='보호막 9에서 ~턴 제시', items=[m('○○턴', 'pres', 9), d('턴'), m('턴키시스템', 'recv', 8, st='win'), d('템', v='L', cap=cap('pres', 7))]),
    T('all', syl='템', sh=7, who='pres', head='템으로 낼 수 있는 수 25가지', moves=grouped('템', D['tem7']['moves']),
      stamp='모두 지는 수', foot=['~템을 보호막 8에서 제시받은 쪽과 같은 처지', '끝 음절이 같은 단어는 한 가지로 셉니다']),
    T('seq', items=[m('턴어라운드점프슛', 'recv', 8, st='lose'), d('슛', cap=cap('pres', 7)), m('슛핀', 'pres', 7, st='win'), d('핀', v='L', cap=cap('recv', 6))],
      end={'text': '턴어라운드점프슛 실패', 'v': 'L'}),
    T('cell', n=10, r='L', why='두 무기가 모두 통함', filled=cells(TEON, 10)),
    T('limit', word='턴어라운드점프슛', end='슛', k=9, sh=9),
    T('seqs', labels=['보호막 10 · 슛핀에는', '콕콕으로 넘겨도'],
      rows=[[m('슛핀', 'pres', 8), d('핀'), m('핀치콕', 'recv', 7, st='win'), d('콕', v='L', cap=cap('pres', 6))],
            [m('콕콕', 'pres', 6, tag='회문'), d('콕', cap=cap('recv', 5)), m('콕짜른', 'recv', 5, st='win'), d('른', v='L', cap=cap('pres', 4))]]),
    T('limit', word='턴어라운드점프슛', end='슛', k=9, sh=10),
    T('seq', title='보호막 11에서 ~턴 제시', items=[m('○○턴', 'pres', 11), d('턴'), m('턴키시스템', 'recv', 10, st='win'), d('템', v='L', cap=cap('pres', 9))],
      note='~템을 보호막 10에서 제시받은 쪽처럼 짐', notec='#d8414e'),
    T('seq', title='보호막 12에서 ~턴 제시', items=[m('○○턴', 'pres', 12), d('턴'), m('턴키시스템', 'recv', 11, st='win'), d('템', v='L', cap=cap('pres', 10))],
      note='~템을 보호막 11에서 제시받은 쪽과 같은 처지', notec='#d8414e'),
    T('seq', items=[m('템펠', 'pres', 10), d('펠'), m('펠라르고니딘', 'recv', 9, st='win'), d('딘', v='L', cap=cap('pres', 8))],
      note='회문의 짝이 모두 받은 쪽 편', notec='#b8892b'),
    T('cell', n=12, r='L', why='받은 쪽의 턴키시스템', filled=cells(TEON, 12)),
    'chapter',
    T('table', title='~템 제시 · 보호막별 결과', cells=cells(TEM)),
    T('groups', all=True, foot='예외 · ~템 보호막 9만은 펠라르고니딘 대신 펠로폰네소스전쟁'),
    T('table', title='~턴 제시 · 보호막별 결과', cells=cells(TEON)),
    T('table3', title='~턴 · 받은 쪽의 무기가 통하는 보호막', cells=cells(TEON), hl=SHOOT_OK + [n for n in KEYSYS_OK if n not in SHOOT_OK], dimOthers=True,
      marks={n: (['슛'] if n in SHOOT_OK else []) + (['템'] if n in KEYSYS_OK else []) for n in sorted(set(SHOOT_OK + KEYSYS_OK))},
      notes=[['kc1', '슛 = 턴어라운드점프슛 · 6, 10'], ['kc2', '템 = 턴키시스템 · 6, 9, 10, 11, 12']]),
    T('shift', title='턴키시스템 = 템 결과를 한 칸 옮긴 것', tem=TEM, hl=True),
    T('next3', sub='또 다른 음절'),
    T('thanks'),
]

assert len(SPECS) == len(LINES), (len(SPECS), len(LINES))

# ── 화면 수순 검사 ──
g = Graph()
WORDS = set(g.words)


def check_items(items, where):
    prev = None
    for i, it in enumerate(items):
        if 'm' in it:
            w = it['m']
            if not w.startswith('○○'):
                assert w in WORDS, (where, w)
                if prev is not None and 'd' in prev:
                    assert w[0] in g.firsts(prev['d']), (where, prev['d'], w)
            k, st = it['sh'], it.get('st', '')
            if k is not None and k > 0:
                c = g.cont(w[-1])
                if st == 'blocked':
                    assert c < k, (where, w, c, k)
                elif st != 'ghost':
                    assert c >= k, (where, w, c, k)
            if k == 0:
                assert st != 'blocked', where
            if prev is not None and 'm' in prev:
                raise AssertionError((where, 'two moves in a row'))
            if i + 1 < len(items) and 'd' in items[i + 1]:
                assert items[i + 1]['d'] == w[-1], (where, w, items[i + 1]['d'])
        else:
            capt = it.get('cap', '')
            if capt.startswith(('제시한 쪽 · 보호막', '받은 쪽 · 보호막')) and prev is not None and 'm' in prev and prev['sh'] is not None:
                who, n = capt.split(' · 보호막 ')
                assert int(n) == max(0, prev['sh'] - 1), (where, prev['m'], capt)
                assert who == ('받은 쪽' if prev['who'] == 'pres' else '제시한 쪽'), (where, prev['m'], capt)
        prev = it
    # 연속한 두 수의 보호막과 차례
    ms = [it for it in items if 'm' in it and it['sh'] is not None and it.get('st') not in ('blocked',)]
    for a, b in zip(ms, ms[1:]):
        if items.index(b) - items.index(a) == 2:
            assert b['sh'] == max(0, a['sh'] - 1) and a['who'] != b['who'], (where, a['m'], b['m'])


for i, (spec, text) in enumerate(zip(SPECS, LINES), 1):
    if spec == 'chapter':
        continue
    if spec['type'] in ('seq',):
        check_items(spec['items'], i)
    if spec['type'] in ('seqs', 'same'):
        for r in spec['rows']:
            check_items(r, i)
    if spec['type'] == 'all':
        for w, a in spec['moves']:
            w = w.split(' · ')[0].split(' 외 ')[0]
            assert w in WORDS and w[0] in g.firsts(spec['syl']), (i, w)
            assert not a or (a in WORDS and a[0] in g.firsts(w[-1])), (i, w, a)
        for w, why in spec.get('blocked', []):
            assert g.cont(w[-1]) < spec['sh'], (i, w)
    if spec['type'] == 'limit':
        assert spec['word'] in WORDS and spec['word'][-1] == spec['end'] and g.cont(spec['end']) == spec['k'], (i, spec)
    if spec['type'] == 'count':
        assert len(spec['words']) == g.cont(spec['syl']), (i, spec['syl'])
    if spec['type'] == 'pick13':
        assert len(spec['words']) == g.cont(spec['syl']) == 13, i

S = []
for spec, text in zip(SPECS, LINES):
    if spec == 'chapter':
        assert text.startswith('【'), text
        title = text.strip('【】')
        S.append({'type': 'chapter', 'text': title, 'title': title, 'sub': ''})
    else:
        assert not text.startswith('【'), text
        S.append(dict(spec, text=text))

CSS = r'''
/* 3강 */
.halfmask { position: absolute; left: 0; right: 0; bottom: 0; height: 50%; border-radius: 0 0 999px 999px; background: rgba(230,196,106,.5); transform-origin: 50% 100%; }
.gcol { display: flex; flex-direction: column; align-items: center; gap: 10px; padding-top: 20px; }
.gcol .mtag, .chip .mtag { font-size: 20px; }
.gcol.on { border-color: var(--gold); box-shadow: 0 0 0 8px rgba(230,196,106,.25), 0 20px 50px rgba(18,21,28,.10); }
.gwords { display: flex; gap: 12px; flex-wrap: wrap; justify-content: center; }
.gtext { font: 900 32px var(--body); color: var(--ink); white-space: nowrap; }
.gtext.sub { font-size: 26px; color: var(--muted); }
.gcol .arr { font-size: 40px; }
'''
build(S, title='템과 턴 보호막전', brand='3강 템과 턴 보호막전', scene_files=[HERE.parent / 'lecture2' / 'scenes2.js', HERE / 'scenes3.js'],
      out=HERE / 'lecture3.html', extra_css=CSS)
print(f'{len(S)} slides → {HERE / "lecture3.html"}')
