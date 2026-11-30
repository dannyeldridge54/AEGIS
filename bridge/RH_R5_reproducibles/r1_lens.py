import json, math, os, sys, time
import numpy as np, mpmath
from concurrent.futures import ProcessPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path.insert(0, ROOT)
mpmath.mp.dps = 25
def z(n): return float(mpmath.zetazero(n).imag)
if __name__ == '__main__':
    cache = os.path.join(ROOT, 'field_tests/results/riemann_zeta_zeros_2000.json')
    t0 = time.time()
    if os.path.exists(cache): T = json.load(open(cache))
    else:
        with ProcessPoolExecutor() as ex: T = list(ex.map(z, range(1, 2001), chunksize=50))
        json.dump(T, open(cache, 'w'))
    T = np.array(T); N = lambda t: t/(2*math.pi)*np.log(t/(2*math.pi*math.e)) + 7/8
    s = np.diff(N(T)); s = s/s.mean()
    pdf = dict(GUE=lambda x: 32/math.pi**2*x**2*np.exp(-4*x**2/math.pi), GOE=lambda x: math.pi/2*x*np.exp(-math.pi*x**2/4), Poisson=lambda x: np.exp(-x))
    from scipy import integrate, stats
    cdf = {k: (lambda f: (lambda x: np.array([integrate.quad(f, 0, v)[0] for v in np.atleast_1d(x)])))(f) for k, f in pdf.items()}
    ll = {k: float(np.mean(np.log(np.maximum(f(s), 1e-300)))) for k, f in pdf.items()}
    ks = {k: float(stats.kstest(s, cdf[k]).statistic) for k in pdf}
    small = float((s < 0.25).mean()); rng = np.random.default_rng(1)
    ctrl = [float((np.diff(np.sort(rng.uniform(0, len(s), len(s) + 1))) < 0.25).mean()) for _ in range(200)]
    p1 = float(np.percentile(ctrl, 1))
    from aegis_engine import lens
    lp = lens.log_periodic(np.arange(1, len(s) + 1), s + 1e-9); hu = lens.hurst(s)
    best = max(ll, key=ll.get); ok = best == 'GUE' and ks['GUE'] < ks['Poisson'] and small < p1
    out = dict(n_zeros=len(T), t_max=float(T[-1]), loglik_per_spacing=ll, KS=ks, small_frac_lt_0p25=small, poisson_ctrl_p1=p1, best=best, verdict='PASS' if ok else 'FAIL',
               lens=dict(log_periodic=lp, hurst=hu), seconds=time.time() - t0, lock='PREREG_D2630_RH_R1_LENS')
    json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2630_rh_r1_lens.json'), 'w'), indent=1, default=float)
    print(json.dumps({k: out[k] for k in ('n_zeros', 't_max', 'loglik_per_spacing', 'KS', 'small_frac_lt_0p25', 'poisson_ctrl_p1', 'best', 'verdict')}, default=float))
    print('lens', (lp or {}).get('verdict'), (lp or {}).get('p_value'), 'hurst', hu)
