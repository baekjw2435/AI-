#!/usr/bin/env python3
"""How often each root syllable was sent in a parsed morae.me export (2026-12-17).

usage: syllable_usage.py ROUNDS.json SYLLABLES.txt WORDS.txt OUT.json
ROUNDS.json comes from parse_morae.py. 'Sent' = a move whose word ends in the syllable, plus rounds that start with it
(every move counts, root word or not, skill/letter-ban rounds included; 'clean' = rounds with both modes off).
The exact syllable is counted; a dueum partner (e.g. 녓 / 엿) is a different position and is counted on its own.
WORDS.txt gives, per syllable, how many list words end in it (ways to send it) and start with it or its dueum form.
"""
import collections
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'verifier_v3'))
from verify_v3 import conv  # noqa: E402


def main():
    rounds, syl, words, out = sys.argv[1:5]
    R = json.loads(Path(rounds).read_text(encoding='utf-8'))['rounds']
    L = Path(syl).read_text(encoding='utf-8').split()
    W = Path(words).read_text(encoding='utf-8').split()
    end = collections.Counter(w[-1] for w in W)
    start = collections.Counter(w[0] for w in W)
    sent = {'all': collections.Counter(), 'clean': collections.Counter()}
    rnds = collections.defaultdict(set)
    played_start = collections.Counter()
    for r in R:
        keys = ['all'] + (['clean'] if not r['skill_mode'] and not r['letter_ban_mode'] else [])
        ends = ([r['start']] if r.get('start') else []) + [m['word'][-1] for m in r['moves'] if m['word']]
        for s in ends:
            for k in keys:
                sent[k][s] += 1
            rnds[s].add((r['match_id'], r['round']))
        for m in r['moves']:
            if m['word']:
                played_start[m['word'][0]] += 1
    rows = []
    for s in L:
        c = conv(s)
        rows.append({'syllable': s, 'dueum': c if c and c != s else None, 'sent_all': sent['all'][s],
                     'sent_clean': sent['clean'][s], 'rounds': len(rnds[s]), 'list_words_ending': end[s],
                     'list_words_starting_incl_dueum': start[s] + (start[c] if c and c != s else 0),
                     'played_words_starting': played_start[s]})
    meta = {'rounds': len(R), 'clean_rounds': sum(1 for r in R if not r['skill_mode'] and not r['letter_ban_mode']),
            'moves': sum(len(r['moves']) for r in R), 'source_sha256': json.loads(Path(rounds).read_text(encoding='utf-8')).get('source_sha256'),
            'syllables': syl, 'words': words}
    Path(out).write_text(json.dumps({'meta': meta, 'rows': rows}, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    z = [x['syllable'] for x in rows if x['sent_all'] == 0]
    print(len(L), 'never sent', len(z), 'sent 1', sum(1 for x in rows if x['sent_all'] == 1),
          'sent 2-3', sum(1 for x in rows if 2 <= x['sent_all'] <= 3))


if __name__ == '__main__':
    main()
