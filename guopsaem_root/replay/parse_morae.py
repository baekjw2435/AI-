#!/usr/bin/env python3
"""Parse a morae.me export (schema_version 2) into rounds and pure-root segments (2026-12-10).

usage: parse_morae.py EXPORT.json DICT WORD_COUNT OUT.json
Round: from an 'rs' event (payload = start syllable, states = players in turn order) to the next 'rs'.
Moves: 'te' events in order; 'turn' is the index into states; input None = that player failed (lost the round).
A root segment is a maximal run of consecutive moves whose words are all in DICT and each legally follows the
previous word under the model's rule (the first word of the run must follow the syllable received before it).
Rule events inside a round are kept as markers with their move index: 'su' (skill use) and 'bc' (buffs: FLOOD,
STRONG_FLOOD, LOCK, ...). A segment is cut at any su marker (a skill changes the rules); buffs are recorded on the
segment as flags. LOCK does NOT forbid the syllable: in the records the locked player keeps sending it on the next
moves (2026-12-10 check on the 93-move game), so it is a penalty, not a change of the legal moves.
Match-level flags: skill mode on, letter-ban mode on (lb), phrase rule, flood setting.
"""
import json
import sys
from pathlib import Path

G = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(G / 'verifier_v3'))
from verify_v3 import ModelV3, conv  # noqa: E402


def follows(word, syl):
    return word[0] == syl or word[0] == conv(syl)


def main():
    src, dic, n, out = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
    words = set(dic.read_text(encoding='utf-8').split())
    assert len(words) == n
    d = json.loads(Path(src).read_text(encoding='utf-8'))
    rounds = []
    for m in d['matches']:
        mm = m['match']
        fl = mm.get('flavors')
        skill = (isinstance(fl, dict) and bool(fl.get('skill'))) or (isinstance(fl, list) and 'skill' in fl)
        lbmode = isinstance(fl, dict) and 'lb' in fl
        lbval = fl['lb'].get('value') if lbmode else None
        flood = fl.get('flood') if isinstance(fl, dict) else None
        names = {u['userId']: (u.get('nickname') or (u.get('user') or {}).get('nickname') or u['userId']) for u in mm.get('KKuTuMatchUser') or []}
        cur = None
        for e in m['events']:
            t = e['type']
            if t == 'rs':
                cur = {'match_id': m['match_id'], 'round': sum(1 for r in rounds if r['match_id'] == m['match_id']) + 1,
                       'start': e['payload'][0], 'players': [s['id'] for s in e['states']],
                       'names': [names.get(s['id'], s['id']) for s in e['states']],
                       'skill_mode': skill, 'letter_ban_mode': lbmode, 'letter_ban_value': lbval, 'flood': flood,
                       'phrase_rule': m['criteria'].get('phrase_rule'), 'banned_letters': mm.get('bannedLetters'),
                       'moves': [], 'markers': [], 'loser': None}
                rounds.append(cur)
            elif cur is None:
                continue
            elif t == 'te':
                if e.get('input') is None:
                    cur['loser'] = e.get('turn')
                else:
                    cur['moves'].append({'turn': e.get('turn'), 'word': e['input']})
            elif t == 'su':
                cur['markers'].append({'at_move': len(cur['moves']), 'kind': 'su', 'what': e.get('skill'), 'player': e.get('player')})
            elif t == 'bc':
                cur['markers'].append({'at_move': len(cur['moves']), 'kind': 'bc', 'what': e.get('buff'), 'args': e.get('args'),
                                       'from': e.get('from'), 'to': e.get('to')})
    for r in rounds:
        cut = sorted({mk['at_move'] for mk in r['markers'] if mk['kind'] == 'su'})
        segs, i, mv = [], 0, r['moves']
        prev = r['start']
        while i < len(mv):
            w = mv[i]['word']
            if w in words and follows(w, prev) and i not in cut:
                j, p = i, prev
                while j < len(mv) and mv[j]['word'] in words and follows(mv[j]['word'], p) and (j == i or j not in cut):
                    p = mv[j]['word'][-1]
                    j += 1
                flags = sorted({mk['what'] for mk in r['markers'] if mk['kind'] == 'bc' and i <= mk['at_move'] <= j})
                segs.append({'from': i, 'to': j, 'length': j - i, 'start_syllable': prev, 'buffs_inside': flags})
                prev = mv[j - 1]['word'][-1]
                i = j
            else:
                prev = w[-1]
                i += 1
        r['root_segments'] = segs
        r['illegal_or_unknown'] = sum(1 for k, x in enumerate(mv) if k and not follows(x['word'], mv[k - 1]['word'][-1]))
    out.write_text(json.dumps({'source_sha256': None, 'dictionary': str(dic), 'rounds': rounds}, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print('rounds', len(rounds))


if __name__ == '__main__':
    main()
