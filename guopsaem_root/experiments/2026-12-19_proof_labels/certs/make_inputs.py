#!/usr/bin/env python3
"""Recreate in.txt (numeric solver input) next to every pos.json in an extracted certificate tree.
Usage: tar xzf proof_labels_certs_2026-12-19.tar.gz; python3 make_inputs.py l1 l1s l2 l2s
Then: verify_v4 --dictionary words_2942.txt --expected-word-count 2942 --position pos.json --proof proof.v4.gz --input in.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'verifier_v3'))
from verify_v3 import ModelV3
import json
M = ModelV3((Path(__file__).resolve().parents[2] / '2026-12-19_testset_v1' / 'words_2942.txt').read_bytes(), 2942)
n = 0
for top in sys.argv[1:]:
    for p in Path(top).rglob('pos.json'):
        v, cnt, used = M.position(json.loads(p.read_text(encoding='utf-8')))
        (p.parent / 'in.txt').write_bytes(M.numeric_input(v, cnt)); n += 1
print(n, 'inputs written')
