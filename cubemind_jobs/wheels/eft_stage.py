"""C436 EFT stage (PREREG_C436_EFT): the last stage of every node - quantify what is still unsolved the standard way.
A (UFE): failing light -> fractional mismatch delta at the node's epoch scale E -> EFT power counting delta = c (E/Lambda)^(d-4) -> Lambda; classes
   NOT-EFT / EFT-WINDOW / SUB-STRING; pulls as sigma tensions.
B (prize residuals): the best law's residual expanded in the problem's standard small parameter (finite-size 1/L^2, 1/ln X, n^k prefactor, Selberg variance).
Lambda values are the standard size estimate of missing physics, never derived physics."""
import os, sys, json, math, time, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CS = {'loop': 1/(16*math.pi**2), 'tree': 1.0, 'strong': (4*math.pi)**2}
DS = (5, 6, 8)

def lam(delta, E, d=6, c=1.0):
    return E*(c/delta)**(1.0/(d - 4))

def seesaw_lambda(m_nu_eV, v=246.0, c=1.0):
    """Weinberg operator (d = 5): m_nu = c v^2 / Lambda"""
    return c*v*v/(m_nu_eV*1e-9)

def bic(rss, n, k): return n*math.log(max(rss/n, 1e-300)) + k*math.log(n)

def series_fit(x, y, basis, kmax=4):
    """y ~ sum_{k<len} a_k basis_k(x); order chosen by BIC among 1..kmax terms (plus the constant column if basis[0] is const)"""
    best = None; out = []
    for k in range(1, kmax + 1):
        X = np.column_stack([b(x) for b in basis[:k]]); n = len(y)
        if n <= k + 1: break
        c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c; rss = float(r @ r); s2 = rss/(n - k)
        try: err = np.sqrt(np.abs(np.diag(s2*np.linalg.inv(X.T @ X)))).tolist()
        except Exception: err = [float('nan')]*k
        f = dict(order=k, coef=c.tolist(), err=err, rss=rss, bic=bic(rss, n, k)); out.append(f)
        if best is None or f['bic'] < best['bic']: best = f
    return best, out

# ---------------- A: UFE lights
def ufe(foldin='cloud_runs/C434_foldin.json'):
    from sieve import core as CO
    cfg = json.load(open(os.path.join(HERE, 'wheel_config.json'))); ET = cfg.get('epoch_T_GeV', {})
    FI = json.load(open(os.path.join(HERE, foldin))); laws = FI['laws']
    C = CO.Core(); lead = C.evaluate('quiver_onehost', state=dict(W0=3.789469254408236, g_s=0.10649071257958648, W0_from='flux'))
    Ms = float(lead['values'].get('M_s_in') or lead['dials'].get('M_s_in') or 1.5e15)
    rows = {}
    for k, v in laws.items():
        u = k.split(':')[0]; E = ET.get(u); kind = v.get('kind')
        if v['cls'] == 'RIGID-D': rows[k] = dict(cls='STRUCTURE', why='discrete light: no margin; recast as a continuous quantity first'); continue
        m = v.get('lead_margin')
        if kind == 'pull':
            rows[k] = dict(cls='TENSION', sigma=abs(m), E_GeV=E, why='pull: standard tension in sigma (relative error of the datum not carried)'); continue
        if m is None or E is None: rows[k] = dict(cls='NO-SCALE', why='no epoch scale or margin'); continue
        delta = math.exp(abs(m)) - 1
        grid = {f'd{d}_{cn}': lam(delta, E, d, c) for d in DS for cn, c in CS.items()}
        L6 = grid['d6_tree']; cls = 'NOT-EFT' if L6 <= E else ('EFT-WINDOW' if L6 < Ms else 'SUB-STRING')
        rows[k] = dict(cls=cls, delta=delta, E_GeV=E, Lambda_d6_tree=L6, Lambda_grid=grid, law=v['cls'], assumption='margin read as a log ratio')
    return dict(M_s=Ms, lights=rows)

# ---------------- B: prize residuals
def _zeros(n=2000, fn='cloud_runs/C436_zeros.json'):
    p = os.path.join(HERE, fn)
    if os.path.exists(p): return np.array(json.load(open(p)))
    import prize_fold as PF
    from multiprocessing import Pool
    with Pool(os.cpu_count()) as P: g = P.map(PF._zz, range(1, n + 1))
    json.dump(g, open(p, 'w')); return np.array(g)

def prize(pf='cloud_runs/C435_prizefold.json'):
    D = json.load(open(os.path.join(HERE, pf))); R = {}
    # YM toy: finite-size scaling in 1/L^2 at h = 0.5 (exact infinite gap 1.0)
    for h, exact in (('h=0.5', 1.0),):
        g = D['YM'][h]['gaps']; L = np.array(sorted(int(k) for k in g), float); y = np.array([g[str(int(l))] for l in L])
        basis = [lambda x: np.ones_like(x)] + [(lambda k: (lambda x: x**(-2*k)))(k) for k in range(1, 4)]
        b, all_ = series_fit(L, y, basis, kmax=4)
        R['YM_' + h] = dict(best=b, all=all_, g_inf=b['coef'][0], g_err=b['err'][0], exact=exact, pass_evidence=abs(b['coef'][0] - exact) <= 2*b['err'][0],
                            label='toy finite-size scaling (not 4D Yang-Mills)')
    # BSD: ln P = ln C + r ln ln X + sum b_k/(ln X)^k
    import prize_fold as PF
    from sieve import lenses as LZ
    bsd = {}
    for name, (ai, rank) in LZ.CURVES.items():
        ps = LZ._primes(100000); ps = ps[ps > 3]
        a1, a2, a3, a4, a6 = ai
        b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3*a3 + 4*a6; b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
        disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6; s = 0.0; xs, ys = [], []
        for p in ps:
            if disc % p == 0: continue
            s += math.log((p + 1 - LZ._ap(ai, int(p)))/p)
            if p > 200 and (not xs or math.log(p) - xs[-1] > 0.01): xs.append(math.log(p)); ys.append(s)
        lx = np.array(xs); y = np.array(ys)
        basis = [lambda x: np.ones_like(x), lambda x: np.log(x)] + [(lambda k: (lambda x: x**(-k)))(k) for k in range(1, 3)]
        b, all_ = series_fit(lx, y, basis, kmax=4)
        bsd[name] = dict(known_rank=rank, r=b['coef'][1] if b['order'] >= 2 else None, r_err=b['err'][1] if b['order'] >= 2 else None, order=b['order'], all=[dict(order=a['order'], bic=round(a['bic'], 2), r=a['coef'][1] if a['order'] >= 2 else None) for a in all_])
    R['BSD'] = dict(curves=bsd, label='evidence for these curves (not a proof of BSD)')
    # PNP: ln W = lc + b n + k ln n
    W = D['PNP']['median_work']; n = np.array(sorted(int(k) for k in W), float); y = np.log(np.array([W[str(int(k))] for k in n]))
    basis = [lambda x: np.ones_like(x), lambda x: x, lambda x: np.log(x)]
    b, all_ = series_fit(n, y, basis, kmax=3)
    R['PNP'] = dict(best=b, all=all_, label='empirical: one algorithm on random instances')
    # RH: S(T) = N(T) - smooth; mean and Selberg variance in 4 windows
    g = _zeros(); Ts = np.linspace(g[0] + 1, g[-1] - 1, 20000); N = np.searchsorted(g, Ts)
    S = N - (Ts/(2*np.pi)*np.log(Ts/(2*np.pi*np.e)) + 7/8)
    win = np.array_split(np.arange(len(Ts)), 4); sel = []
    for w in win:
        T0 = float(np.mean(Ts[w])); sel.append(dict(T=T0, mean=float(np.mean(S[w])), var=float(np.var(S[w])), selberg=float(np.log(np.log(T0))/(2*np.pi**2))))
    R['RH_S'] = dict(windows=sel, label='evidence of statistics (Selberg: S(T) has mean ~0 and variance ~ ln ln T/(2 pi^2) + O(1)); not a proof of RH')
    return R


# ---------------- C440: Beal and Collatz fold-back
def beal_foldback(As=(25, 50, 100, 150, 200)):
    import prize_fold as PF
    rows = [(A, PF.beal(Amax=A)) for A in As]; x = np.array([a for a, _ in rows], float); y = np.array([r['common_factor_solutions'] for _, r in rows], float)
    F = PF.fold(x, np.log(y), {'c_A_pow_k': (lambda A, lc, k: lc + k*np.log(A), [0.0, 1.0])}, var=np.log, deg=2 if len(x) < 6 else 3)
    return dict(counts=dict(zip(map(int, x), map(int, y))), coprime=[len(r['coprime_counterexamples']) for _, r in rows], fold=F, k=F['c_A_pow_k']['p'][1], k_err=F['c_A_pow_k']['err'][1],
                label='solution density (common-factor solutions only; 0 counterexamples) - evidence, not a proof')

def collatz_foldback(N=10_000_000, T=None):
    import prize_fold as PF
    T = PF.collatz_T(N) if T is None else T; edges = np.unique(np.geomspace(10, N, 41).astype(int)); x, m, v = [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        seg = T[a:b].astype(float); x.append(math.sqrt(a*b)); m.append(seg.mean()); v.append(seg.var())
    x = np.array(x); v = np.array(v); m = np.array(m)
    Fv = PF.fold(x, v, {'c_ln_n_plus_d': (lambda n, c, d: c*np.log(n) + d, [5.0, 0.0])}, var=np.log)
    Fm = PF.fold(x, m, {'a_ln_n_plus_b': (lambda n, a, b: a*np.log(n) + b, [10.0, 0.0])}, var=np.log)
    a = Fm['a_ln_n_plus_b']['p'][0]
    return dict(var_fold=Fv, var_c=Fv['c_ln_n_plus_d']['p'][0], var_c_err=Fv['c_ln_n_plus_d']['err'][0], mean_a=a, mean_a_err=Fm['a_ln_n_plus_b']['err'][0],
                mean_a_vs_10428=a/10.428 - 1, label='stopping-time statistics up to N - evidence, not a proof')

def teeth_c440():
    import prize_fold as PF
    direct = 0; Tb = PF._beal_table(2*25**7)
    for A in range(1, 26):
        for B in range(A, 26):
            for x in range(3, 8):
                for y in range(3, 8): direct += sum(1 for c in PF.beal_check(A, x, B, y, Tb) if not c[2])
    t1 = PF.beal(Amax=25)['common_factor_solutions'] == direct
    rng = np.random.default_rng(440); N = 10_000_000; n = np.arange(N + 1, dtype=float); n[0] = 1   # D1: every integer, as in the real fold-back
    Tp = 10.4*np.log(n) + rng.standard_normal(N + 1)*np.sqrt(3*np.log(n))
    edges = np.unique(np.geomspace(10, N, 41).astype(int)); xs, vs = [], []
    for a, b in zip(edges[:-1], edges[1:]): xs.append(math.sqrt(a*b)); vs.append(Tp[a:b].var())
    c = PF.fold(np.array(xs), np.array(vs), {'c': (lambda n, c, d: c*np.log(n) + d, [1.0, 0.0])}, var=np.log)['c']['p'][0]
    t2 = abs(c/3 - 1) < 0.05
    return t1 and t2, dict(beal_recount=t1, planted_var_c=c)

# ---------------- teeth, run, report
def teeth():
    t1 = abs(lam((100/1000.0)**2, 100.0, 6, 1.0) - 1000.0) < 1e-9
    L = seesaw_lambda(0.05); t2 = abs(L/1.21e15 - 1) < 0.01
    x = np.linspace(6, 30, 25); y = 1.0 + 3/x**2 - 20/x**4 + np.random.default_rng(436).normal(0, 1e-7, 25)
    basis = [lambda x: np.ones_like(x)] + [(lambda k: (lambda x: x**(-2*k)))(k) for k in range(1, 4)]
    b, _ = series_fit(x, y, basis); t3 = b['order'] == 3 and abs(b['coef'][0] - 1) < 1e-5
    return t1 and t2 and t3, dict(planted_Lambda=t1, seesaw=dict(ok=t2, Lambda=L), planted_order=dict(ok=t3, order=b['order']))

def run(out='cloud_runs/C436_eft.json'):
    t0 = time.time(); R = {}; fn = os.path.join(HERE, out); save = lambda: json.dump(R, open(fn, 'w'), indent=1, default=str)
    ok, R['teeth'] = teeth(); save()
    if not ok: R['stopped'] = 'teeth failed'; save(); return R
    R['UFE'] = ufe(); save()
    if os.path.exists(os.path.join(HERE, 'cloud_runs/C435_prizefold.json')): R['PRIZE'] = prize(); save()
    ok2, R['teeth_c440'] = teeth_c440(); save()
    if ok2: R['BEAL_FOLD'] = beal_foldback(); save(); R['COLLATZ_FOLD'] = collatz_foldback(); save()
    R['seconds'] = round(time.time() - t0); save(); return R

def report(fn='cloud_runs/C436_eft.json', md='EFT_STAGE.md'):
    R = json.load(open(os.path.join(HERE, fn))); L = ['# EFT stage (C436): what is still unsolved, quantified the standard way\n', f"Teeth: {R['teeth']}. {R.get('seconds')} s.\n"]
    U = R.get('UFE', {}); rows = U.get('lights', {}); cls = {}
    for k, v in rows.items(): cls.setdefault(v['cls'], []).append(k)
    L.append(f"## A. UFE failing lights (string scale M_s = {U.get('M_s', 0):.3g} GeV)\n" + '\n'.join(f'- {c}: {len(v)}' for c, v in sorted(cls.items())))
    L.append('\n| light | class | node scale E (GeV) | mismatch delta | Lambda (d6, tree) | Lambda range d6 loop..strong | sigma |\n|---|---|---|---|---|---|---|')
    for k, v in sorted(rows.items(), key=lambda kv: (kv[1]['cls'], kv[0])):
        if 'Lambda_d6_tree' in v:
            g = v['Lambda_grid']; L.append(f"| {k} | {v['cls']} | {v['E_GeV']:.3g} | {v['delta']:.3g} | {v['Lambda_d6_tree']:.3g} | {g['d6_loop']:.2g} .. {g['d6_strong']:.2g} | |")
        elif v['cls'] == 'TENSION': L.append(f"| {k} | TENSION | {v.get('E_GeV')} | | | | {v['sigma']:.3g} |")
        else: L.append(f"| {k} | {v['cls']} | | | | | |")
    P = R.get('PRIZE')
    if P:
        y = P['YM_h=0.5']; L.append(f"\n## B. Prize residuals\n- YM toy (h = 0.5): finite-size series order {y['best']['order']}: g_inf = {y['g_inf']:.5f} +- {y['g_err']:.1g} vs exact {y['exact']} -> {'PASS' if y['pass_evidence'] else 'FAIL'} (toy)")
        for n, v in P['BSD']['curves'].items(): L.append(f"- BSD {n}: rank {v['known_rank']}, re-read r = {v['r']:.3f} +- {v['r_err']:.2g} (series order {v['order']})" if v['r'] is not None else f"- BSD {n}: order {v['order']}")
        b = P['PNP']['best']; L.append(f"- PNP: ln W = lc + b n + k ln n, best order {b['order']}: coef {[round(c, 4) for c in b['coef']]} +- {[round(e, 3) for e in b['err']]}")
        for w in P['RH_S']['windows']: L.append(f"- RH S(T) window T~{w['T']:.0f}: mean {w['mean']:+.3f}, var {w['var']:.3f} vs Selberg leading {w['selberg']:.3f}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['teeth']: print(teeth())
    elif sys.argv[1:] == ['report']: print(report())
    else: run(); print(report())
