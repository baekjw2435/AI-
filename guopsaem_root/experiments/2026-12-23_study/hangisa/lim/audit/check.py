#!/usr/bin/env python3
"""Independent checker of strategy certificates for the word-chain game.

Written from the rules of the game only. Nothing is assumed about who wins: every word kind the
opponent O can say is tried at every O turn, and the only thing used to avoid repeated work is the
literal memo (syllable, side to move, used counts).

Usage: check.py file.json ...      exit status 0 only if every file passes
"""
import json
import sys
import unicodedata


class Reject(Exception):
    """The certificate does not prove that P wins. args = (reason, line of play or None)"""


def no_dup(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise Reject("duplicate JSON key %r" % k, None)
        d[k] = v
    return d


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=no_dup)


def key_of(word):
    return word[0] + word[-1]


def read_board(board):
    """-> total[key] = number of distinct words, moves[syllable] = sorted keys sayable there.

    Counting words by key is only right if a syllable that lists one word of a key lists every word of
    that key; that is checked here and not taken on trust."""
    if not isinstance(board, dict):
        raise Reject("board is not an object", None)
    words = {}
    for s, lst in board.items():
        if not isinstance(lst, list):
            raise Reject("list of %r is not a list" % s, None)
        for w in lst:
            if not isinstance(w, str) or not w:
                raise Reject("bad word %r" % (w,), None)
            if not unicodedata.is_normalized("NFC", w):
                raise Reject("word not in composed form %r" % w, None)
            words.setdefault(key_of(w), set()).add(w)
    moves = {}
    for s, lst in board.items():
        here = {}
        for w in lst:
            here.setdefault(key_of(w), set()).add(w)
        for k, ws in here.items():
            if ws != words[k]:
                raise Reject("syllable %r lists %d of the %d words of kind %r: kinds not interchangeable"
                             % (s, len(ws), len(words[k]), k), None)
        moves[s] = sorted(here)
    return {k: len(ws) for k, ws in words.items()}, moves


def state_string(syl, keys, used):
    return syl + "|" + ",".join(sorted("%s:%d" % (k, n) for k, n in zip(keys, used) if n > 0))


def check(cert):
    """Walk every line of play. Returns statistics, or raises Reject."""
    for f in ("board", "start", "first", "allowed", "policy"):
        if f not in cert:
            raise Reject("field %r missing" % f, None)
    total, moves = read_board(cert["board"])
    first, start, policy = cert["first"], cert["start"], cert["policy"]
    if first not in ("P", "O"):
        raise Reject("first is %r" % (first,), None)
    if not isinstance(start, str) or len(start) != 1:
        raise Reject("start is %r" % (start,), None)
    if not isinstance(policy, dict) or not isinstance(cert["allowed"], list):
        raise Reject("policy or allowed has the wrong type", None)
    allowed = set(cert["allowed"])
    keys = sorted(total)
    index = {k: i for i, k in enumerate(keys)}
    size = [total[k] for k in keys]

    used_p_keys = set()
    touched = set()          # policy entries really looked up
    nowhere = set()          # syllables reached by O that have no list at all
    depth = {}               # finished state -> largest number of P moves from there on

    line = []                # the moves from the start to the top of the stack

    def successors(state):
        syl, turn, used = state
        here = moves.get(syl)
        if here is None:
            here = ()
            if turn == "O":
                nowhere.add(syl)
        if turn == "O":
            out = [k for k in here if used[index[k]] < size[index[k]]]
        else:
            if not any(used[index[k]] < size[index[k]] for k in here):
                raise Reject("P has no unused word at %r and loses" % syl, list(line))
            name = state_string(syl, keys, used)
            if name not in policy:
                raise Reject("no policy entry for state %r" % name, list(line))
            k = policy[name]
            touched.add(name)
            if k not in allowed:
                raise Reject("policy says %r in state %r, which is not an allowed kind" % (k, name), list(line))
            if k not in here:
                raise Reject("policy says %r in state %r, which cannot be said there" % (k, name), list(line))
            if used[index[k]] >= size[index[k]]:
                raise Reject("policy says %r in state %r, all %d words used" % (k, name, size[index[k]]), list(line))
            used_p_keys.add(k)
            out = [k]
        other = "O" if turn == "P" else "P"
        res = []
        for k in out:
            i = index[k]
            res.append((k, (k[1], other, used[:i] + (used[i] + 1,) + used[i + 1:])))
        return res

    root = (start, first, (0,) * len(keys))
    # frame: [state, successors, next position, best depth so far]
    stack = [[root, successors(root), 0, 0]]
    while stack:
        fr = stack[-1]
        if fr[2] < len(fr[1]):
            k, child = fr[1][fr[2]]
            fr[2] += 1
            if child in depth:
                fr[3] = max(fr[3], depth[child])
            else:
                line.append((fr[0][1], k))
                stack.append([child, successors(child), 0, 0])
        else:
            d = fr[3] + (1 if fr[0][1] == "P" else 0)
            depth[fr[0]] = d
            stack.pop()
            if stack:
                line.pop()
                stack[-1][3] = max(stack[-1][3], d)
    return {"states": len(depth),
            "p_states": sum(1 for s in depth if s[1] == "P"),
            "ends": sum(1 for s in depth if s[1] == "O" and depth[s] == 0
                        and not any(s[2][index[k]] < size[index[k]] for k in moves.get(s[0], ()))),
            "keys": len(used_p_keys),
            "max_p": depth[root],
            "policy": len(policy), "looked_up": len(touched),
            "allowed": len(allowed), "kinds": len(keys), "words": sum(size),
            "no_list": len(nowhere)}


def show_line(line):
    if line is None:
        return "(before play)"
    return " ".join("%s:%s" % m for m in line) if line else "(at the start)"


def main(paths):
    good = bad = 0
    for p in paths:
        try:
            cert = load(p)
            r = check(cert)
        except Reject as e:
            bad += 1
            print("FAIL %s: %s | line: %s" % (p, e.args[0], show_line(e.args[1])))
            continue
        except (ValueError, OSError) as e:
            bad += 1
            print("FAIL %s: unreadable: %s" % (p, e))
            continue
        good += 1
        print("PASS %s: first=%s states=%d (P turns %d, ends %d) distinct_P_keys=%d max_P_moves=%d "
              "allowed=%d policy=%d looked_up=%d board: %d words %d kinds; end syllables without list %d"
              % (p, cert["first"], r["states"], r["p_states"], r["ends"], r["keys"], r["max_p"], r["allowed"],
                 r["policy"], r["looked_up"], r["words"], r["kinds"], r["no_list"]), flush=True)
    print("checked %d passed %d failed %d" % (good + bad, good, bad))
    return 0 if bad == 0 and good > 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
