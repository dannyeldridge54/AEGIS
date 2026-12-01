"""THE SIEVE - lens library (SIEVE_MASTER_PLAN section 10): math knowledge as rails. Each lens: match(text/eq), layers (how it dissects
the equation), probes -> [dict(name, value, expect, PASS, label, seconds)]. Every probe carries an honest label:
'computed', 'evidence (not proof)', 'checks a known solution', 'toy model', or 'reproduces a proved result'.
Generic lenses run on any pasted equation: symmetry, zeros, limits."""
import math, time, random
import numpy as np
import sympy as sp

def _probe(name, fn, expect, label, ok):
    t0 = time.time()
    try: v = fn(); P = bool(ok(v))
    except Exception as e: v, P = f'{type(e).__name__}: {e}', False
    return dict(name=name, value=v, expect=expect, PASS=P, label=label, seconds=round(time.time() - t0, 2))

# ======================================================================= generic lenses (any equation)
def generic(eq):
    ex = eq['residual'] if eq.get('residual') is not None else eq['lhs']; syms = sorted(ex.free_symbols, key=str); out = []
    for s in syms[:3]:
        for nm, sub in ((f'{s} -> -{s}', -s), (f'{s} -> 1-{s}', 1 - s), (f'{s} -> 1/{s}', 1/s)):
            def chk(sub=sub, s=s):
                d = sp.simplify(ex.subs(s, sub) - ex)
                if d == 0: return 'symmetric'
                if sp.simplify(ex.subs(s, sub) + ex) == 0: return 'antisymmetric'
                return 'no'
            out.append(_probe(f'symmetry {nm}', chk, 'reported', 'computed', lambda v: True))
        def lim(s=s):
            return {str(p): str(sp.limit(ex, s, p)) for p in (0, sp.oo)}
        out.append(_probe(f'limits in {s}', lim, 'reported', 'computed', lambda v: True))
    if len(syms) == 1:
        s = syms[0]
        def zeros(s=s):
            f = sp.lambdify(s, ex, 'numpy'); xs = np.linspace(-20, 20, 40001)
            with np.errstate(all='ignore'): ys = np.real(f(xs))*np.ones_like(xs)
            idx = np.where(np.sign(ys[:-1])*np.sign(ys[1:]) < 0)[0]
            from scipy.optimize import brentq
            g = lambda x: float(np.real(f(x)))
            return [round(brentq(g, xs[i], xs[i + 1]), 10) for i in idx[:50]]
        out.append(_probe(f'real zeros of the residual in {s} on [-20, 20]', zeros, 'reported', 'computed', lambda v: True))
    return out

# ======================================================================= Riemann (zeta)
def _primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def riemann(T=200.0, K=100):
    import mpmath as mp
    mp.mp.dps = 20; out = []
    out.append(_probe('series vs Euler prime product at s = 2 (both must equal pi^2/6)',
                      lambda: dict(series=float(np.sum(1.0/np.arange(1, 10**6 + 1)**2)), product=float(np.prod(1/(1 - 1.0/_primes(10**6).astype(float)**2))), exact=math.pi**2/6),
                      'both within 1e-5 of pi^2/6', 'computed', lambda v: abs(v['series'] - v['exact']) < 1e-5 and abs(v['product'] - v['exact']) < 1e-5))
    def fe():
        xi = lambda s: 0.5*s*(s - 1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s); rnd = random.Random(7); worst = 0
        for _ in range(6):
            s = mp.mpc(rnd.uniform(-3, 4), rnd.uniform(-30, 30)); worst = max(worst, float(abs(xi(s) - xi(1 - s))/max(abs(xi(s)), 1e-30)))
        return worst
    out.append(_probe('functional equation xi(s) = xi(1-s) at 6 random complex s (relative difference)', fe, '< 1e-12', 'computed', lambda v: v < 1e-12))
    def line_zeros():
        ts = np.arange(0.5, T, 0.02); z = np.array([float(mp.siegelz(t)) for t in ts]); n_line = int(np.sum(np.sign(z[:-1])*np.sign(z[1:]) < 0))
        n_all = int(mp.nzeros(T)); return dict(T=T, on_critical_line=n_line, all_in_strip=n_all)
    out.append(_probe(f'zeros up to height T = {T:g}: on the 1/2 line (sign changes of Hardy Z) vs all zeros in the strip (argument principle)', line_zeros,
                      'equal counts: every zero up to T lies on the line', 'evidence up to height T (not a proof of RH)', lambda v: v['on_critical_line'] == v['all_in_strip']))
    def explicit():
        zs = [mp.zetazero(k) for k in range(1, K + 1)]; P_ = _primes(1100)
        def psi_true(x):
            s = 0.0
            for p in P_[P_ <= x]:
                pk = p
                while pk <= x: s += math.log(p); pk *= p
            return s
        def psi_zeros(x, k):
            s = x - math.log(2*math.pi) - 0.5*math.log(1 - x**-2)
            for r in zs[:k]: s -= 2*float(mp.re(mp.power(x, r)/r))
            return s
        xs = np.arange(100.5, 1000.5, 9.0)   # the truncated sum oscillates around the steps, so convergence is judged on the average error over many x
        e10 = float(np.mean([abs(psi_zeros(x, 10) - psi_true(x)) for x in xs])); eK = float(np.mean([abs(psi_zeros(x, K) - psi_true(x)) for x in xs]))
        return dict(x_range=[100.5, 1000.5], mean_error_10_zeros=round(e10, 3), mean_error_K_zeros=round(eK, 3), K=K)
    out.append(_probe('explicit formula: the prime sum psi(x) rebuilt from the zeros, mean error over 100 < x < 1000', explicit, 'more zeros -> smaller mean error',
                      'computed (shows zeros and primes are one structure)', lambda v: v['mean_error_K_zeros'] < v['mean_error_10_zeros']))
    return out

# ======================================================================= Birch and Swinnerton-Dyer
CURVES = {'32a2 (rank 0): y^2 = x^3 - x': ((0, 0, 0, -1, 0), 0), '37a1 (rank 1): y^2 + y = x^3 - x': ((0, 0, 1, -1, 0), 1),
          '389a1 (rank 2): y^2 + y = x^3 + x^2 - 2x': ((0, 1, 1, -2, 0), 2), '5077a1 (rank 3): y^2 + y = x^3 - 7x + 6': ((0, 0, 1, -7, 6), 3)}
def _ap(ai, p):
    a1, a2, a3, a4, a6 = ai; x = np.arange(p, dtype=np.int64)
    D = ((a1*x + a3)**2 + 4*(x**3 + a2*x**2 + a4*x + a6)) % p
    sq = np.zeros(p, bool); sq[(x*x) % p] = True
    leg = np.where(D == 0, 0, np.where(sq[D], 1, -1)); return -int(leg.sum())
def bsd(X=20000):
    out = []; ps = _primes(X); ps = ps[ps > 3]
    for name, (ai, rank) in CURVES.items():
        def est(ai=ai):
            a1, a2, a3, a4, a6 = ai
            b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3*a3 + 4*a6; b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
            disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
            s, xs, ys = 0.0, [], []
            for p in ps:
                if disc % p == 0: continue
                Np = p + 1 - _ap(ai, int(p)); s += math.log(Np/p)
                if p > 200: xs.append(math.log(math.log(p))); ys.append(s)
            slope = float(np.polyfit(xs, ys, 1)[0]); return dict(slope_estimate=round(slope, 2), known_rank=rank)
        out.append(_probe(f'{name}: growth of prod N_p/p ~ (log X)^r up to X = {X}', est, f'slope near the rank {rank}', 'evidence for these curves (not a proof of BSD)',
                          lambda v: abs(v['slope_estimate'] - v['known_rank']) < 0.75))
    return out

# ======================================================================= Navier-Stokes
def navier_stokes():
    x, y, z, t, nu = sp.symbols('x y z t nu', real=True); out = []
    def tg():
        F = sp.exp(-2*nu*t); u = sp.sin(x)*sp.cos(y)*F; v = -sp.cos(x)*sp.sin(y)*F; p = sp.Rational(1, 4)*(sp.cos(2*x) + sp.cos(2*y))*F**2
        rx = sp.diff(u, t) + u*sp.diff(u, x) + v*sp.diff(u, y) + sp.diff(p, x) - nu*(sp.diff(u, x, 2) + sp.diff(u, y, 2))
        ry = sp.diff(v, t) + u*sp.diff(v, x) + v*sp.diff(v, y) + sp.diff(p, y) - nu*(sp.diff(v, x, 2) + sp.diff(v, y, 2))
        div = sp.diff(u, x) + sp.diff(v, y); return [str(sp.simplify(e)) for e in (rx, ry, div)]
    out.append(_probe('2D Taylor-Green vortex: momentum x, y and continuity residuals', tg, "['0', '0', '0']", 'checks a known exact solution', lambda v: v == ['0', '0', '0']))
    def abc():
        A, B, C = sp.Integer(1), sp.Rational(1, 2), sp.Rational(1, 3); F = sp.exp(-nu*t)
        U = [(A*sp.sin(z) + C*sp.cos(y))*F, (B*sp.sin(x) + A*sp.cos(z))*F, (C*sp.sin(y) + B*sp.cos(x))*F]; X = [x, y, z]
        p = -sum(c**2 for c in U)/2
        res = [sp.simplify(sp.diff(U[i], t) + sum(U[j]*sp.diff(U[i], X[j]) for j in range(3)) + sp.diff(p, X[i]) - nu*sum(sp.diff(U[i], X[j], 2) for j in range(3))) for i in range(3)]
        return [str(r) for r in res] + [str(sp.simplify(sum(sp.diff(U[i], X[i]) for i in range(3))))]
    out.append(_probe('3D ABC (Beltrami) flow decaying as e^(-nu t), pressure -|u|^2/2: residuals', abc, "['0', '0', '0', '0']", 'checks a known exact solution', lambda v: v == ['0', '0', '0', '0']))
    def shares():
        F = sp.exp(-2*nu*t); u = sp.sin(x)*sp.cos(y)*F; v = -sp.cos(x)*sp.sin(y)*F
        adv = sp.lambdify((x, y, t, nu), u*sp.diff(u, x) + v*sp.diff(u, y)); vis = sp.lambdify((x, y, t, nu), nu*(sp.diff(u, x, 2) + sp.diff(u, y, 2)))
        rng = np.random.default_rng(1); P = rng.uniform(0, 2*np.pi, (2000, 2)); out_ = {}
        for nu_ in (0.01, 1.0):
            a = np.abs(adv(P[:, 0], P[:, 1], 0.0, nu_)).mean(); b = np.abs(vis(P[:, 0], P[:, 1], 0.0, nu_)).mean(); out_[f'nu={nu_}'] = dict(advection_share=round(a/(a + b), 3), viscous_share=round(b/(a + b), 3))
        return out_
    out.append(_probe('dissection: how much of the x-momentum change is advection vs viscosity (Taylor-Green, t = 0)', shares, 'advection dominates at small nu', 'computed',
                      lambda v: v['nu=0.01']['advection_share'] > 0.9 and v['nu=1.0']['viscous_share'] > 0.5))
    out.append(dict(name='3D blow-up question (the prize problem)', value='not addressed', expect='-', PASS=True, label='these checks say nothing about global smoothness in 3D', seconds=0))
    return out

# ======================================================================= Yang-Mills
def _eta():
    e = np.zeros((3, 4, 4))
    for a in range(3):
        for m in range(3):
            for n in range(3):
                e[a, m, n] = [[[0, 0, 0], [0, 0, 1], [0, -1, 0]], [[0, 0, -1], [0, 0, 0], [1, 0, 0]], [[0, 1, 0], [-1, 0, 0], [0, 0, 0]]][a][m][n]
        e[a, a, 3] = 1; e[a, 3, a] = -1
    return e
def yang_mills():
    out = []; eta = _eta(); rho = 1.0; X = sp.symbols('x0:4', real=True); r2 = sum(s**2 for s in X)
    A = [[2*sum(eta[a, m, n]*X[n] for n in range(4))/(r2 + rho**2) for m in range(4)] for a in range(3)]
    eps = lambda a, b, c: int(sp.LeviCivita(a, b, c))
    def Fsym():
        return [[[sp.diff(A[a][n], X[m]) - sp.diff(A[a][m], X[n]) + sum(eps(a, b, c)*A[b][m]*A[c][n] for b in range(3) for c in range(3)) for n in range(4)] for m in range(4)] for a in range(3)]
    F = Fsym(); f = sp.lambdify(X, F, 'numpy')
    def selfdual():
        rng = np.random.default_rng(3); worst = 0.0
        for _ in range(20):
            p = rng.normal(size=4); Fn = np.array(f(*p), float)
            dual = np.zeros_like(Fn)
            for m in range(4):
                for n in range(4):
                    for r in range(4):
                        for s in range(4):
                            e4 = int(sp.LeviCivita(m, n, r, s))
                            if e4: dual[:, m, n] += 0.5*e4*Fn[:, r, s]
            closed = -4*eta*rho**2/(p @ p + rho**2)**2
            worst = max(worst, float(np.abs(Fn - dual).max()), float(np.abs(Fn - closed).max()))
        return worst
    out.append(_probe('BPST instanton: F equals its dual (self-dual, so it solves D*F = 0) and matches -4 eta rho^2/(x^2+rho^2)^2, 20 random points', selfdual, '< 1e-12',
                      'checks a known classical solution', lambda v: v < 1e-12))
    def action():
        from scipy.integrate import quad
        I, _ = quad(lambda r: 192*rho**4/(r*r + rho**2)**4*2*math.pi**2*r**3, 0, np.inf); return dict(S=I/4, expect=8*math.pi**2)
    out.append(_probe('instanton action (1/4) int F^a F^a = 8 pi^2 (topological charge 1)', action, '8 pi^2', 'computed', lambda v: abs(v['S'] - v['expect']) < 1e-6))
    def ising():
        import scipy.sparse as S_, scipy.sparse.linalg as SL
        L = 12; N = 2**L; sx = S_.csr_matrix([[0, 1], [1, 0]]); sz = S_.csr_matrix([[1, 0], [0, -1]]); I2 = S_.identity(2, format='csr')
        def op(o, i):
            m = S_.identity(1, format='csr')
            for j in range(L): m = S_.kron(m, o if j == i else I2, format='csr')
            return m
        ZZ = sum(op(sz, i) @ op(sz, (i + 1) % L) for i in range(L)); XX = sum(op(sx, i) for i in range(L)); res = {}
        for h in (0.5, 0.9, 1.0, 1.1, 1.5, 2.0):
            w = np.sort(SL.eigsh(-ZZ - h*XX, k=4, which='SA', return_eigenvectors=False))
            gap = (w[1] - w[0]) if h >= 1 else (w[2] - w[0])/2   # ordered phase on a ring: the lowest excitation in the ground state's parity sector is a PAIR of domain walls (2 x the gap)
            res[h] = dict(gap=round(float(gap), 4), infinite_chain=round(2*abs(1 - h), 4))
        return res
    out.append(_probe('mass-gap toy: transverse-field Ising chain (12 sites), gap vs field h; the exact infinite-chain gap is 2|1-h|', ising,
                      'the gap shrinks toward h = 1 and matches 2|1-h| away from it', 'toy model (not the 4D quantum Yang-Mills gap)',
                      lambda v: v[1.0]['gap'] < v[1.5]['gap'] and v[1.0]['gap'] < v[0.5]['gap'] and abs(v[2.0]['gap'] - 2.0) < 0.05 and abs(v[1.5]['gap'] - 1.0) < 0.05 and abs(v[0.5]['gap'] - 1.0) < 0.1))
    return out

# ======================================================================= Hodge
HODGE = {'quintic in P4': (1, 101), 'mirror quintic': (101, 1), 'P5[3,3] complete intersection': (1, 73)}
def hodge():
    out = []
    for name, (h11, h21) in HODGE.items():
        def diamond(h11=h11, h21=h21):
            H = {(0, 0): 1, (1, 1): h11, (2, 2): h11, (3, 3): 1, (2, 1): h21, (1, 2): h21, (3, 0): 1, (0, 3): 1}
            for p in range(4):
                for q in range(4): H.setdefault((p, q), 0)
            sym = all(H[(p, q)] == H[(q, p)] == H[(3 - p, 3 - q)] for p in range(4) for q in range(4))
            chi = sum((-1)**(p + q)*H[(p, q)] for p in range(4) for q in range(4)); return dict(symmetric=sym, chi=chi, chi_formula=2*(h11 - h21))
        out.append(_probe(f'{name} (h11 {h11}, h21 {h21}, literature values): diamond symmetries and chi = 2(h11 - h21)', diamond, 'symmetric, chi matches',
                          'bookkeeping check (the Hodge conjecture itself is not testable numerically)', lambda v: v['symmetric'] and v['chi'] == v['chi_formula']))
    return out

# ======================================================================= P vs NP (random 3-SAT)
def _dpll(clauses, n, stats):
    assign = {}
    def val(l): v = assign.get(abs(l)); return None if v is None else (v if l > 0 else not v)
    def solve():
        stats['nodes'] += 1
        while True:   # unit propagation
            unit = None
            for c in clauses:
                vs = [val(l) for l in c]
                if any(v is True for v in vs): continue
                free = [l for l, v in zip(c, vs) if v is None]
                if not free: return False
                if len(free) == 1: unit = free[0]; break
            if unit is None: break
            assign[abs(unit)] = unit > 0
        free_vars = [v for v in range(1, n + 1) if v not in assign]
        if not free_vars: return True
        cnt = {}
        for c in clauses:
            if any(val(l) is True for l in c): continue
            for l in c:
                if val(l) is None: cnt[abs(l)] = cnt.get(abs(l), 0) + 1
        v = max(cnt, key=cnt.get) if cnt else free_vars[0]
        snap = dict(assign)
        for b in (True, False):
            assign[v] = b
            if solve(): return True
            assign.clear(); assign.update(snap)
        return False
    return solve()
def pnp(n=22, per=24, alphas=(3.0, 3.5, 3.8, 4.0, 4.2, 4.4, 4.6, 5.0, 5.5)):
    def run():
        rng = random.Random(11); res = {}
        for a in alphas:
            m = int(round(a*n)); sat, work = 0, []
            for _ in range(per):
                cl = [[rng.choice((1, -1))*v for v in rng.sample(range(1, n + 1), 3)] for _ in range(m)]
                st = dict(nodes=0); sat += _dpll(cl, n, st); work.append(st['nodes'])
            res[a] = dict(sat_fraction=sat/per, median_work=float(np.median(work)))
        peak = max(res, key=lambda a: res[a]['median_work']); return dict(by_alpha=res, hardest_alpha=peak)
    return [_probe(f'random 3-SAT, {n} variables: satisfiable fraction and solver work against clause ratio', run, 'work peaks and SAT fraction crosses 1/2 near alpha ~ 4.26 (finite-size shift)',
                   'empirical pattern (not a resolution of P vs NP)', lambda v: 3.8 <= v['hardest_alpha'] <= 5.0)]

# ======================================================================= Poincare / Ricci flow
def ricci():
    out = []
    def s3():
        r, t = sp.symbols('r t', positive=True); a, b, c = sp.symbols('a b c', real=True); X = [a, b, c]
        g = sp.diag(r**2, r**2*sp.sin(a)**2, r**2*sp.sin(a)**2*sp.sin(b)**2); gi = g.inv()
        Gam = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
        Ric = sp.zeros(3)
        for j in range(3):
            for k in range(3):
                Ric[j, k] = sp.simplify(sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k]) + sum(Gam[i][i][l]*Gam[l][j][k] - Gam[i][k][l]*Gam[l][j][i] for l in range(3)) for i in range(3)))
        ratio = sp.simplify(Ric[0, 0]/g[0, 0]*r**2)   # Ric = (n-1)/r^2 g on S^3 -> 2
        R = sp.Function('R')(t); sol = sp.dsolve(sp.Eq(sp.diff(R, t), -2*ratio), R)   # R = r^2: d(r^2)/dt = -2 Ric_coefficient
        return dict(Ric_over_g_times_r2=str(ratio), flow=str(sol))
    out.append(_probe('Ricci flow on a round 3-sphere: Ric = 2 g/r^2, so d(r^2)/dt = -4 and r^2 = r0^2 - 4t (shrinks to a point at t = r0^2/4)', s3,
                      "ratio 2; R(t) = C1 - 4t", 'reproduces a proved result (Perelman 2003; solved)', lambda v: v['Ric_over_g_times_r2'] == '2' and '- 4*t' in v['flow'].replace(' ', ' ')))
    return out

PRIZE = dict(riemann=riemann, navier_stokes=navier_stokes, yang_mills=yang_mills, bsd=bsd, hodge=hodge, p_vs_np=pnp, poincare=ricci)
TRIGGERS = dict(riemann=('zeta', 'riemann'), navier_stokes=('navier', 'nabla', 'viscos'), yang_mills=('yang', 'mills', 'instanton'), bsd=('elliptic', 'birch', 'bsd'),
                hodge=('hodge',), p_vs_np=('sat', 'p vs np', 'np-complete'), poincare=('ricci', 'poincare'))
def match(text):
    t = text.lower(); return [k for k, ws in TRIGGERS.items() if any(w in t for w in ws)]
