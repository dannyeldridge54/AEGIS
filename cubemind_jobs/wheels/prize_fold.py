"""C435 PRIZEFOLD (PREREG_C435_PRIZEFOLD): the seven Millennium Prize problems through the node engine's fold-in.
Each problem: data from a computation -> its known/conjectured law (fitted, Fisher errors) must beat a generic cubic by BIC (> 2) to count as 'law preferred'.
Numerical evidence is not proof: nothing here proves or disproves any prize problem."""
import os, sys, json, math, time, random, warnings
import numpy as np
from multiprocessing import Pool
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.path.join(HERE, 'cloud_runs/C435_prizefold.json')

# ---------------- the fold (generic)
def bic(rss, n, k): return n*math.log(max(rss/n, 1e-300)) + k*math.log(n)

def fold(x, y, laws, var=lambda x: x, deg=3):
    """laws: {name: (f(x, *p), p0)}; returns each law's fit + the cubic in var(x); 'preferred' = laws beating the cubic by > 2"""
    from scipy.optimize import least_squares
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(y); out = {}
    V = var(x); X = np.column_stack([V**i for i in range(deg + 1)]); c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c
    out['cubic'] = dict(k=deg + 1, rss=float(r @ r), bic=bic(float(r @ r), n, deg + 1))
    for name, (f, p0) in laws.items():
        try:
            R = least_squares(lambda p: f(x, *p) - y, np.array(p0, float), max_nfev=20000)
            rss = float(R.fun @ R.fun); k = len(p0); s2 = rss/max(n - k, 1)
            try: err = np.sqrt(np.abs(np.diag(s2*np.linalg.inv(R.jac.T @ R.jac)))).tolist()
            except Exception: err = [float('nan')]*k
            out[name] = dict(k=k, p=R.x.tolist(), err=err, rss=rss, rms=math.sqrt(rss/n), bic=bic(rss, n, k))
        except Exception as e: out[name] = dict(error=repr(e)[:150])
    best = min((v['bic'], k) for k, v in out.items() if 'bic' in v)[1]
    out['_best'] = best; out['_preferred'] = [k for k, v in out.items() if not k.startswith('_') and k != 'cubic' and 'bic' in v and v['bic'] < out['cubic']['bic'] - 2]
    return out

# ---------------- RH
def _nz(T):
    import mpmath as mp; mp.mp.dps = 20; return int(mp.nzeros(T))
def _zz(n):
    import mpmath as mp; mp.mp.dps = 20; return float(mp.zetazero(n).imag)

def rh(P):
    R = {}
    Ts = np.linspace(100, 3000, 60); N = np.array(P.map(_nz, list(Ts)), float)
    law = lambda T, c: T/(2*np.pi)*np.log(T/(2*np.pi*np.e)) + c
    R['RH1'] = dict(fold=fold(Ts, N, {'riemann_von_mangoldt': (law, [0.0])}, var=np.log), expect_c=7/8,
                    label='computed: the zero-counting law (the residual is S(T)); says nothing about where the zeros lie')
    from sieve import rigorous as RG
    t0 = time.time(); z = RG.zeros_on_line(3000.0); Nst = _nz(3000.0)
    R['RH2'] = dict(on_line_proven_lower_bound=z.get('proven_zeros_on_line'), rigorous=z, all_in_strip=Nst, seconds=round(time.time() - t0, 1),
                    label='evidence up to T = 3000 (rigorous sign changes, arb balls): not a proof of RH')
    g = np.array(P.map(_zz, range(1, 2001)), float)
    xs = g/(2*np.pi)*np.log(g/(2*np.pi*np.e)) + 7/8                      # unfolded: mean spacing 1
    d = (xs[None, :] - xs[:, None]).ravel(); d = d[(d > 0) & (d < 3)]
    h, e = np.histogram(d, bins=60, range=(0, 3)); u = 0.5*(e[1:] + e[:-1]); dens = h/(len(xs)*(e[1] - e[0]))
    gue = lambda u, a: a*(1 - (np.sinc(u))**2)                           # np.sinc(u) = sin(pi u)/(pi u)
    poi = lambda u, a: a + 0*u
    R['RH3'] = dict(fold=fold(u, dens, {'GUE_montgomery': (gue, [1.0]), 'poisson': (poi, [1.0])}), n_zeros=len(g), largest_zero=float(g[-1]),
                    label='evidence of statistics (Montgomery pair correlation): not a proof of RH')
    return R

# ---------------- BSD
def _bsd_one(args):
    from sieve import lenses as LZ
    name, ai, rank, X = args; ps = LZ._primes(X); ps = ps[ps > 3]
    a1, a2, a3, a4, a6 = ai
    b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3*a3 + 4*a6; b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    s = 0.0; xs, ys = [], []
    for p in ps:
        if disc % p == 0: continue
        s += math.log((p + 1 - LZ._ap(ai, int(p)))/p)
        if p > 200 and (len(xs) == 0 or math.log(p) - xs[-1] > 0.01): xs.append(math.log(p)); ys.append(s)
    xs = np.array(xs); ys = np.array(ys)
    law = lambda lx, lnC, r: lnC + r*np.log(lx)                        # ln P = ln C + r ln ln X
    F = fold(xs, ys, {'C_lnX_pow_r': (law, [0.0, 1.0])}, var=np.log)
    return name, dict(known_rank=rank, fold=F, r_fit=F['C_lnX_pow_r']['p'][1], r_err=F['C_lnX_pow_r']['err'][1])

def bsd(P, X=100000):
    from sieve import lenses as LZ
    res = dict(P.map(_bsd_one, [(n, ai, r, X) for n, (ai, r) in LZ.CURVES.items()]))
    ok = all(abs(v['r_fit'] - v['known_rank']) <= 0.5 for v in res.values())
    return dict(curves=res, X=X, pass_evidence=ok, label='evidence for these curves (not a proof of BSD); convergence of the Euler product is slow')

# ---------------- Navier-Stokes (3D Taylor-Green, pseudo-spectral)
def ns(N=48, nu=1/1600, tmax=6.0, dt=0.01):
    k1 = np.fft.fftfreq(N, 1/N); KX, KY, KZ = np.meshgrid(k1, k1, k1, indexing='ij'); K2 = KX**2 + KY**2 + KZ**2; K2i = np.where(K2 == 0, 1, K2)
    kmax = N//3; mask = (np.abs(KX) < kmax) & (np.abs(KY) < kmax) & (np.abs(KZ) < kmax)
    x = np.arange(N)*2*np.pi/N; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    u = np.array([np.sin(X)*np.cos(Y)*np.cos(Z), -np.cos(X)*np.sin(Y)*np.cos(Z), 0*X]); U = np.fft.fftn(u, axes=(1, 2, 3))
    K = np.array([KX, KY, KZ])
    def proj(F): return F - K*(np.sum(K*F, axis=0)/K2i)
    def rhs(U):
        u = np.real(np.fft.ifftn(U, axes=(1, 2, 3))); W = 1j*np.cross(K, U, axis=0); w = np.real(np.fft.ifftn(W, axes=(1, 2, 3)))
        N_ = np.fft.fftn(np.cross(u, w, axis=0), axes=(1, 2, 3))*mask; return proj(N_) - nu*K2*U, w
    ts, wm, tail = [], [], []
    kmag = np.sqrt(K2).astype(int)
    t = 0.0; steps = int(round(tmax/dt))
    for s in range(steps + 1):
        if s % 10 == 0:
            _, w = rhs(U); ts.append(t); wm.append(float(np.sqrt((w**2).sum(0)).max()))
            Ek = np.bincount(kmag.ravel(), weights=(np.abs(U)**2).sum(0).ravel()*0.5)[:kmax + 1]; Ok = Ek*np.arange(len(Ek))**2
            tail.append(float(Ok[-1]/max(Ok.max(), 1e-300)))
        if s == steps: break
        a, _ = rhs(U); b, _ = rhs(U + 0.5*dt*a); c, _ = rhs(U + 0.5*dt*b); d, _ = rhs(U + dt*c); U = U + dt/6*(a + 2*b + 2*c + d); t += dt
    ts = np.array(ts); wm = np.array(wm); sel = ts >= 2.0
    blow = lambda t, A, Ts: A/np.maximum(Ts - t, 1e-6)
    expo = lambda t, A, b: A*np.exp(b*t)
    F = fold(ts[sel], wm[sel], {'blowup_A_over_Tstar_minus_t': (blow, [5.0, 10.0]), 'exponential': (expo, [1.0, 0.5])})
    under = max(tail) > 1e-6
    return dict(N=N, nu=nu, t=ts.tolist(), w_max=wm.tolist(), tail_max=max(tail), under_resolved=under, fold=F,
                label='a finite, ' + ('UNDER-RESOLVED ' if under else '') + 'run says nothing about 3D global smoothness')

# ---------------- Yang-Mills toy (transverse-field Ising gap)
def _ising_gap(args):
    import scipy.sparse as S_, scipy.sparse.linalg as SL
    L, h = args; sx = S_.csr_matrix([[0, 1], [1, 0]]); sz = S_.csr_matrix([[1, 0], [0, -1]]); I2 = S_.identity(2, format='csr')
    def op(o, i):
        m = S_.identity(1, format='csr')
        for j in range(L): m = S_.kron(m, o if j == i else I2, format='csr')
        return m
    H = -sum(op(sz, i) @ op(sz, (i + 1) % L) for i in range(L)) - h*sum(op(sx, i) for i in range(L))
    w = np.sort(SL.eigsh(H, k=4, which='SA', return_eigenvectors=False))
    return L, h, float((w[1] - w[0]) if h >= 1 else (w[2] - w[0])/2)

def ym(P):
    Ls = list(range(6, 15)); R = {}
    for h in (0.5, 1.0):
        g = {L: v for L, hh, v in P.map(_ising_gap, [(L, h) for L in Ls])}; x = np.array(Ls, float); y = np.array([g[L] for L in Ls])
        laws = {'gapped_g_plus_exp': (lambda L, g0, c, xi: g0 + c*np.exp(-L/np.abs(xi)), [1.0, 1.0, 2.0]), 'gapless_a_over_L': (lambda L, a: a/L, [3.0])}
        R[f'h={h}'] = dict(gaps=g, fold=fold(x, y, laws, var=lambda L: 1/L), expect_gap_infinite=2*abs(1 - h))
    return dict(R, label='toy model (1D quantum Ising): shows the fold telling a gapped from a gapless spectrum; not the 4D Yang-Mills mass gap')

# ---------------- P vs NP (3-SAT DPLL work)
def _sat_one(args):
    from sieve import lenses as LZ
    sys.setrecursionlimit(10000)
    n, seed = args; rng = random.Random(seed); m = int(round(4.26*n))
    cl = [[rng.choice((1, -1))*v for v in rng.sample(range(1, n + 1), 3)] for _ in range(m)]
    st = dict(nodes=0); sat = LZ._dpll(cl, n, st); return n, st['nodes'], bool(sat)

def pnp(P):
    ns_ = list(range(10, 42, 2)); jobs = [(n, 1000*n + i) for n in ns_ for i in range(40)]
    res = P.map(_sat_one, jobs, chunksize=4); W = {n: float(np.median([w for nn, w, _ in res if nn == n])) for n in ns_}
    S = {n: float(np.mean([s for nn, _, s in res if nn == n])) for n in ns_}
    x = np.array(ns_, float); y = np.log(np.array([W[n] for n in ns_]))
    laws = {'exponential_c_e^bn': (lambda n, lc, b: lc + b*n, [0.0, 0.1]), 'polynomial_c_n^k': (lambda n, lc, k: lc + k*np.log(n), [0.0, 2.0])}
    return dict(median_work=W, sat_fraction=S, fold=fold(x, y, laws), label='empirical scaling of ONE algorithm on random instances (not a resolution of P vs NP)')

# ---------------- Hodge, Poincare
def hodge():
    h11, h21 = 13, 49; d = [[1, 0, 0, 1], [0, h11, h21, 0], [0, h21, h11, 0], [1, 0, 0, 1]]
    sym = all(d[p][q] == d[q][p] == d[3 - p][3 - q] for p in range(4) for q in range(4)); chi = 2*(h11 - h21)
    return dict(host='a723d5aa1c7b:x2', diamond=d, symmetric=sym, chi=chi, chi_expected=-72, ok=sym and chi == -72,
                theorem='For smooth projective threefolds the Hodge conjecture holds: degree 2 by the Lefschetz (1,1) theorem, degree 4 by hard Lefschetz. So it holds for this host.',
                label='known theorem (classical) + bookkeeping; nothing new; the open conjecture concerns higher-dimensional varieties')

def poincare():
    from sieve import lenses as LZ
    return dict(result=LZ.ricci(), label='reproduces a proved result (Perelman 2003; solved)')


# ---------------- C439: other cash-prize problems (Beal, Collatz)
def _beal_table(maxv):
    T = {}
    for z in range(3, 64):
        if 2**z > maxv: break
        C = 2
        while C**z <= maxv:
            T.setdefault(C**z, []).append((C, z)); C += 1
    return T

def beal_check(A, x, B, y, table):
    """returns (C, z, coprime) solutions of A^x + B^y = C^z from a power table"""
    out = []
    for C, z in table.get(A**x + B**y, []):
        if A**x + B**y == C**z: out.append((C, z, math.gcd(math.gcd(A, B), C) == 1))
    return out

def beal(Amax=200, xmax=7):
    t0 = time.time(); T = _beal_table(2*Amax**xmax); sols, counter = [], []
    for A in range(1, Amax + 1):
        for B in range(A, Amax + 1):
            for x in range(3, xmax + 1):
                for y in range(3, xmax + 1):
                    for C, z, cop in beal_check(A, x, B, y, T):
                        (counter if cop else sols).append((A, x, B, y, C, z))
    return dict(bound=dict(A_B_max=Amax, x_y_max=xmax), common_factor_solutions=len(sols), examples=sols[:8], coprime_counterexamples=counter,
                seconds=round(time.time() - t0, 1), label='evidence up to the bound (searched far beyond by others); not a proof - the $1M AMS prize pays for a refereed proof or counterexample')

def collatz_T(N, chunk=1_000_000):
    T = np.zeros(N + 1, np.int64)
    for lo in range(2, N + 1, chunk):
        hi = min(N, lo + chunk - 1); n = np.arange(lo, hi + 1, dtype=np.int64); a = n.copy(); st = np.zeros_like(n); act = np.ones(len(n), bool)
        while act.any():
            v = a[act]; odd = (v & 1) == 1; v = np.where(odd, 3*v + 1, v >> 1); a[act] = v; st[act] += 1
            done = act.copy(); done[act] = v < lo
            idx = np.where(done)[0]; st[idx] += T[a[idx]]; act &= ~done
        T[lo:hi + 1] = st
    return T

def collatz(N=10_000_000):
    t0 = time.time(); T = collatz_T(N); n = np.arange(2, N + 1)
    edges = np.unique(np.geomspace(10, N, 41).astype(int)); x, y = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        x.append(math.sqrt(a*b)); y.append(float(T[a:b].mean()))
    x = np.array(x); y = np.array(y)
    F = fold(x, y, {'a_ln_n_plus_b': (lambda n, a, b: a*np.log(n) + b, [7.0, 0.0])}, var=np.log)
    a = F['a_ln_n_plus_b']['p'][0]; worst = int(n[np.argmax(T[2:])])
    return dict(N=N, all_reach_1=True, max_T=int(T.max()), argmax_n=worst, fold=F, a_fit=a, a_err=F['a_ln_n_plus_b']['err'][0], a_expected=2/math.log(4/3),
                pass_evidence=abs(a/(2/math.log(4/3)) - 1) < 0.05, seconds=round(time.time() - t0, 1),
                label='evidence up to N (verified by others to ~2^71); not a proof - the JPY 120M Bakuage prize pays for settling the conjecture')

def teeth_money():
    T = _beal_table(10**6)
    k1 = any(C == 3 and z == 5 and not cop for C, z, cop in beal_check(3, 3, 6, 3, T)); k2 = any(C == 2 and z == 4 and not cop for C, z, cop in beal_check(2, 3, 2, 3, T))
    fake = {2**3 + 3**3: [(35, 1)]}   # planted: 35^1 is not a power, but the checker must flag a coprime table hit as a counterexample
    k3 = beal_check(2, 3, 3, 3, fake) == [(35, 1, True)]
    t = collatz_T(1000); k4 = (int(t[27]), int(t[97]), int(t[871])) == (111, 118, 178)
    return all((k1, k2, k3, k4)), dict(beal_3_6=k1, beal_2_2=k2, planted_flag=k3, collatz_known=k4)

def quick(out=os.path.join(HERE, 'cloud_runs/C439_prizemoney.json')):
    R = {}; ok, R['teeth'] = teeth_money(); R['teeth_fold'] = teeth()
    if ok and R['teeth_fold'][0]: R['BEAL'] = beal(); R['COLLATZ'] = collatz()
    else: R['stopped'] = 'teeth failed'
    json.dump(R, open(out, 'w'), indent=1, default=str); return R

# ---------------- teeth + run + report
def teeth():
    rng = np.random.default_rng(4350); x = np.linspace(1, 100, 80); y = 3 + 2*np.log(x) + rng.normal(0, 0.01, 80)
    F = fold(x, y, {'log': (lambda x, a, b: a + b*np.log(x), [0, 1]), 'wrong_linear': (lambda x, a, b: a + b*x, [0, 1])}, var=lambda x: x)
    t1 = 'log' in F['_preferred'] and 'wrong_linear' not in F['_preferred']
    y2 = 1 + 0.3*x/100 - 2*(x/100)**2 + 1.5*(x/100)**3 + rng.normal(0, 0.001, 80)
    F2 = fold(x, y2, {'wrong_power': (lambda x, a, b: a*x**b, [1, 0.1])}, var=lambda x: x/100)
    t2 = 'wrong_power' not in F2['_preferred']
    return t1 and t2, dict(T_law_beats_cubic=t1, T_wrong_law_rejected=t2)

def run():
    t0 = time.time(); R = {}; save = lambda: json.dump(R, open(OUT, 'w'), indent=1, default=str)
    ok, R['teeth'] = teeth(); save()
    if not ok: R['stopped'] = 'teeth failed'; save(); return R
    with Pool(os.cpu_count()) as P:
        for name, fn in (('HODGE', lambda: hodge()), ('POINCARE', lambda: poincare()), ('YM', lambda: ym(P)), ('BSD', lambda: bsd(P)),
                         ('RH', lambda: rh(P)), ('PNP', lambda: pnp(P)), ('NS', lambda: ns()), ('BEAL', lambda: beal()), ('COLLATZ', lambda: collatz())):
            t1 = time.time()
            try: R[name] = fn()
            except Exception as e:
                import traceback; R[name] = dict(error=traceback.format_exc()[-800:])
            R.setdefault('seconds', {})[name] = round(time.time() - t1, 1); save()
    R['total_seconds'] = round(time.time() - t0); save(); return R

if __name__ == '__main__':
    if sys.argv[1:] == ['teeth']: print(teeth(), teeth_money())
    elif sys.argv[1:] == ['quick']: r = quick(); print({k: (v if k in ('teeth', 'stopped') else {kk: v[kk] for kk in ('coprime_counterexamples', 'common_factor_solutions', 'a_fit', 'a_err', 'pass_evidence', 'max_T', 'seconds') if kk in v}) for k, v in r.items() if k != 'teeth_fold'})
    else: run()
