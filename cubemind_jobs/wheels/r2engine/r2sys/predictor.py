"""Orders the queue (never writes verdicts). Learns the symmetry-vs-mass pattern seen in C380-C386:
rank fraction rises as the symmetry acting on the moduli weakens; tadpole cost ~ massive / ratio, ratio prior 2.7 (2407.16756 best LG case),
updated from every finished result. Score = P(full mass under the tadpole room) proxy + UCB exploration."""
import math
ROOM = 88.0; RATIO_PRIOR = 2.7
def features(params, data=None):
    d = data or {}
    return dict(g=d.get('G_SL_mod_J', params.get('G_SL_mod_J')), h_inv=d.get('h_inv', params.get('h_inv')), flip=tuple(params.get('flip', ())))
def fit(results):
    """least squares of rank fraction on log(1 + |G|): returns (a, b, n); prior slope negative if no data"""
    xs, ys = [], []
    for r in results:
        d = r['data']
        if r['ok'] and d.get('G_SL_mod_J') and d.get('dim_R30'): xs.append(math.log1p(d['G_SL_mod_J'])); ys.append(d['rank'] / d['dim_R30'])
    if len(xs) < 2: return 1.05, -0.1, len(xs)
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys); sxx = sum((x - mx) ** 2 for x in xs) or 1e-9
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx; return my - b * mx, b, len(xs)
def predicted(feat, a, b, n_mod=43):
    g = feat.get('g') or 1; frac = max(0.0, min(1.0, a + b * math.log1p(g)))
    massive = frac * n_mod; tad = massive / RATIO_PRIOR
    return frac, tad, (frac if tad <= ROOM else frac * ROOM / tad)
def reprioritise(L):
    res = L.results(); a, b, n = fit(res); total = len(res) + 1
    for tid, kind, params in L.queued():
        if kind == 'vortex_stage':          # hottest stage first, visible before dark at equal stage
            L.set_priority(tid, 10 - params.get('i', 0) - (0.5 if params.get('strand') == 'dark' else 0)); continue
        frac, tad, val = predicted(features(params), a, b)
        L.set_priority(tid, val + math.sqrt(2 * math.log(total + 1) / (1 + n)))
    return dict(a=a, b=b, n=n)
