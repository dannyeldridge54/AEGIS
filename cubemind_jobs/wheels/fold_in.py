"""C434 FOLD-IN (PREREG_C434_FOLDIN): fold unknown physics into every node.
Part 1 margin laws: each failing light's signed margin over real vacua + a grid, fitted by polynomials of degree 0-3 in z = (dln g_s, dln W0), BIC choice, Fisher errors.
Part 2 quadratization: every cubic law rewritten exactly as a quadratic form in lifted variables (z1, z2, z1^2, z1 z2, z2^2).
Part 3 theory fold-in: 'lhs = rhs' with unknown symbols as fitted coefficients; must beat the generic cubic by BIC (-2) before it may go to sieve.intake.
Labels: candidates/specs only, never derived."""
import os, sys, json, math, re, time, itertools, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CAND = 'quiver_onehost'
G0, W00 = 0.10649071257958648, 3.789469254408236
LEAD = dict(W0=W00, g_s=G0, W0_from='flux')
DEG_TERMS = {0: 1, 1: 3, 2: 6, 3: 10}

# ---------------- polynomial machinery (2 variables)
def monomials(deg):
    return [(i, j) for d in range(deg + 1) for i in range(d, -1, -1) for j in [d - i]]

def design(Z, deg):
    Z = np.atleast_2d(Z); return np.column_stack([Z[:, 0]**i*Z[:, 1]**j for i, j in monomials(deg)])

def polyfit(Z, y, deg):
    X = design(Z, deg); n, k = X.shape
    c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c; rss = float(r @ r)
    s2 = rss/(n - k) if n > k else float('nan')
    try: cov = s2*np.linalg.inv(X.T @ X)
    except np.linalg.LinAlgError: cov = np.full((k, k), np.nan)
    bic = n*math.log(max(rss/n, 1e-300)) + k*math.log(n)
    return dict(deg=deg, coef=c.tolist(), err=np.sqrt(np.abs(np.diag(cov))).tolist(), rss=rss, bic=bic, k=k, n=n)

def best_law(Z, y):
    fits = [polyfit(Z, y, d) for d in (0, 1, 2, 3) if len(y) > DEG_TERMS[d] + 1]
    b = min(fits, key=lambda f: f['bic']); return b, fits

def quadratize(coef3):
    """cubic in (z1, z2) -> exact quadratic form in u = (z1, z2, w1=z1^2, w2=z1 z2, w3=z2^2): returns (c0, linear[5], Q[5x5] symmetric) with y = c0 + l.u + u.Q.u"""
    M = dict(zip(monomials(3), coef3)); l = np.zeros(5); Q = np.zeros((5, 5))
    def addQ(a, b, v): Q[a, b] += v/2; Q[b, a] += v/2
    c0 = M.get((0, 0), 0.0); l[0] = M.get((1, 0), 0.0); l[1] = M.get((0, 1), 0.0)
    l[2] = M.get((2, 0), 0.0); l[3] = M.get((1, 1), 0.0); l[4] = M.get((0, 2), 0.0)        # quadratic monomials are linear in the lifted w's
    addQ(0, 2, M.get((3, 0), 0.0)); addQ(0, 3, M.get((2, 1), 0.0)); addQ(1, 3, M.get((1, 2), 0.0)); addQ(1, 4, M.get((0, 3), 0.0))   # cubic = z * w
    return c0, l, Q

def lift(Z):
    Z = np.atleast_2d(Z); z1, z2 = Z[:, 0], Z[:, 1]; return np.column_stack([z1, z2, z1*z1, z1*z2, z2*z2])

def eval_quadratized(c0, l, Q, Z):
    U = lift(Z); return c0 + U @ l + np.einsum('ni,ij,nj->n', U, Q, U)

# ---------------- points (exact board via the sieve core)
def points():
    cv = json.load(open(os.path.join(HERE, 'cloud_runs/C429/CURVE.json')))['values']['curve']
    P = [dict(g_s=v['g_s'], W0=v['W0'], src='vacuum') for v in cv]
    for g in np.exp(np.linspace(math.log(0.095), math.log(0.125), 7)):
        for w in np.exp(np.linspace(math.log(2.0), math.log(8.0), 7)): P.append(dict(g_s=float(g), W0=float(w), src='grid'))
    return P

def _num(v):
    try: f = float(v); return f if math.isfinite(f) else None
    except Exception: return None

def collect(P, core=None, prog=None):
    from sieve import core as CO
    C = core or CO.Core(); rows = []
    for n, p in enumerate(P):
        r = C.evaluate(CAND, state=dict(W0=p['W0'], g_s=p['g_s'], W0_from='flux'))
        mg = {}
        for k, x in r['residuals'].items():
            if x.get('kind') == 'pull' and x.get('pull') is not None: mg[k] = ('pull', float(x['pull']))
            elif x.get('kind') in ('bound', 'condition') and x.get('margin') is not None: mg[k] = (x['kind'], float(x['margin']))
            else: mg[k] = (x.get('kind'), None)
        ns = {k: f for k, v in list(r['values'].items()) + list(r['dials'].items()) if (f := _num(v)) is not None}
        ns.update(g_s=p['g_s'], W0=p['W0'])
        rows.append(dict(p, lights=r['scored'], margins=mg, ns=ns))
        if prog: prog(n + 1, len(P))
    return rows, C

# ---------------- part 1 + 2
def laws(rows, lead):
    Z = np.array([[math.log(r['g_s']/G0), math.log(r['W0']/W00)] for r in rows]); out = {}
    fail = sorted(k for k, v in lead['scored'].items() if v in ('OUT', 'EDGE'))
    for k in fail:
        kinds = {r['margins'].get(k, (None, None))[0] for r in rows}; ys = [r['margins'].get(k, (None, None))[1] for r in rows]
        if any(y is None for y in ys) or not (kinds <= {'bound', 'pull', 'condition'}):
            out[k] = dict(cls='RIGID-D', kind=sorted(str(x) for x in kinds)); continue
        y = np.array(ys); b, fits = best_law(Z, y); kind = kinds.pop() if len(kinds) == 1 else 'mixed'
        if float(np.std(y)) < 1e-9*max(1.0, abs(float(np.mean(y)))):   # D3: exact constant - the node is blind to the centre
            out[k] = dict(cls='CONST', kind=kind, deg=0, coef=[float(np.mean(y))], err=[0.0], rss=0.0, bic={}, lead_margin=float(y[0]), spread=float(np.std(y)),
                          mean=float(np.mean(y)), predicts_IN_on=int((abs(y[0]) <= 2) if kind == 'pull' else (y[0] <= 0))*len(y), n=len(y), IN_points=[]); continue
        pred = design(Z, b['deg']) @ np.array(b['coef'])
        inside = (np.abs(pred) <= 2) if kind == 'pull' else (pred <= 0)
        rec = dict(cls='OFFSET' if b['deg'] == 0 else 'LAW', kind=kind, deg=b['deg'], coef=b['coef'], err=b['err'], rss=b['rss'],
                   bic={f['deg']: round(f['bic'], 2) for f in fits}, lead_margin=float(y[0]) if len(y) else None,
                   spread=float(np.std(y)), mean=float(np.mean(y)), predicts_IN_on=int(inside.sum()), n=len(y),
                   IN_points=[dict(g_s=rows[i]['g_s'], W0=rows[i]['W0'], src=rows[i]['src']) for i in np.where(inside)[0][:5]])
        c3 = polyfit(Z, y, 3)
        c0, l, Q = quadratize(c3['coef']); rec['quadratized'] = dict(c0=c0, linear=l.tolist(), Q=Q.tolist(),
            max_dev=float(np.max(np.abs(eval_quadratized(c0, l, Q, Z) - design(Z, 3) @ np.array(c3['coef'])))))
        if rec['cls'] == 'LAW':   # D3: zero crossing along g_s at the lead's W0
            M = dict(zip(monomials(b['deg']), b['coef'])); pc = [M.get((i, 0), 0.0) for i in range(b['deg'] + 1)]
            tgt = [2.0, -2.0] if kind == 'pull' else [0.0]; roots = []
            for t in tgt:
                q = list(pc); q[0] -= t; rr = np.roots(q[::-1]) if any(abs(x) > 1e-14 for x in q[1:]) else []
                roots += [float(r.real) for r in rr if abs(r.imag) < 1e-9]
            lo, hi = float(Z[:, 0].min()), float(Z[:, 0].max())
            if roots:
                z = min(roots, key=abs); rec['zero_crossing'] = dict(z1=z, g_s=G0*math.exp(z), extrapolated=not (lo <= z <= hi), sampled=[G0*math.exp(lo), G0*math.exp(hi)])
            else: rec['zero_crossing'] = None
        out[k] = rec
    return out

# ---------------- part 3 theory fold-in
def parse_theory(text):
    import sympy as sp
    lhs, rhs = [s.strip() for s in text.split('=', 1)]
    names = set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', rhs)) - {'exp', 'log', 'sqrt', 'pi', 'E', 'sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh', 'zeta', 'gamma'}
    expr = sp.sympify(rhs, locals={n: sp.Symbol(n) for n in names}); return lhs, expr

def fold_theory(text, rows):
    import sympy as sp
    from scipy.optimize import least_squares
    lhs, expr = parse_theory(text); ns0 = rows[0]['ns']
    if lhs not in ns0: return dict(theory=text, error=f'lhs {lhs!r} is not a board quantity')
    syms = sorted(str(s) for s in expr.free_symbols); known = [s for s in syms if s in ns0]; unknown = [s for s in syms if s not in ns0]
    f = sp.lambdify([sp.Symbol(s) for s in known + unknown], expr, 'numpy')
    Y = np.array([r['ns'][lhs] for r in rows], float); Kn = np.array([[r['ns'][s] for s in known] for r in rows], float)
    logsp = bool(np.all(Y > 0))
    def model(c): return np.array([f(*(list(Kn[i]) + list(c))) for i in range(len(rows))], dtype=complex).real
    def res(c):
        m = model(c)
        if logsp: return np.log(np.abs(m) + 1e-300) - np.log(Y) + np.where(m > 0, 0.0, 50.0)
        return (m - Y)/np.std(Y)
    best = None
    for x0 in ([1.0]*len(unknown), [0.1]*len(unknown), [10.0]*len(unknown), [-1.0]*len(unknown)):
        try: r = least_squares(res, np.array(x0, float), max_nfev=4000)
        except Exception: continue
        if best is None or r.cost < best.cost: best = r
    n = len(rows); k = len(unknown)
    if best is None: return dict(theory=text, error='fit failed')
    rr = best.fun; rss = float(rr @ rr); s2 = rss/max(n - k, 1)
    try: err = np.sqrt(np.abs(np.diag(s2*np.linalg.inv(best.jac.T @ best.jac)))).tolist()
    except Exception: err = [float('nan')]*k
    bic_t = n*math.log(max(rss/n, 1e-300)) + k*math.log(n)
    Z = np.array([[math.log(r['g_s']/G0), math.log(r['W0']/W00)] for r in rows]); yb = np.log(Y) if logsp else (Y - Y.mean())/np.std(Y)
    cub = polyfit(Z, yb, 3)
    rel = float(np.sqrt(rss/n)) if logsp else float('nan')
    out = dict(theory=text, lhs=lhs, known=known, unknown=dict(zip(unknown, best.x.tolist())), err=dict(zip(unknown, err)),
               space='log' if logsp else 'standardised', rms=float(np.sqrt(rss/n)), rel_rms=rel, bic_theory=bic_t, bic_cubic=cub['bic'],
               credible=bool(bic_t < cub['bic'] - 2), note='credible = beats the generic cubic in (g_s, W0) by BIC; then sieve.intake (own lock) scores it on the board')
    return out

# ---------------- teeth
def teeth(rows=None):
    rng = np.random.default_rng(4340); Z = rng.uniform(-1.0, 1.0, (100, 2))   # D1: [-0.2, 0.2] could not show a 0.02 curvature over 0.01 noise
    y = 1 + 2*Z[:, 0] - 0.5*Z[:, 0]**2 + rng.normal(0, 0.01, 100); b, _ = best_law(Z, y)
    tr = dict(zip(monomials(b['deg']), zip(b['coef'], b['err'])))
    want = {(0, 0): 1.0, (1, 0): 2.0, (2, 0): -0.5}
    T1 = b['deg'] == 2 and all(abs(tr.get(m, (0, 1))[0] - want.get(m, 0.0)) <= 3*tr.get(m, (0, 1))[1] + 1e-12 for m in monomials(2))
    b2, _ = best_law(Z, 0.7 + rng.normal(0, 0.01, 100)); T2 = b2['deg'] == 0
    c = rng.normal(size=10); c0, l, Q = quadratize(c); T3 = float(np.max(np.abs(eval_quadratized(c0, l, Q, Z) - design(Z, 3) @ c))) < 1e-10
    res = dict(T1=T1, T2=T2, T3=T3)
    if rows is not None:
        pos = fold_theory('Vol = c*W0*g_s**(-1/2)*exp(a/g_s)', rows); neg = fold_theory('Vol = c*W0**k', rows)   # D2: leading-order LVS (sqrt tau_s, tau_s ~ 1/g_s)
        res['T4'] = bool(pos.get('credible') and pos.get('rel_rms', 1) < 0.05); res['T5'] = not neg.get('credible', True)
        res['T4_detail'] = {k: pos.get(k) for k in ('unknown', 'err', 'rel_rms', 'bic_theory', 'bic_cubic')}
        res['T5_detail'] = {k: neg.get(k) for k in ('unknown', 'rms', 'bic_theory', 'bic_cubic')}
    return all(v for k, v in res.items() if not k.endswith('detail')), res

# ---------------- driver + report
def run(out='cloud_runs/C434_foldin.json', theories=()):
    t0 = time.time(); R = {}; fn = os.path.join(HERE, out)
    save = lambda: json.dump(R, open(fn, 'w'), indent=1, default=str)
    ok, tt = teeth(); R['teeth_synthetic'] = tt
    if not ok: R['stopped'] = 'synthetic teeth failed'; save(); return R
    P = points(); rows, C = collect(P, prog=lambda n, m: (R.__setitem__('progress', dict(done=n, of=m, t=round(time.time() - t0))), save() if n % 10 == 0 else None))
    lead = C.evaluate(CAND, state=LEAD); nOUT = sum(v == 'OUT' for v in lead['scored'].values())
    R['lead_score'] = {s: sum(v == s for v in lead['scored'].values()) for s in ('IN', 'EDGE', 'OUT')}
    import field as FD, ufe_engine as UE   # D2: T6 = light-by-light parity with the field spin
    Lf = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(LEAD))['L']; common = set(Lf) & set(lead['lights'])
    mism = sorted(k for k in common if Lf[k] != lead['lights'][k]); R['T6_parity'] = dict(common=len(common), mismatch=mism[:20])
    ok2, tt2 = teeth(rows); R['teeth_real'] = tt2
    if not (ok2 and not mism): R['stopped'] = 'real teeth failed'; save(); return R
    rows_lead_first = [dict(g_s=G0, W0=W00, src='lead', margins={k: (x.get('kind'), (x.get('pull') if x.get('kind') == 'pull' else x.get('margin'))) for k, x in lead['residuals'].items()},
                            ns={}, lights=lead['scored'])] + rows
    R['laws'] = laws(rows_lead_first, lead); R['n_points'] = len(rows) + 1
    R['theories'] = [fold_theory(t, rows) for t in theories]
    R['seconds'] = round(time.time() - t0); save(); return R

def report(fn='cloud_runs/C434_foldin.json', md='FOLD_IN.md'):
    R = json.load(open(os.path.join(HERE, fn))); L = ['# Fold-in (C434): unknown physics folded into every failing node\n']
    L.append(f"Teeth synthetic {R.get('teeth_synthetic')}; real {({k: v for k, v in R.get('teeth_real', {}).items() if not k.endswith('detail')})}; lead {R.get('lead_score')}; points {R.get('n_points')}; {R.get('seconds')} s.\n")
    t4 = R.get('teeth_real', {}).get('T4_detail'); t5 = R.get('teeth_real', {}).get('T5_detail')
    if t4: L.append(f"Positive control 'Vol = c W0 exp(a/g_s)': {t4}\n\nNegative control 'Vol = c W0^k': {t5}\n")
    LW = R.get('laws', {}); cls = {}
    for k, v in LW.items(): cls.setdefault(v['cls'], []).append(k)
    L.append('## Classes\n' + '\n'.join(f'- {c}: {len(v)}' for c, v in sorted(cls.items())) + '\n')
    L.append('| light | class | kind | degree | margin at lead | mean | spread | predicts IN on (of n) | turns IN at |\n|---|---|---|---|---|---|---|---|---|')
    for k, v in sorted(LW.items(), key=lambda kv: (kv[1]['cls'], kv[0])):
        if v['cls'] == 'RIGID-D': L.append(f"| {k} | RIGID-D | {','.join(v['kind'])} | | | | | | |"); continue
        zc = v.get('zero_crossing'); zs = (f"g_s* {zc['g_s']:.3g}" + (' (extrap.)' if zc['extrapolated'] else '')) if zc else ''
        L.append(f"| {k} | {v['cls']} | {v['kind']} | {v['deg']} | {v['lead_margin']:.3g} | {v['mean']:.3g} | {v['spread']:.3g} | {v['predicts_IN_on']} of {v['n']} | {zs} |")
    L.append('\n## Laws in full (coefficients +- Fisher errors; monomials z1^i z2^j, z1 = dln g_s, z2 = dln W0) and their quadratized form')
    for k, v in sorted(LW.items()):
        if v['cls'] != 'LAW': continue
        terms = ', '.join(f'z1^{i}z2^{j}: {c:+.3g}+-{e:.2g}' for (i, j), c, e in zip(monomials(v['deg']), v['coef'], v['err']))
        L.append(f"- **{k}** (deg {v['deg']}): {terms}; quadratized max deviation {v['quadratized']['max_dev']:.1e}; IN points: {v['IN_points'][:2]}")
    for t in R.get('theories', []): L.append(f"\n## Theory: {t.get('theory')}\n{json.dumps({k: t.get(k) for k in ('unknown', 'err', 'rel_rms', 'bic_theory', 'bic_cubic', 'credible', 'error')}, default=str)}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'teeth': print(teeth())
    elif a and a[0] == 'report': print(report())
    elif a and a[0] == 'theory':
        rows, _ = collect(points()); print(json.dumps(fold_theory(a[1], rows), indent=1, default=str))
    else: run(theories=a); print(report())
