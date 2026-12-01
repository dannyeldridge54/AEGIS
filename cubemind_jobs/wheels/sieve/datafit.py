"""THE SIEVE - fit and compare pasted equations against data (SIEVE_MASTER_PLAN section 4; test T6).
fit(text, data, params0, sigma): parameters = the symbols that are not data columns; LM (sieve.fit.lm) on (y - f)/sigma; Fisher errors.
compare(texts, data): BIC = chi2 + k ln n, plus description length (sympy count_ops); the simplest model within delta BIC < 2 of the best wins."""
import math
import numpy as np
import sympy as sp
from sieve import equation_system as EQ, fit as FT

class _P:
    def __init__(self, f, cols, params, data, y, sigma, scale):
        self.f, self.cols, self.params, self.data, self.y, self.sigma, self.scale = f, cols, params, data, y, sigma, scale
        self.keys = params; self.nevals = 0
    def model(self, u):
        args = {**{c: self.data[c] for c in self.cols}, **{p: u[i]*self.scale[i] for i, p in enumerate(self.params)}}
        return np.asarray(self.f(**args), dtype=float)*np.ones_like(self.y)
    def eval(self, u):
        self.nevals += 1
        with np.errstate(all='ignore'): r = (self.model(u) - self.y)/self.sigma
        r = np.where(np.isfinite(r), r, 1e6)
        return dict(r=r, names=[f'd{i}' for i in range(len(r))], cond={}, score=0, lights={}, kinds={f'd{i}': 'pull' for i in range(len(r))})

def _setup(text, data, target=None):
    eqs = EQ.parse(text); eq = eqs[0]
    if eq['rhs'] is None: raise ValueError('a fit needs an equation "y = f(x, parameters)"')
    lhs = eq['lhs']; ycol = target or (str(lhs) if lhs.is_Symbol else None)
    if ycol is None or ycol not in data: raise ValueError(f'the left side must be a data column (got {lhs}); columns: {sorted(data)}')
    rhs = eq['rhs']; syms = sorted(rhs.free_symbols, key=str); cols = [str(s) for s in syms if str(s) in data]; params = [str(s) for s in syms if str(s) not in data]
    f0 = sp.lambdify(syms, rhs, 'numpy'); names = [str(s) for s in syms]
    f = lambda **kw: f0(*[kw[n] for n in names])
    return eq, ycol, cols, params, f, rhs

def fit(text, data, params0=None, sigma=None, target=None):
    data = {k: np.asarray(v, dtype=float) for k, v in data.items()}
    eq, ycol, cols, params, f, rhs = _setup(text, data, target); y = data[ycol]
    sig = np.asarray(sigma if sigma is not None else np.maximum(1e-12, 1e-3*np.abs(y)), dtype=float)*np.ones_like(y)
    p0 = np.array([float((params0 or {}).get(p, 1.0)) for p in params]); scale = np.where(p0 != 0, np.abs(p0), 1.0)
    P = _P(f, cols, params, data, y, sig, scale); u0 = p0/scale
    # unbounded LM in scaled units (the box clip of sieve.fit is for the UFE dials; here we keep a wide box by rescaling)
    best = None
    for start in (u0, u0*2, u0*0.5, -u0):
        u, ev, J, hist = _lm_free(P, start)
        c2 = float(np.sum(ev['r']**2))
        if best is None or c2 < best[0]: best = (c2, u, J)
    c2, u, J = best; n, k = len(y), len(params)
    F = J.T @ J; C = np.linalg.pinv(F); err = np.sqrt(np.maximum(np.diag(C), 0))*scale
    from scipy.stats import chi2 as _c2
    dof = max(n - k, 1)
    return dict(equation=eq['text'], target=ycol, columns=cols, params={p: float(u[i]*scale[i]) for i, p in enumerate(params)}, errors={p: float(err[i]) for i, p in enumerate(params)},
                chi2=c2, dof=dof, chi2_dof=c2/dof, p_value=float(_c2.sf(c2, dof)), n=n, k=k, bic=c2 + k*math.log(n), ops=int(sp.count_ops(rhs)), evals=P.nevals)

def _lm_free(P, u0, iters=200, mu=1e-3):
    u = np.array(u0, float); ev = P.eval(u); f = float(np.sum(ev['r']**2))
    def jac(u):
        J = np.zeros((len(ev['r']), len(u)))
        for j in range(len(u)):
            h = 1e-6*max(1.0, abs(u[j])); a = u.copy(); b = u.copy(); a[j] += h; b[j] -= h
            J[:, j] = (P.eval(a)['r'] - P.eval(b)['r'])/(2*h)
        return J
    J = jac(u); hist = []
    for it in range(iters):
        g = J.T @ ev['r']; A = J.T @ J; D = np.diag(np.maximum(np.diag(A), 1e-12))
        try: step = -np.linalg.solve(A + mu*D, g)
        except np.linalg.LinAlgError: mu *= 10; continue
        un = u + step; evn = P.eval(un)
        with np.errstate(all='ignore'): fn = float(np.sum(evn['r']**2))
        if fn < f: u, ev, f = un, evn, fn; mu = max(mu/3, 1e-12); J = jac(u); hist.append(f)
        else:
            mu *= 4
            if mu > 1e12: break
        if np.linalg.norm(step) < 1e-12*(1 + np.linalg.norm(u)): break
    return u, ev, J, hist

def compare(texts, data, sigma=None, params0=None):
    rows = []
    for t in texts:
        try: r = fit(t, data, (params0 or {}).get(t) if isinstance(params0, dict) and t in (params0 or {}) else params0, sigma); rows.append(r)
        except Exception as e: rows.append(dict(equation=t, error=f'{type(e).__name__}: {e}'))
    ok = [r for r in rows if 'bic' in r]
    if not ok: return dict(ranking=rows, winner=None, why='no model could be fitted')
    bmin = min(r['bic'] for r in ok)
    close = sorted((r for r in ok if r['bic'] - bmin < 2), key=lambda r: (r['k'], r['ops'], r['bic']))
    win = close[0]; ok.sort(key=lambda r: r['bic'])
    why = f"lowest BIC {bmin:.4g}; among the models within 2 of it, the simplest ({win['k']} parameters, {win['ops']} operations) wins"
    return dict(ranking=ok + [r for r in rows if 'error' in r], winner=win['equation'], why=why)

def selftest():
    """T6: Kepler T^2 = k a^3 recovers k to 1e-6; compare picks a*x^b over a cubic on power-law data"""
    a = np.linspace(0.4, 30, 25); k = 1.0000397; T = np.sqrt(k*a**3)
    r = fit('T = sqrt(k*a^3)', dict(a=a, T=T), dict(k=0.5), sigma=1e-6*T)
    ok1 = abs(r['params']['k'] - k) < 1e-6
    x = np.linspace(1, 10, 40); y = 2.5*x**1.7
    c = compare(['y = a*x^b', 'y = c0 + c1*x + c2*x^2 + c3*x^3'], dict(x=x, y=y), sigma=0.01*y)
    ok2 = c['winner'] == 'y = a*x^b'
    return dict(PASS=ok1 and ok2, kepler_k=r['params']['k'], kepler_err=abs(r['params']['k'] - k), compare_winner=c['winner'], why=c['why'])

if __name__ == '__main__':
    print(selftest())
