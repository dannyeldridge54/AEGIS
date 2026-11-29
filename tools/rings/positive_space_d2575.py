"""D2575 (PREREG_D2575_POSITIVE_SPACE_ENGINE): chi = +12, strong-coupling xi, + positive layer c W0^2/Vol^(10/3)."""
import itertools, json, math
import numpy as np
src = open('tools/rings/hold_engine_d2559.py').read().split("Vv, xi0")[0]; g = {}; exec(src, g)
Z3 = 1.2020569; xi_t = 12*8.89274510040/(4*(2*math.pi)**3); gs_eff = (xi_t/(12*Z3/(2*(2*math.pi)**3)))**(-2/3); NRM = g['NRM']
def make_pos(c, W0, Ns):
    V0, xi = g['make'](12, gs_eff, W0, 1.0, 2*math.pi/Ns)
    def V(tb, ts):
        r = V0(tb, ts)
        if r is None: return None
        vol = (tb**1.5 - ts**1.5)/NRM
        return r[0] + c*W0*W0/vol**(10/3), r[1]
    return V, xi
rows, hits = [], []
for c, W0, Ns in itertools.product(np.logspace(-3, 3, 25), (1e-3, 1e-2, 0.1, 1), (2, 4, 8)):
    V, xi = make_pos(c, W0, Ns); m = [x for x in g['minima'](V) if x['Vol'] < 1e12]
    for x in m:
        r = dict(c=float(c), W0=W0, N_s=Ns, Vol=x['Vol'], tau_s=x['tau_s'], hess=x['hess'], V=x['V'], in_window=5e3 <= x['Vol'] <= 5e4, natural=0.1 <= c <= 10)
        rows.append(r)
        if r['in_window']: hits.append(r)
nat = [r for r in hits if r['natural']]
out = dict(xi=-xi_t, n_minima=len(rows), window_hits=hits, verdict='POSITIVE-HOLDS' if nat else ('TUNED-HOLD' if hits else 'NONE'))
json.dump(out | dict(all_minima=rows), open('field_tests/results/d2575_positive_space.json', 'w'), indent=1, default=float)
print(out['verdict'], 'minima', len(rows), 'window hits', len(hits), 'natural', len(nat))
for r in sorted(hits, key=lambda r: r['c'])[:12]: print({k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in r.items() if k != 'hess'}, [f'{e:.2g}' for e in r['hess']])
