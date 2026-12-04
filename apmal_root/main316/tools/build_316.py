#!/usr/bin/env python3
"""주요 루트 음절 64개를 '주요 루트 단어 316개'만으로 다시 풀기 위한 자료와 검사.

usage: python3 apmal_root/main316/tools/build_316.py

왜 316단어로 풀어도 되나 (사용자 제안, 2026-12-04)
  1) 돌림단어(source/루트단어_짝.txt)는 둘씩 짝이다(견확↔확견). 짝 단어 a를 내면 상대가 받는 음절에서
     짝 b를 낼 수 있고, b를 내면 a를 낸 사람이 원래 받았던 음절을 그대로 다시 받는다.
     원래 이기던 쪽은 상대가 짝 하나를 낼 때마다 나머지 하나로 바로 돌려주고, 자기는 짝 단어를 먼저
     내지 않으면 된다. 그러면 짝이 아닌 단어로 하는 게임은 그대로이고 차례도 그대로라서 승패가 같다.
     조건: 짝이 서로 겹치지 않고(단어마다 짝이 하나), 되돌려준 뒤 받는 음절이 정확히 같아야 한다
     (두음 때문에 다른 음절에서 a를 낼 수 있으면 안 됨). 아래 검사 A가 이것을 확인한다.
  2) 돌림단어를 빼면, 주요 음절에서 시작한 게임에서 받을 수 있는 음절은 주요 음절 64개뿐이다
     (주요 루트 단어 316개의 첫 음절이 모두 주요 음절). 희귀 루트 단어는 희귀 음절(또는 그 두음)로
     끝나므로 주요 음절을 받았을 때 낼 수 없다. 그래서 희귀 루트 단어는 주요 음절 게임에서 한 번도
     낼 수 없는 단어다. 아래 검사 B가 이것을 확인한다.
  1)과 2)로, 주요 음절 루트의 승패는 534단어(words_534.txt)와 316단어(words_316.txt)에서 같다.
  316단어 게임의 결과는 지금까지와 같이 solver_v5 증명서를 verify_v4가 수락 조건 8개로 수락해야 확정이다.

쓰는 것 (apmal_root/main316/)
  words_316.txt                 뒤집은 주요 루트 단어 316개를 정렬해 공백 하나로 이음(줄바꿈 없음, ModelV3 사전)
  plans/roots_main64.jsonl      주요 음절 64개 루트 국면(번호는 apmal_root/plans/roots.jsonl과 같음)
  build_316.json                셈, 검사 결과, sha256
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]          # apmal_root/main316
AP = HERE.parent                                     # apmal_root
REPO = AP.parent
sys.path.insert(0, str(REPO / 'guopsaem_root' / 'verifier_v3'))
from verify_v3 import conv, ModelV3  # noqa: E402


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def syllable_file(path):
    out = {}
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if not line:
            continue
        s, rest = line.split(':', 1)
        out[s.strip()] = [w.strip() for w in rest.split(',') if w.strip()]
    return out


def dueum_ok(w, s):
    """앞말잇기: 음절 s를 받았을 때 w를 낼 수 있음 = w의 끝 음절이 s 또는 conv(s)."""
    return w[-1] == s or w[-1] == conv(s)


def main():
    src = AP / 'source'
    main_syl = syllable_file(src / '루트단어_음절1.txt')
    rare_syl = syllable_file(src / '루트단어_음절2.txt')
    pair_lines = [[w.strip() for w in ln.split(',') if w.strip()]
                  for ln in (src / '루트단어_짝.txt').read_text(encoding='utf-8-sig').splitlines() if ln.strip()]
    mains = sorted(main_syl)
    main_words = sorted({w for ws in main_syl.values() for w in ws})
    rare_words = sorted({w for ws in rare_syl.values() for w in ws})
    pair_words = sorted({w for p in pair_lines for w in p})
    all534 = (AP / 'words_534.txt').read_text(encoding='utf-8').split()
    assert len(mains) == 64 and len(main_words) == 316, (len(mains), len(main_words))
    assert sorted(w[::-1] for w in set(main_words) | set(rare_words) | set(pair_words)) == sorted(all534), \
        '세 파일을 합친 것이 words_534.txt와 다름'
    assert not (set(main_words) & set(pair_words)) and not (set(rare_words) & set(pair_words)), \
        '음절 파일과 짝 파일에 함께 있는 단어가 있음'
    # 음절1과 음절2에 함께 있는 단어는 두음 때문(예: 룰을 받으면 ~눌 단어도 낼 수 있음: 졸눌, 눌눌)일 때만 허용
    both = sorted(set(main_words) & set(rare_words))
    for w in both:
        assert any(w in ws and conv(s) == w[-1] and w[-1] in main_syl for s, ws in rare_syl.items()), w
    rare_words = sorted(set(rare_words) - set(main_words))     # 희귀 루트 단어 중 주요 단어가 아닌 것

    # 검사 A: 돌림단어 짝
    partner = collections.defaultdict(set)
    for p in pair_lines:
        assert len(p) == 2, p
        partner[p[0]].add(p[1])
        partner[p[1]].add(p[0])
    assert all(len(v) == 1 for v in partner.values()), '짝이 둘 이상인 단어'
    pairs = sorted({tuple(sorted((a, next(iter(b))))) for a, b in partner.items()})
    assert len(pairs) * 2 == len(pair_words) == 104
    # 게임 중 받을 수 있는 음절: 루트 음절 + 534단어 아무거나의 첫 음절(뒤집은 단어의 끝 음절)
    receivable = set(mains) | set(rare_syl) | {rw[-1] for rw in all534}
    a_checks = []
    for a, b in pairs:
        for x, y in ((a, b), (b, a)):
            # x를 낸 뒤 상대는 x[0]을 받음. y를 낼 수 있어야 하고(y 끝 = x[0] 그대로), y를 내면 x를 낸 사람이
            # y[0]을 받음 = x를 낼 때 받았던 음절이어야 함. x는 x[-1]을 받았을 때만 낼 수 있어야 함(두음으로 다른 음절 X).
            exact = y[-1] == x[0] and y[0] == x[-1]
            other_src = sorted(s for s in receivable if s != x[-1] and conv(s) == x[-1])
            a_checks.append({'word': x, 'partner': y, 'exact_return': exact, 'dueum_other_sources': other_src})
    ok_a = all(c['exact_return'] and not c['dueum_other_sources'] for c in a_checks)
    assert ok_a, [c for c in a_checks if not (c['exact_return'] and not c['dueum_other_sources'])]

    # 검사 B: 돌림단어를 뺀 430단어에서 주요 음절로 시작하면 주요 음절만 받고, 희귀 단어는 낼 수 없다
    w430 = main_words + rare_words
    seen, stack = set(mains), list(mains)
    while stack:
        s = stack.pop()
        for w in w430:
            if dueum_ok(w, s) and w[0] not in seen:
                seen.add(w[0])
                stack.append(w[0])
    rare_playable = sorted({w for w in rare_words for s in seen if dueum_ok(w, s)})
    ok_b = seen == set(mains) and not rare_playable
    assert ok_b, (sorted(seen - set(mains)), rare_playable)
    assert all(w[0] in main_syl for w in main_words), '주요 루트 단어의 첫 음절이 주요 음절이 아님'
    for s, ws in main_syl.items():
        assert all(dueum_ok(w, s) for w in ws), s

    # 사전과 국면 목록
    rwords = sorted(w[::-1] for w in main_words)
    assert set(rwords) <= set(all534)
    out = HERE / 'words_316.txt'
    out.write_text(' '.join(rwords), encoding='utf-8')
    m = ModelV3(out.read_bytes(), 316)
    assert sorted(m.words) == rwords
    plan_src = [json.loads(x) for x in (AP / 'plans' / 'roots.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
    plan = [it for it in plan_src if it['initial_syllable'] in main_syl]
    assert len(plan) == 64
    (HERE / 'plans').mkdir(exist_ok=True)
    (HERE / 'plans' / 'roots_main64.jsonl').write_text(
        ''.join(json.dumps(it, ensure_ascii=False) + '\n' for it in plan), encoding='utf-8')

    info = {
        'what': '주요 루트 음절 64개를 주요 루트 단어 316개(source/루트단어_음절1.txt)만으로 푼다',
        'why': '돌림단어 52쌍은 되돌려주기로 승패를 바꾸지 못하고(검사 A), 돌림단어를 빼면 주요 음절 게임에서 '
               '희귀 루트 단어를 낼 수 없다(검사 B). 그래서 주요 음절 루트의 승패는 534단어와 316단어에서 같다.',
        'user_ok': '2026-12-04 사용자: "응응 다시 풀어봐 미확정들도 다시 푸는것도 나쁘지 않겠네 이걸로"',
        'counts': {'main_syllables': 64, 'main_words': len(main_words), 'rare_words': len(rare_words),
                   'pair_words': len(pair_words), 'pairs': len(pairs), 'words_534': len(all534),
                   'in_both_main_and_rare_by_dueum': both},
        'check_A_pairs_cancel': ok_a,
        'check_B_rare_unreachable': ok_b,
        'pair_checks': a_checks,
        'sha256': {'source/루트단어_음절1.txt': sha(src / '루트단어_음절1.txt'),
                   'source/루트단어_음절2.txt': sha(src / '루트단어_음절2.txt'),
                   'source/루트단어_짝.txt': sha(src / '루트단어_짝.txt'),
                   'words_534.txt': sha(AP / 'words_534.txt'),
                   'main316/words_316.txt': sha(out),
                   'main316/plans/roots_main64.jsonl': sha(HERE / 'plans' / 'roots_main64.jsonl')},
    }
    (HERE / 'build_316.json').write_text(json.dumps(info, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('검사 A(돌림단어 52쌍 되돌려주기):', ok_a, ' 검사 B(희귀 단어 낼 수 없음):', ok_b)
    print('words_316.txt', info['sha256']['main316/words_316.txt'])


if __name__ == '__main__':
    main()
