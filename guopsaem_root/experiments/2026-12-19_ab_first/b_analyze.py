"""B first comparison: predict the value (W/L for the player to move) of the 827 non-static positions with >=2 options
and a confirmed value. Positions the 2 s search already proved are excluded from the evaluation set (U2).
No leakage features (no proof id, source, depth). Fold = labels_v1 fold (family based)."""
import json, sys, math, collections, statistics
import numpy as np
from pathlib import Path
sys.path.insert(0, '/home/user/AI-/.work/research/guopsaem_root/verifier_v3')
from verify_v3 import ModelV3
LAB = Path('/home/user/AI-/.work/research/guopsaem_root/experiments/2026-12-19_labels_v1')
AB = Path(sys.argv[1]); OUT = Path(sys.argv[2])
M = ModelV3((LAB.parent / '2026-12-19_testset_v1' / 'words_2942.txt').read_bytes(), 2942)
P = json.load(open(AB / 'b_positions.json'))
L = {}
for l in open(LAB / 'labels_v1.jsonl'):
    r = json.loads(l)
    if r['id'] in P: L[r['id']] = r
F = collections.defaultdict(dict)
for l in open(LAB / 'features_v1.jsonl'):
    f = json.loads(l)
    if f['item'] in L: F[f['item']][f['group']] = f
B = {}
for l in open(AB / 'b_pndn.jsonl'):
    r = json.loads(l); B[r['id']] = r


def lr(s):
    return math.log((s['dn'] + 1) / (s['pn'] + 1))


def feats(i):
    it = L[i]; b = B[i]; mv = list(F[i].values())
    v, cnt, used = M.position(it['position'])
    legal = [g for g in M.available[v] if cnt[g] > 0]
    nonstat = [m for m in mv if m['next_static'] == -1]
    x = {
        't2_pn': b['t2']['pn'], 't2_dn': b['t2']['dn'], 't2_ratio': b['t2']['dn'] / max(1, b['t2']['pn']), 't2_logratio': lr(b['t2']),
        'n200k_pn': b['n200k']['pn'], 'n200k_dn': b['n200k']['dn'], 'n200k_ratio': b['n200k']['dn'] / max(1, b['n200k']['pn']), 'n200k_logratio': lr(b['n200k']),
        'own_options': len(legal),
        'core_words': it['core_words'],
        'opp_options_min': min(m['opp_groups'] for m in mv),
        'opp_options_mean': statistics.mean(m['opp_groups'] for m in mv),
        'own_loops': sum(cnt[g] for g in legal if M.edges[g][0] == (v,) and M.edges[g][1] == v),
        'opp_loops_min': min(m['opp_self_loop_words'] for m in mv),
        'safe_moves': sum(1 for m in nonstat if m['opp_instant_wins'] == 0),
        'trap_frac': sum(1 for m in mv if m['next_static'] == 1 or m['opp_instant_wins'] > 0) / len(mv),
        'bottleneck_best': max(m['our_min_groups'] for m in mv),
        'mobility_mean': statistics.mean(m['our_mean_groups'] for m in mv),
    }
    return x


# a-priori direction (+1: larger -> W, -1: larger -> L, 0: no prior); reported, not used for fitting
PRIOR = {'t2_pn': -1, 't2_dn': 1, 't2_ratio': 1, 't2_logratio': 1, 'n200k_pn': -1, 'n200k_dn': 1, 'n200k_ratio': 1, 'n200k_logratio': 1,
         'own_options': 1, 'core_words': 0, 'opp_options_min': -1, 'opp_options_mean': -1, 'own_loops': 0, 'opp_loops_min': 0,
         'safe_moves': 1, 'trap_frac': -1, 'bottleneck_best': 1, 'mobility_mean': 1}
LOGF = {'t2_pn', 't2_dn', 't2_ratio', 'n200k_pn', 'n200k_dn', 'n200k_ratio', 'own_options', 'core_words', 'opp_options_min',
        'opp_options_mean', 'own_loops', 'opp_loops_min', 'safe_moves', 'bottleneck_best', 'mobility_mean'}
SETS = {
    'C_struct': ['own_options', 'core_words', 'opp_options_min', 'opp_options_mean', 'own_loops', 'opp_loops_min', 'safe_moves',
                 'trap_frac', 'bottleneck_best', 'mobility_mean'],
    'C_t2pndn': ['t2_pn', 't2_dn'],
    'C_struct+t2pndn': None,
    'C_n200kpndn': ['n200k_pn', 'n200k_dn'],
}
SETS['C_struct+t2pndn'] = SETS['C_struct'] + ['t2_pn', 't2_dn']


def auc(y, s):
    y = np.asarray(y); s = np.asarray(s, float)
    pos = s[y == 1]; neg = s[y == 0]
    if len(pos) == 0 or len(neg) == 0: return None
    order = np.argsort(np.concatenate([pos, neg]), kind='mergesort')
    allv = np.concatenate([pos, neg])[order]
    ranks = np.empty(len(allv)); i = 0
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1] == allv[i]: j += 1
        ranks[i:j + 1] = (i + j) / 2 + 1; i = j + 1
    r = np.empty(len(allv)); r[order] = ranks
    return float((r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def metrics(y, pred, score=None):
    y = np.asarray(y); pred = np.asarray(pred)
    nW = int((y == 1).sum()); nL = int((y == 0).sum())
    rw = float(((pred == 1) & (y == 1)).sum() / nW) if nW else None
    rl = float(((pred == 0) & (y == 0)).sum() / nL) if nL else None
    out = {'n': len(y), 'W': nW, 'L': nL, 'acc': float((pred == y).mean()), 'recall_W': rw, 'recall_L': rl,
           'bal_acc': (rw + rl) / 2 if rw is not None and rl is not None else None}
    if score is not None: out['auc'] = auc(y, score)
    return out


def tf(name, val):
    return math.log1p(val) if name in LOGF else val


def fit_logit(X, y, lam=1.0, iters=50):
    n, d = X.shape
    w = np.zeros(d + 1); Xb = np.hstack([X, np.ones((n, 1))])
    cw = np.where(y == 1, n / (2 * max(1, y.sum())), n / (2 * max(1, (1 - y).sum())))
    R = lam * np.eye(d + 1); R[-1, -1] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-Xb @ w))
        g = Xb.T @ (cw * (p - y)) + R @ w
        H = Xb.T @ (Xb * (cw * p * (1 - p))[:, None]) + R
        w -= np.linalg.solve(H + 1e-9 * np.eye(d + 1), g)
    return w


def cv_single(ids, X, y, folds, name):
    """direction and threshold chosen on the training folds only (max balanced accuracy), applied to the held-out fold"""
    pred = np.zeros(len(ids), int); score = np.zeros(len(ids)); dirs = {}
    for f in sorted(set(folds)):
        te = folds == f; tr = ~te
        best = None
        for sgn in (1, -1):
            s = sgn * X[tr]
            for t in np.unique(s):
                p = (s >= t).astype(int)
                m = metrics(y[tr], p)
                ba = m['bal_acc'] if m['bal_acc'] is not None else m['acc']
                if best is None or ba > best[0]: best = (ba, sgn, t)
        if best is None:
            best = (0, 1, np.inf)
        _, sgn, t = best; dirs[int(f)] = sgn
        score[te] = sgn * X[te]; pred[te] = (score[te] >= t).astype(int)
    return pred, score, dirs


def cv_logit(ids, Xm, y, folds):
    pred = np.zeros(len(ids), int); score = np.zeros(len(ids))
    for f in sorted(set(folds)):
        te = folds == f; tr = ~te
        mu = Xm[tr].mean(0); sd = Xm[tr].std(0); sd[sd == 0] = 1
        w = fit_logit((Xm[tr] - mu) / sd, y[tr])
        z = np.hstack([(Xm[te] - mu) / sd, np.ones((te.sum(), 1))]) @ w
        score[te] = z; pred[te] = (z >= 0).astype(int)
    return pred, score


def report(ids, y, pred, score, fam):
    rows = {'overall': metrics(y, pred, score)}
    keep = np.array([fam[i] != 'F:v1:L02' for i in ids])
    rows['excl_L02'] = metrics(y[keep], pred[keep], score[keep]) if keep.any() else None
    per = {}
    for fm in sorted(set(fam[i] for i in ids)):
        k = np.array([fam[i] == fm for i in ids])
        per[fm] = metrics(y[k], pred[k], score[k])
    rows['per_family'] = per
    def mean_of(key):
        v = [m[key] for m in per.values() if m.get(key) is not None]
        return float(np.mean(v)) if v else None
    rows['family_mean'] = {k: mean_of(k) for k in ('acc', 'recall_W', 'recall_L', 'bal_acc', 'auc')}
    return rows


def main():
    ids_all = sorted(B)
    X = {i: feats(i) for i in ids_all}
    fam = {i: L[i]['family'] for i in ids_all}
    # set summary
    summary = {'positions': len(ids_all), 'value': dict(collections.Counter(L[i]['position_value'] for i in ids_all))}
    t2 = collections.Counter((B[i]['t2']['result'], L[i]['position_value']) for i in ids_all)
    n2 = collections.Counter((B[i]['n200k']['result'], L[i]['position_value']) for i in ids_all)
    summary['t2_result_vs_value'] = {f'{a}/{b}': c for (a, b), c in sorted(t2.items())}
    summary['n200k_result_vs_value'] = {f'{a}/{b}': c for (a, b), c in sorted(n2.items())}
    conflicts = [i for i in ids_all if (B[i]['t2']['result'] == 'win' and L[i]['position_value'] != 'W') or (B[i]['t2']['result'] == 'loss' and L[i]['position_value'] != 'L')]
    summary['t2_conflicts'] = conflicts
    U = [i for i in ids_all if B[i]['t2']['result'] == 'unknown']
    summary['U2'] = {'n': len(U), 'value': dict(collections.Counter(L[i]['position_value'] for i in U)),
                     'families': dict(collections.Counter(fam[i] for i in U)),
                     'folds': dict(collections.Counter(L[i]['fold'] for i in U)),
                     'n200k_unknown_in_U2': sum(1 for i in U if B[i]['n200k']['result'] == 'unknown'),
                     't2_mid_calls_median': statistics.median(B[i]['t2']['mid_calls'] for i in U),
                     'n200k_seconds_median': statistics.median(B[i]['n200k']['seconds'] for i in U)}
    y = np.array([1 if L[i]['position_value'] == 'W' else 0 for i in U])
    folds = np.array([L[i]['fold'] for i in U])
    res = {'summary': summary, 'baselines': {}, 'single': {}, 'combined': {}}
    # baselines
    res['baselines']['always_W'] = report(U, y, np.ones(len(U), int), np.zeros(len(U)), fam)
    res['baselines']['always_L'] = report(U, y, np.zeros(len(U), int), np.zeros(len(U)), fam)
    maj = np.zeros(len(U), int)
    for f in set(folds):
        tr = folds != f; maj[folds == f] = int(y[tr].mean() >= 0.5)
    res['baselines']['train_majority'] = report(U, y, maj, np.zeros(len(U)), fam)
    # single features
    for name in PRIOR:
        col = np.array([tf(name, X[i][name]) for i in U], float)
        pred, score, dirs = cv_single(U, col, y, folds, name)
        r = report(U, y, pred, score, fam)
        r['prior_direction'] = PRIOR[name]
        r['auc_larger_is_W'] = auc(y, col)
        r['cv_directions'] = dirs
        res['single'][name] = r
    for cname, cols in SETS.items():
        Xm = np.array([[tf(c, X[i][c]) for c in cols] for i in U], float)
        pred, score = cv_logit(U, Xm, y, folds)
        r = report(U, y, pred, score, fam); r['features'] = cols
        res['combined'][cname] = r
    res['features_U2'] = {i: X[i] for i in U}
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
    # short print
    print(json.dumps(summary, ensure_ascii=False))
    def line(name, r):
        o = r['overall']; e = r['excl_L02']; fm = r['family_mean']
        f = lambda v: '-' if v is None else f'{v:.3f}'
        print(f"{name:22s} acc {f(o['acc'])} rW {f(o['recall_W'])} rL {f(o['recall_L'])} bal {f(o['bal_acc'])} auc {f(o.get('auc'))} | exL02 bal {f(e['bal_acc'])} auc {f(e.get('auc'))} | fam bal {f(fm['bal_acc'])} auc {f(fm['auc'])}")
    for k, r in res['baselines'].items(): line(k, r)
    for k, r in res['single'].items(): line(k, r); print('   prior', r['prior_direction'], 'auc(larger=W)', None if r['auc_larger_is_W'] is None else round(r['auc_larger_is_W'], 3), 'dirs', r['cv_directions'])
    for k, r in res['combined'].items(): line(k, r)


main()
