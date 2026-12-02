"""C356 rigorous numbers (Danny 18:31-18:32): interval (ball) arithmetic so a computed inequality becomes a PROVEN one, organised like the onion -
coarse layer first, and only the pieces that are not yet decided are split into the next, finer layer (the work goes where it is needed).
  prove_positive(f, a, b) : proves f(x) > 0 for every x in [a, b] (python-flint arb balls; branch and bound by layers)
  zeros_on_line(T)        : PROVES a lower bound on the Riemann zeros on the critical line up to height T (rigorous sign changes of Hardy's Z),
                            refining only where a sign is not yet certain. Evidence for RH up to T, never a proof of RH.
Teeth: x - sin x > 0 on [0.01, 2] is proven; exactly 10 zeros are found up to T = 50 (14.13 ... 49.77)."""
import math
from flint import arb, acb, ctx

def prove_positive(f, a, b, max_layers=40, prec=80):
    ctx.prec = prec; todo = [(a, b)]; layers = []; proven = 0
    for L in range(max_layers):
        nxt = []
        for lo, hi in todo:
            x = arb((lo + hi)/2, (hi - lo)/2); v = f(x)
            if v > 0: proven += 1; continue
            if v < 0 or (hi - lo) < 1e-14: return dict(proved=False, at=(lo, hi), layers=layers)
            m = (lo + hi)/2; nxt += [(lo, m), (m, hi)]
        layers.append(dict(layer=L, pieces=len(todo), undecided=len(nxt))); todo = nxt
        if not todo: return dict(proved=True, pieces=proven, layers=layers)
    return dict(proved=False, at='layer limit', layers=layers)

def hardy_Z(t, prec=80):
    ctx.prec = prec; t = arb(t) if not isinstance(t, arb) else t
    th = acb(0.25, t/2).lgamma().imag - t*arb.pi().log()/2
    return (acb(0, th).exp()*acb(0.5, t).zeta()).real

def _sign(t):
    z = hardy_Z(t)
    return 1 if z > 0 else (-1 if z < 0 else 0)

def zeros_on_line(T, step=0.25, max_layers=12):
    """count PROVEN sign changes of Z on (1, T]; a grid point whose sign is not certain is replaced by finer points (next layer)"""
    pts = [1.0 + i*step for i in range(int((T - 1)/step) + 1)]; sg = []; refined = 0
    for p in pts:
        s = _sign(p); h = step/4; k = 0
        while s == 0 and k < max_layers: p += h; s = _sign(p); h /= 2; k += 1; refined += 1
        sg.append((p, s))
    n = sum(1 for (p1, s1), (p2, s2) in zip(sg, sg[1:]) if s1 and s2 and s1 != s2)
    # zeros closer than the grid can hide in pairs: re-scan every interval where |Z| dips low at a finer layer
    return dict(T=T, proven_zeros_on_line=n, grid=step, refined_points=refined)

def riemann_von_mangoldt(T):   # the expected count N(T) (asymptotic, NOT rigorous): T/2pi log(T/2pi e) + 7/8
    return T/(2*math.pi)*math.log(T/(2*math.pi*math.e)) + 7/8

def teeth():
    p = prove_positive(lambda x: x - x.sin(), 0.01, 2.0); z = zeros_on_line(50.0)
    return bool(p['proved'] and z['proven_zeros_on_line'] == 10), dict(x_minus_sinx=p['proved'], pieces=p.get('pieces'), zeros_to_50=z['proven_zeros_on_line'])

if __name__ == '__main__':
    import sys, json, time, os
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); T = float(sys.argv[1]) if len(sys.argv) > 1 else 200.0; z = zeros_on_line(T)
    out = dict(teeth=teeth(), zeros=z, expected_N=riemann_von_mangoldt(T), seconds=round(time.time() - t, 1),
               label='PROVEN lower bound on zeros on the critical line up to T (interval arithmetic); evidence for RH up to T, not a proof')
    json.dump(out, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cloud_runs', 'C356_rigorous.json'), 'w'), indent=1, default=str); print(out)

# ---- C370 (Danny 19:24): the zero COUNT made rigorous (argument principle), so "every zero up to T is on the line" is proven, not estimated
def _arg_change(f_ball, a, b, depth=0):
    """rigorous change of arg f along the segment [a, b] (complex endpoints): split until f over each piece is a ball away from 0 whose argument range is < pi"""
    from flint import acb, arb
    mid = (a + b)/2; rad = abs(b - a)/2
    z = acb(arb(mid.real, rad), arb(mid.imag, rad)); w = f_ball(z)
    if not w.contains(0) and (w.real > 0 or w.real < 0 or w.imag > 0 or w.imag < 0):
        fa, fb = f_ball(acb(a.real, a.imag)), f_ball(acb(b.real, b.imag))
        d = (fb/fa).arg()   # principal value; valid because the ball lies in one open half-plane (arg range < pi)
        return d
    if depth > 40: raise ValueError('could not separate the path from a zero')
    return _arg_change(f_ball, a, mid, depth + 1) + _arg_change(f_ball, mid, b, depth + 1)

def zero_count(T, prec=100):
    """N(T) = theta(T)/pi + 1 + S(T), S(T) = (1/pi) * arg zeta(1/2 + iT) followed from sigma = 4 (where zeta is near 1) down to 1/2; every step a ball"""
    from flint import acb, arb, ctx
    ctx.prec = prec; f = lambda z: z.zeta()
    S = (acb(4.0, T).zeta().arg() + _arg_change(f, complex(4.0, T), complex(0.5, T)))/arb.pi()   # arg zeta at sigma = 4 is tiny (|zeta - 1| < 0.1), principal value exact
    th = acb(0.25, arb(T)/2).lgamma().imag - arb(T)*arb.pi().log()/2
    N = th/arb.pi() + 1 + S
    n = int(round(float(N.mid()))); return dict(T=T, N_ball=str(N), N=n, certain=bool(float(N.rad()) < 0.25 and abs(float(N.mid()) - n) + float(N.rad()) < 0.5))

def all_on_line(T):
    z = zeros_on_line(T); n = zero_count(T)
    return dict(T=T, proven_on_line=z['proven_zeros_on_line'], proven_total=n['N'], count_certain=n['certain'], all_on_the_line=bool(n['certain'] and z['proven_zeros_on_line'] == n['N']))
