"""Find formulas from CubeMind's own numbers. No model is used.
A target is a series of numbers computed by a tool. The search tries sums of two powers c1*y^a + c2*y^b over a grid of exponents,
fits the two coefficients on a TRAINING range, and accepts a formula only if it also fits a HELD-OUT range it never saw
(the main lesson from the equation-discovery literature: a formula that only fits where it was built is not a discovery)."""
import itertools, math
from . import tools

EXPONENTS = [x / 2 for x in range(-6, 7)]          # -3 ... 3 in steps of 1/2

def _fit2(ys, vals, a, b):
    """Least squares for vals ~ c1 y^a + c2 y^b (2x2 normal equations)."""
    s11 = s12 = s22 = t1 = t2 = 0.0
    for y, v in zip(ys, vals):
        p, q = y ** a, y ** b; s11 += p * p; s12 += p * q; s22 += q * q; t1 += p * v; t2 += q * v
    det = s11 * s22 - s12 * s12
    if abs(det) < 1e-300: return None
    return (t1 * s22 - t2 * s12) / det, (s11 * t2 - s12 * t1) / det

def _rel_err(ys, vals, c1, c2, a, b):
    return max(abs(c1 * y ** a + c2 * y ** b - v) / max(abs(v), 1e-300) for y, v in zip(ys, vals))

TARGETS = {
    'E32 far out (x = 0)': {'f': lambda y: tools.E32(0.0, y), 'train': [2.5 + 0.25 * i for i in range(11)], 'held': [6.0 + 0.5 * i for i in range(7)],
                            'known': '2 zeta(3) y^1.5 + 4 zeta(2) y^-0.5 (record row 2)'},
    'potential far out (x = 0)': {'f': lambda y: tools._F(0.0, y), 'train': [8.0 + 0.5 * i for i in range(11)], 'held': [16.0 + 2.0 * i for i in range(6)],
                                  'known': '1 - 7.2983 y^-2 (record row 3)'},
}

def discover(name, tol=1e-6):
    t = TARGETS[name]; tr = [t['f'](y) for y in t['train']]; ho = [t['f'](y) for y in t['held']]
    best = None
    for a, b in itertools.combinations(EXPONENTS, 2):
        c = _fit2(t['train'], tr, a, b)
        if c is None: continue
        e_tr = _rel_err(t['train'], tr, *c, a, b); e_ho = _rel_err(t['held'], ho, *c, a, b)
        if best is None or e_ho < best['held_err']:
            best = {'a': a, 'b': b, 'c1': c[0], 'c2': c[1], 'train_err': e_tr, 'held_err': e_ho}
    best['accepted'] = best['held_err'] < tol
    best['formula'] = f"{best['c1']:.10g} y^{best['a']:g} + {best['c2']:.10g} y^{best['b']:g}"
    best['target'] = name; best['known'] = t['known']
    return best
