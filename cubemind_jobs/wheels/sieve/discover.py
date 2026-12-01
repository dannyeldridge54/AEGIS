"""THE SIEVE - law discovery from data (plan 16.2 M6). Symbolic regression (gplearn genetic programming) with a parsimony pressure,
then sympy simplification and constant snapping, then sieve.datafit's simplest-wins check. Benchmark: the AI Feynman equations (PMLB metadata).
  python -m sieve.discover --bench [N]  -> cloud_runs/DISCOVER_FEYNMAN.json"""
import os, sys, re, json, time, math, glob
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
PMLB = '/home/claude/ext/pmlb/datasets'

def monomial(X, y, names):
    """cheapest solver first: y = c * prod x_i^a_i (log-linear least squares), exponents snapped to halves/thirds, constant snapped to simple pi/2 forms"""
    import sympy as sp
    if np.any(X <= 0) or np.any(y == 0): return None
    sgn = np.sign(y[0])
    if np.any(np.sign(y) != sgn): return None
    A = np.column_stack([np.log(X), np.ones(len(y))]); coef, *_ = np.linalg.lstsq(A, np.log(np.abs(y)), rcond=None)
    if np.max(np.abs(A @ coef - np.log(np.abs(y)))) > 1e-6: return None
    ex = [sp.nsimplify(round(a*6)/6) for a in coef[:-1]]
    c = sgn*math.exp(coef[-1]); cs = sp.nsimplify(c, [sp.pi], tolerance=1e-6*abs(c))
    e = cs*sp.Mul(*[sp.Symbol(n)**a for n, a in zip(names, ex)])
    f = sp.lambdify([sp.Symbol(n) for n in names], e, 'numpy'); pred = f(*X.T)
    r2 = 1 - np.mean((pred - y)**2)/max(np.var(y), 1e-300)
    return dict(expr=str(e), r2=float(r2), size=len(names) + 1, log_mode='monomial')


def _two_mon(X, y, names):
    import sympy as sp, itertools
    if len(names) > 3 or not np.all(X > 0): return None
    ex = [-2, -1, 0, 1, 2]; mons = [p for p in itertools.product(ex, repeat=len(names)) if any(p)]
    L = np.log(X); B = {p: np.exp(L @ np.array(p, float)) for p in mons}; best = None
    for a, b in itertools.combinations(mons, 2):
        A = np.column_stack([B[a], B[b]]); c, *_ = np.linalg.lstsq(A, y, rcond=None); res = np.max(np.abs(A @ c - y))/max(np.max(np.abs(y)), 1e-300)
        if res < 1e-9 and (best is None or res < best[0]): best = (res, a, b, c)
    if not best: return None
    _, a, b, c = best; S = [sp.Symbol(n) for n in names]; mk = lambda p: sp.Mul(*[s_**k for s_, k in zip(S, p)])
    return sp.nsimplify(c[0], [sp.pi], tolerance=1e-6*abs(c[0]))*mk(a) + sp.nsimplify(c[1], [sp.pi], tolerance=1e-6*abs(c[1]))*mk(b)

def transformed(X, y, names):
    """AI-Feynman-style cheap tricks before GP: a transform of y (none, y^2, sqrt y, 1/y, log y) that is a monomial or a sum of two monomials
    (exponents in {-2..2}, up to 3 variables); exact least squares, then inverted and checked on the original y"""
    import sympy as sp
    T = [('y', lambda v: v, lambda e: e), ('y**2', lambda v: v**2, lambda e: sp.sqrt(e)), ('sqrt(y)', lambda v: np.sqrt(v) if np.all(v > 0) else None, lambda e: e**2),
         ('1/y', lambda v: 1/v, lambda e: 1/e), ('log(y)', lambda v: np.log(v) if np.all(v > 0) else None, lambda e: sp.exp(e))]
    for nm, f, inv in T:
        z = f(y)
        if z is None or not np.all(np.isfinite(z)): continue
        m = monomial(X, z, names) if nm != 'y' else None
        cand = [sp.sympify(m['expr'])] if m and m['r2'] > 1 - 1e-9 else []
        if not cand:
            t2 = _two_mon(X, z, names)
            if t2 is not None: cand = [t2]
        for e0 in cand:
            e = inv(e0); g = sp.lambdify([sp.Symbol(n) for n in names], e, 'numpy'); pr = np.asarray(g(*X.T), float)*np.ones(len(y))
            r2 = 1 - np.mean((pr - y)**2)/max(np.var(y), 1e-300)
            if r2 > 1 - 1e-9: return dict(expr=str(e), r2=float(r2), size=len(names) + 2, log_mode='transform ' + nm)
    return None

def discover(X, y, names, generations=12, population=600, seed=0, time_limit=30):
    """returns the best expression (sympy text), R^2 on held-out data, and its size"""
    from gplearn.genetic import SymbolicRegressor
    from gplearn.functions import make_function
    pexp = make_function(function=lambda a: np.exp(np.clip(a, -50, 50)), name='exp', arity=1)
    import sympy as sp
    n = len(y); idx = np.random.default_rng(seed).permutation(n); tr, te = idx[:int(.75*n)], idx[int(.75*n):]
    m0 = monomial(X, y, names)
    if m0 and m0['r2'] > 1 - 1e-9: return m0
    m1 = transformed(X, y, names)
    if m1: return m1
    best = None; t0 = time.time()
    for ylog in (False, True):   # many physics laws are products of powers: also try log(y) on log-features when all are positive
        if ylog and (np.any(y <= 0) or np.any(X <= 0)): continue
        Xu, yu = (np.log(X), np.log(y)) if ylog else (X, y)
        fs = ('add', 'sub', 'mul', 'div') if ylog else ('add', 'sub', 'mul', 'div', 'sqrt', 'sin', 'cos', pexp, 'log', 'neg', 'inv')
        m = SymbolicRegressor(population_size=population, generations=generations, function_set=fs, parsimony_coefficient=1e-3, random_state=seed,
                              const_range=(-3, 3), p_crossover=0.7, p_subtree_mutation=0.1, p_hoist_mutation=0.05, p_point_mutation=0.1, max_samples=0.9, n_jobs=1, verbose=0)
        m.fit(Xu[tr], yu[tr]); pred = m.predict(Xu[te]); pred = np.exp(pred) if ylog else pred
        r2 = 1 - np.mean((pred - y[te])**2)/max(np.var(y[te]), 1e-300)
        expr = _to_sympy(str(m._program), names, ylog)
        if best is None or r2 > best['r2'] + 1e-9: best = dict(expr=expr, r2=float(r2), size=int(m._program.length_), log_mode=ylog)
        if best['r2'] > 0.9999 or time.time() - t0 > time_limit: break
    return best

def _to_sympy(prog, names, ylog):
    import sympy as sp
    S = {f'X{i}': sp.Symbol(n) for i, n in enumerate(names)}
    L = dict(add=lambda a, b: a + b, sub=lambda a, b: a - b, mul=lambda a, b: a*b, div=lambda a, b: a/b, sqrt=lambda a: sp.sqrt(sp.Abs(a)), sin=sp.sin, cos=sp.cos,
             exp=sp.exp, log=lambda a: sp.log(sp.Abs(a)), neg=lambda a: -a, inv=lambda a: 1/a, **S)
    try:
        e = eval(prog, {'__builtins__': {}}, L)
        if ylog: e = sp.exp(e.subs({s: sp.log(s) for s in S.values()}))
        e = sp.nsimplify(sp.simplify(e), tolerance=1e-3, rational=False) if sp.count_ops(e) < 40 else e
        return str(e)
    except Exception as ex: return f'(unparsed {type(ex).__name__}) {prog}'

def _meta(path):
    t = open(path).read(); m = re.search(r'Formula and simulated variable ranges given below\.\s*\n\s*\n\s*(.+?)\n\s*\n(.*?)\n\s*\n', t, re.S)
    if not m: return None
    lhs, rhs = m.group(1).split('=', 1); rng = dict((a.strip(), (float(b), float(c))) for a, b, c in re.findall(r'(\w+) in \[([-\d.e]+),\s*([-\d.e]+)\]', m.group(2)))
    return dict(name=os.path.basename(os.path.dirname(path)), target=lhs.strip(), formula=rhs.strip(), ranges=rng)

def bench(limit=None, n=600, seed=1):
    import sympy as sp
    rows = []; files = sorted(glob.glob(os.path.join(PMLB, 'feynman_*', 'metadata.yaml')))[:limit]
    for f in files:
        M = _meta(f)
        if not M or not M['ranges']: continue
        names = list(M['ranges']); rng = np.random.default_rng(seed); X = np.column_stack([rng.uniform(*M['ranges'][v], n) for v in names])
        syms = {v: sp.Symbol(v) for v in names}
        try:
            truth = sp.sympify(M['formula'].replace('^', '**'), locals=dict(syms, pi=sp.pi, E=sp.E)); fn = sp.lambdify([syms[v] for v in names], truth, 'numpy')
            y = np.asarray(fn(*X.T), float) * np.ones(n)
        except Exception as e: rows.append(dict(name=M['name'], error=f'truth {type(e).__name__}')); continue
        if not np.all(np.isfinite(y)): rows.append(dict(name=M['name'], error='non-finite truth')); continue
        t = time.time(); b = discover(X, y, names, seed=seed)
        exact = False
        try: exact = sp.simplify(sp.sympify(b['expr'], locals=syms) - truth) == 0
        except Exception: pass
        rows.append(dict(name=M['name'], truth=M['formula'], found=b['expr'], r2=b['r2'], exact=bool(exact), seconds=round(time.time() - t, 1), nvars=len(names)))
        print(rows[-1]['name'], round(b['r2'], 6), 'EXACT' if exact else '', b['expr'][:80], flush=True)
    ok = [r for r in rows if 'r2' in r]
    out = dict(n=len(rows), solved_exact=sum(r['exact'] for r in ok), r2_gt_0_9999=sum(r['r2'] > 0.9999 for r in ok), r2_gt_0_99=sum(r['r2'] > 0.99 for r in ok),
               rows=rows, method='cheapest first: monomial log-linear fit with snapped exponents/constants; then transforms of y (y^2, sqrt, 1/y, log) and sums of two monomials; else gplearn GP (pop 600, 12 gens, parsimony 1e-3, plain and log modes, 30 s cap); 600 points, 75/25 split; exact = sympy-equivalent to the truth',
               note='SRBench reports AI Feynman-dataset exact-solution rates of roughly 20-70 % across modern SR methods; plain GP is near the low end')
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'DISCOVER_FEYNMAN.json'), 'w'), indent=1, default=str); return out

if __name__ == '__main__':
    if '--bench' in sys.argv:
        i = sys.argv.index('--bench'); lim = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else None
        o = bench(lim); print({k: v for k, v in o.items() if k != 'rows'})
