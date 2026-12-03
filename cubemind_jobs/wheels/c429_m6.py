import sys, math, json, numpy as np
sys.path.insert(0, '.'); import fermion as F
RV = 6.74e4 ** -0.5
def build6(x, rfree=False):
    u = x[0:3] + 1j * x[3:6]; d = x[6:9] + 1j * x[9:12]; de = x[12] + 1j * x[13]
    if rfree: r = abs(x[17]); 
    else: r = RV
    Yu = F.dp1(u, r, de); Yd = F.dp1(d, r, de); Ye = Yd.copy()
    for Y, a in ((Yu, x[14]), (Yd, x[15]), (Ye, x[16])):
        s = np.linalg.svd(Y, compute_uv=False).max(); Y[0, 0] += a * RV * s
    return Yu, Yd, Ye, Yu @ Yu.T
def chi2(x, rfree=False):
    try: P = F.pulls(F.observables(*build6(x, rfree)))
    except Exception: return 1e9
    return sum(p * p for p in P.values())
def fit(rfree=False, nseed=64, seed=1):
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed); best = None; n = 18 if rfree else 17
    for _ in range(nseed):
        x0 = rng.normal(size=n)
        res = minimize(lambda x: chi2(x, rfree), x0, method='Nelder-Mead', options=dict(maxiter=8000, xatol=1e-9, fatol=1e-9))
        if best is None or res.fun < best.fun: best = res
    P = F.pulls(F.observables(*build6(best.x, rfree))); k = 13 + (1 if rfree else 0)
    return dict(chi2=best.fun, dof=15 - k, a=[float(v) for v in best.x[14:17]], r=(abs(best.x[17]) if rfree else RV), pulls={a: round(b, 2) for a, b in P.items()}, lights={a: F.light(b) for a, b in P.items()})
if __name__ == '__main__':
    out = dict(M6=fit(False), M6r=fit(True)); json.dump(out, open('cloud_runs/C429/M6.json', 'w'), indent=1)
    for k, v in out.items(): print(k, 'chi2 %.1f dof %d' % (v['chi2'], v['dof']), 'a', [round(a, 2) for a in v['a']], 'r %.4f' % v['r'], 'OUT:', [a for a, b in v['lights'].items() if b == 'OUT'])
