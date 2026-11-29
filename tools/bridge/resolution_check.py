"""D2421: is D2418's k = 1 leftover (0.104) resolved? Same model, same equations, same start; the solver's largest step is cut to 5e-4 e-folds
from 4.5 e-folds before the end onward (the racetrack's period there is ~3e-3), 0.05 before that as in D2418."""
import numpy as np, json, time
from scipy.integrate import solve_ivp
src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]
ns = {}; exec(src, ns)
run = ns['run']; K0 = ns['K0']
# rebuild run with a two-piece max_step: patch solve_ivp inside run's globals
orig = ns['solve_ivp']
def piecewise(rhs, span, y0, **kw):
    a, b = span; cut = b - 3.0 - 4.5                 # N at 4.5 e-folds before the end of inflation (end at b - 3)
    kw1 = dict(kw, max_step=0.05); kw1.pop('dense_output', None)
    s1 = orig(rhs, [a, cut], y0, **kw1)
    s2 = orig(rhs, [cut, b], s1.y[:, -1], **dict(kw, max_step=5e-4))
    class Sol: pass
    S = Sol(); S.status = min(s1.status, s2.status); S.y = s2.y
    s1d = orig(rhs, [a, cut], y0, **dict(kw1, dense_output=True))
    def s1y(N): return s1d.sol(N)
    def solall(N):
        N = np.asarray(N, dtype=float)
        if N.ndim == 0: return s2.sol(N) if N >= cut else s1y(N)
        return np.concatenate([s1y(N[N < cut]), s2.sol(N[N >= cut])], axis=1) if (N < cut).any() else s2.sol(N)
    S.sol = solall; return S
ns['solve_ivp'] = piecewise
t0 = time.time(); r = run(0.1, 1, K0); r['seconds'] = time.time() - t0
print(r); json.dump(r, open('field_tests/results/d2421_resolution_check.json', 'w'), indent=1, default=float)
