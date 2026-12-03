"""C427 derive-all stages (UFE_DERIVE_ALL_PLAN.md). Each stage computes; locks in field_tests/rules/PREREG_C427_<id>.md are fixed before runs.
A stage returns dict(status, values, note) like the other engine stages. LENS-track stages return status 'LENS' and never PASS."""
import os, sys, math, json, itertools
import numpy as np
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)

XI_LEAD = 72 * 1.2020569031595942 / (2 * (2 * math.pi) ** 3)            # |chi| zeta(3) / (2 (2 pi)^3), chi = 72

def tau_s(gs):
    """LVS small-cycle volume at the minimum (same formula as e2_vacuum.lvs_vol)"""
    return (XI_LEAD / (2 * gs ** 1.5)) ** (2 / 3)

# ---------------------------------------------------------------- B1: perturbative flavour route at the dP3 point (PREREG_C427_B1)
TARGET_M2M3 = dict(up=3.6e-3, down=1.9e-2)

def _quark_spectrum(arrows, p, m, v, w):
    rows = [f'c3_{k}' for k in range(3)] + [f'c4_{k}' for k in range(3)]; cols = [f'b{i}_{al}' for i in range(3) for al in (0, 1)]
    M = np.zeros((6, 6), complex)
    for sg, terms in ((1, p), (-1, m)):
        for t in terms:
            nm = [arrows[a][0] for a in t]
            c = [x for x in nm if x.startswith('c')][0]; b = [x for x in nm if x.startswith('b')][0]; a = [x for x in nm if x.startswith('a')][0]
            M[rows.index(c), cols.index(b)] += sg * (v if a.endswith('3') else w)[int(a[1])]
    return np.sort(np.linalg.svd(M, compute_uv=False))

def tripartite_check(arrows):
    """proof for closed paths of ANY length (repeated nodes allowed): if every arrow steps class {0,1,2} -> {3,4} -> {5} -> {0,1,2}, a closed path
    has length 3n with n arrows of each kind (a: i->3/4, c: 3/4->5, b: 5->i). An operator bilinear in quarks beyond cubic order then holds
    another (b, c) pair, i.e. needs a coloured vev -> no new quark mass term at any order."""
    cls = lambda n: 0 if n in (0, 1, 2) else (1 if n in (3, 4) else 2)
    kinds = {'a': (0, 1), 'c': (1, 2), 'b': (2, 0)}
    bad = [x for x in arrows if (cls(x[1]), cls(x[2])) != kinds[x[0][0]]]
    return dict(n_arrows=len(arrows), class_cycle='{0,1,2} -> {3,4} -> {5} -> {0,1,2}', violations=len(bad))

def d_B1(ctx):
    import dimer as D
    ctl = D.control()
    if not ctl['PASS']: return dict(status='FAIL', values=dict(control=ctl), note='C^3/Z3 control failed - no verdict')
    arrows, T, nt, nc = D.dp3(); rng = np.random.default_rng(427)
    r1, r2 = [], []
    for p, m in T:
        for _ in range(4):
            v = (rng.normal(size=3) + 1j * rng.normal(size=3)) * 1e-4; w = rng.normal(size=3) + 1j * rng.normal(size=3)
            s = _quark_spectrum(arrows, p, m, v, w); r1.append(s[0] / s[2]); r2.append(s[1] / s[2])
    p, m = T[0]; w0 = rng.normal(size=3) + 1j * rng.normal(size=3)
    for e in (1e-1, 1e-2, 1e-3):
        for v, w in ((np.array([1, e, e * e]) * 1e-4 + 0j, w0), ((rng.normal(size=3) + 0j) * 1e-4, np.array([1, e, e * e]) + 0j)):
            s = _quark_spectrum(arrows, p, m, v, w); r1.append(s[0] / s[2]); r2.append(s[1] / s[2])
    tri = tripartite_check(arrows)
    m2min, m1max = float(min(r2)), float(max(r1))
    ok = all(m2min <= 3 * t for t in TARGET_M2M3.values()) and m1max > 1e-8 and tri['violations'] == 0
    gs = ((ctx.get('0.2') or {}).get('values') or {}).get('best', {}).get('g_s') or 0.1126
    ts = tau_s(gs); need = {k: round(math.log(m2min / t) / (2 * math.pi), 3) for k, t in TARGET_M2M3.items()}
    vals = dict(control=ctl, n_tilings=len(T), draws=len(r2), m1_over_m3_max=m1max, m2_over_m3_min=m2min, m2_over_m3_median=float(np.median(r2)),
                targets=TARGET_M2M3, tripartite=tri, nonpert=dict(tau_needed_E3=need, tau_s_solved=round(ts, 3), e3_suppression_at_tau_s=float(math.exp(-2 * math.pi * ts)), label='ESTIMATE'))
    note = (f'{len(T)} tilings x draws: m1 = 0 always (max m1/m3 {m1max:.1e}), m2/m3 >= {m2min:.2f} (median {np.median(r2):.2f}) vs targets 3.6e-3 / 1.9e-2; '
            f'no holomorphic term of any order adds a quark mass (the quiver is tripartite: every closed path, any length, has equal a, b, c) -> the perturbative route is closed; '
            f'an E3 route needs tau ~ {need["up"]} (up) / {need["down"]} (down) vs tau_s {ts:.2f} of the solved vacuum (ESTIMATE)')
    return dict(status='PASS' if ok else 'FAIL', values=vals, note=note)

# ---------------------------------------------------------------- shared: the solved vacuum
MP = 2.435e18
def _vac(ctx):
    b = ((ctx.get('0.2') or {}).get('values') or {}).get('best') or {}
    W0, gs = b.get('W0', 2.107), b.get('g_s', 0.1126)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(WH)), 'r2engine', 'lab')); sys.path.insert(0, '/home/claude/r2engine/lab')
    try:
        import e2_vacuum as EV; Vol = float(EV.lvs_vol(W0, gs))
    except Exception:
        ts = tau_s(gs); Vol = 3 * W0 * math.sqrt(ts) / (4 * 2 * math.pi) * math.exp(2 * math.pi * ts)
    m32 = math.sqrt(gs / (8 * math.pi)) * W0 * MP / Vol
    import scales
    return dict(W0=W0, gs=gs, Vol=Vol, tau_s=tau_s(gs), m32=m32, m_vol=0.348 * m32 / math.sqrt(Vol), solved=bool(b), Ms=scales.MS(Vol, gs))   # C427 D1: board convention

# ---------------------------------------------------------------- B2: flavour routes beyond the quiver (ESTIMATE; PREREG_C427_B2_C1_C2_A7)
def d_B2(ctx):
    import dimer as D
    v = _vac(ctx); e3 = math.exp(-2 * math.pi * v['tau_s'])
    zero = dict(up=1.3e-5, down=1.1e-3, lepton=2.9e-4)
    arrows, T, _, _ = D.dp3(); p, m = T[0]; rng = np.random.default_rng(4272)
    hv = (rng.normal(size=3) + 1j * rng.normal(size=3)) * 1e-4; fl = rng.normal(size=3) + 1j * rng.normal(size=3)
    def m2m3(eps):
        z = np.array([eps ** i for i in range(3) for _ in (0, 1)])            # right-quark node i gets wavefunction factor eps^i
        rows = [f'c3_{k}' for k in range(3)] + [f'c4_{k}' for k in range(3)]; cols = [f'b{i}_{al}' for i in range(3) for al in (0, 1)]
        M = np.zeros((6, 6), complex)
        for sg, terms in ((1, p), (-1, m)):
            for t in terms:
                nm = [arrows[a][0] for a in t]; c = [x for x in nm if x.startswith('c')][0]; b = [x for x in nm if x.startswith('b')][0]; a = [x for x in nm if x.startswith('a')][0]
                M[rows.index(c), cols.index(b)] += sg * (hv if a.endswith('3') else fl)[int(a[1])]
        s = np.sort(np.linalg.svd(M * z[None, :], compute_uv=False)); return s[1] / s[2]
    grid = np.logspace(0, -4, 81); curve = [(float(e), float(m2m3(e))) for e in grid]
    need = {k: min(curve, key=lambda c: abs(math.log(c[1] / t)))[0] for k, t in TARGET_M2M3.items()}
    hit = {k: abs(math.log(e3 / t)) <= math.log(10) for k, t in zero.items()}
    vals = dict(e3_suppression=e3, tau_s=v['tau_s'], zero_mode_targets=zero, e3_within_x10=hit, kahler_eps_needed=need,
                kahler_curve=curve[::10], label='ESTIMATE')
    note = (f'E3 lift of the massless family: exp(-2 pi tau_s) = {e3:.1e} vs m_u/m_t 1.3e-5 (' + ('within x10' if hit['up'] else 'off') + '); '
            f'Kahler route: wavefunction ratio per node eps = {need["up"]:.2g} (up) / {need["down"]:.2g} (down) gives the m2/m3 targets; '
            'both routes need a computation of the E3 zero modes and the matter Kahler metric on a723 to become derived')
    return dict(status='ESTIMATE', values=vals, note=note)

# ---------------------------------------------------------------- C1: inflaton (blow-up inflation at the solved vacuum)
def d_C1(ctx):
    import blowup as BU, regcache
    R = regcache.load(); As, (ns0, sns) = R['A_s'][0], R['n_s'][:2]
    v = _vac(ctx); rows = []
    for Ns in (50, 55):
        for A in np.logspace(-3, 3, 13):
            o = BU.observables(v['Vol'], v['W0'], Nstar=Ns, npts=20000, gs=v['gs'], A=float(A))
            if o: rows.append(dict(N=Ns, A=float(A), As_ratio=o['A_s'] / As, n_s=o['n_s'], r=o['r']))
    ok = any(abs(math.log(r_['As_ratio'])) <= math.log(3) and abs(r_['n_s'] - ns0) <= 2 * sns for r_ in rows)
    vol_need = None
    for Vol in np.logspace(math.log10(v['Vol']), 7.5, 25):
        o = BU.observables(float(Vol), v['W0'], Nstar=55, npts=20000, gs=v['gs'], A=1.0)
        if o and o['A_s'] / As <= 1.0: vol_need = dict(Vol=float(Vol), n_s=o['n_s'], r=o['r']); break
    q = [r_['As_ratio'] for r_ in rows]; ns = [r_['n_s'] for r_ in rows]
    vals = dict(Vol=v['Vol'], W0=v['W0'], g_s=v['gs'], grid=rows, As_ratio_range=[min(q), max(q)] if q else None, n_s_range=[min(ns), max(ns)] if ns else None,
                n_s_pull=(min(ns, key=lambda x: abs(x - ns0)) - ns0) / sns if ns else None, vol_needed_for_COBE=vol_need)
    note = (f'blow-up inflation at the solved Vol {v["Vol"]:.3g}: A_s/A_s,obs {min(q):.3g}-{max(q):.3g}, n_s {min(ns):.4f}-{max(ns):.4f} '
            f'({vals["n_s_pull"]:+.1f} sigma vs 0.9728), r ~ {rows[0]["r"]:.1e}; COBE would need Vol ~ {vol_need["Vol"]:.2g}' if q and vol_need else 'no slow-roll solution on the grid')
    return dict(status='PASS' if ok else 'FAIL', values=vals, note=note + ('' if ok else ' -> this vacuum cannot be the blow-up inflaton; inflation must sit on another sector (fibre needs a D^2 = 0 divisor: absent on the fold)'))

# ---------------------------------------------------------------- C2: reheating + moduli problem
def d_C2(ctx):
    v = _vac(ctx); m = v['m_vol']; G = m ** 3 / (4 * math.pi * MP ** 2); T = (90 / (math.pi ** 2 * 106.75)) ** 0.25 * math.sqrt(G * MP)
    ok = T > 5e-3 and v['m32'] > 3e4
    return dict(status='PASS' if ok else 'FAIL', values=dict(m_vol_GeV=m, m32_GeV=v['m32'], Gamma_GeV=G, T_decay_GeV=T),
                note=f'lightest modulus {m:.2g} GeV decays at T ~ {T:.2g} GeV (> 5 MeV: no cosmological moduli problem); m_3/2 {v["m32"]:.2g} GeV (> 30 TeV: no gravitino problem)')

# ---------------------------------------------------------------- A7: control of the expansion at the point
def d_A7(ctx):
    v = _vac(ctx); c = dict(inv_vol_23=v['Vol'] ** (-2 / 3), g_s=v['gs'], e3=math.exp(-2 * math.pi * v['tau_s']), tau_s=v['tau_s'])
    base = c['inv_vol_23'] < 0.1 and c['g_s'] < 0.3 and c['e3'] < 0.1
    st = ('EDGE' if c['tau_s'] < 3 else 'PASS') if base else 'FAIL'
    return dict(status=st, values=c, note=f'1/Vol^(2/3) {c["inv_vol_23"]:.1e}, g_s {c["g_s"]:.3f}, exp(-2 pi tau_s) {c["e3"]:.1e} all small; '
                f'tau_s = {c["tau_s"]:.2f}' + (' < 3: alpha\' and loop corrections on the small cycle are not parametrically small' if c['tau_s'] < 3 else ''))

# ---------------------------------------------------------------- E1: dark energy from the solved spectrum vs DESI
def d_E1(ctx):
    import regcache
    R = regcache.load(); v = _vac(ctx); H0 = 1.5e-42
    m_light = min(v['m_vol'], v['m32'])                                    # lightest modulus of the solved LVS spectrum (C2)
    tens = {}
    for k, e in R.items():
        if not k.startswith('DESI_w0wa_'): continue
        (w0, wa), (s0, sa) = e[0], e[1]; src = str(e[2]); rho = -0.55
        import re
        mm = re.search(r'rho (-?[0-9.]+)', src)
        if mm: rho = float(mm.group(1))
        C = np.array([[s0 ** 2, rho * s0 * sa], [rho * s0 * sa, sa ** 2]]); d = np.array([-1 - w0, 0 - wa]); chi2 = float(d @ np.linalg.solve(C, d))
        from scipy.stats import chi2 as X2, norm
        p = float(X2.sf(chi2, 2)); tens[k] = dict(chi2=round(chi2, 2), sigma=round(float(norm.isf(p / 2)), 2))
    worst = max(x['sigma'] for x in tens.values()) if tens else 0
    st = 'PASS' if worst < 2 else ('EDGE' if worst < 3 else 'DATA')
    return dict(status=st, values=dict(lightest_field_GeV=m_light, H0_GeV=H0, quintessence_possible=m_light < 10 * H0, w0=-1, wa=0, tension=tens),
                note=f'lightest solved modulus {m_light:.1e} GeV >> H0: no thawing modulus -> w = -1 (cosmological constant; an axion quintessence would need an extra 4-cycle with tau ~ 42, not in the solved spectrum); vs DESI DR2 combinations '
                     + ', '.join(f'{k[10:]} {x["sigma"]} sigma' for k, x in tens.items()) + ' (data tension reported, nothing refit)')

# ---------------------------------------------------------------- LENS track (labelled LENS; never PASS)
def d_L1(ctx):
    v = ((ctx.get('0.2') or {}).get('values') or {})
    layers = [v.get('n_candidates'), v.get('n_controlled'), v.get('n_in_window'), v.get('n_distinct_in_window'), 1]
    if any(not isinstance(x, (int, float)) or x <= 0 for x in layers):
        return dict(status='OPEN', values=dict(layers=layers), note='L1 waits for the 0.2 layer counts')
    lr = np.diff(np.log(np.array(layers, float)))
    cv = float(np.std(lr) / abs(np.mean(lr))) if np.mean(lr) else 9.0
    rng = np.random.default_rng(4271); tot = float(np.log(layers[-1]) - np.log(layers[0])); k = len(lr); null = []
    for _ in range(20000):
        cut = np.sort(rng.uniform(0, 1, k - 1)); parts = np.diff(np.concatenate([[0], cut, [1]])) * tot; null.append(np.std(parts) / abs(np.mean(parts)))
    p = float(np.mean(np.array(null) <= cv))
    return dict(status='LENS', values=dict(layers=layers, ratios=[float(x) for x in np.exp(lr)], cv=cv, p_null=p, funnel_constant=p < 0.05, backward_ratios=[float(x) for x in np.exp(-lr)]),
                note=f'search funnel {layers}: survival ratios ' + ', '.join(f'{x:.3g}' for x in np.exp(lr)) + f'; CV {cv:.2f}, p = {p:.2f} vs random cascades -> '
                     + ('constant-ratio funnel (vortex reading supported here)' if p < 0.05 else 'not a constant-ratio funnel (no support for the vortex reading in this cascade)'))

def d_L3(ctx):
    rng = np.random.default_rng(2593); ok = 0; n = 0; fuse = True
    for k in range(1, 17):
        P, M = 10 ** k - 1, 10 ** k + 1; fuse = fuse and (10 ** (2 * k) - 1 == P * M)
        for _ in range(125):
            a, b = int(rng.integers(0, P)), int(rng.integers(0, P))
            rp, rm = (a % P) * (b % P) % P, (a % M) * (b % M) % M
            x = (rp * M * pow(M, -1, P) + rm * P * pow(P, -1, M)) % (P * M); ok += (x == a * b); n += 1
    return dict(status='LENS', values=dict(exact=ok, trials=n, layer_fusion=fuse), note=f'+/- residue engines with the CRT gatherer: {ok}/{n} products exact; layer fusion (10^2k - 1) = (10^k - 1)(10^k + 1) for k = 1..16: {fuse} (known number theory; D2593 regression)')

def d_L4(ctx):
    import mpmath as mp
    with mp.workdps(40):
        chi = [0, 1, -1]
        Lf = lambda s: mp.dirichlet(s, chi)
        def cs(s):                                                         # Chowla-Selberg (the board's u1 route) at tau = rho
            x, y = mp.mpf(1) / 2, mp.sqrt(3) / 2
            head = 2 * mp.zeta(2 * s) * y ** s + 2 * mp.sqrt(mp.pi) * mp.gamma(s - mp.mpf(1) / 2) * mp.zeta(2 * s - 1) / mp.gamma(s) * y ** (1 - s)
            tail = mp.nsum(lambda n: n ** (s - mp.mpf(1) / 2) * mp.fsum(d ** (1 - 2 * s) for d in range(1, int(n) + 1) if int(n) % d == 0) * mp.besselk(s - mp.mpf(1) / 2, 2 * mp.pi * n * y) * mp.cos(2 * mp.pi * n * x), [1, 60])
            return head + 8 * mp.pi ** s * mp.sqrt(y) / mp.gamma(s) * tail
        ident = {}
        for s in (mp.mpf(3) / 2, mp.mpf(2), mp.mpf(5) / 2):
            lhs = cs(s); rhs = (mp.sqrt(3) / 2) ** s * 6 * mp.zeta(s) * Lf(s); ident[str(s)] = float(abs(lhs - rhs) / abs(rhs))
        e32 = float((mp.sqrt(3) / 2) ** 1.5 * 6 * mp.zeta(1.5) * Lf(1.5))
        Lam = lambda t: (3 / mp.pi) ** ((mp.mpf(1) / 2 + 1j * t + 1) / 2) * mp.gamma((mp.mpf(1) / 2 + 1j * t + 1) / 2) * Lf(mp.mpf(1) / 2 + 1j * t)
        ph = mp.arg(Lam(mp.mpf(5))); Z = lambda t: mp.re(Lam(t) * mp.exp(-1j * ph))
        zl, ts = [], [mp.mpf(i) / 20 for i in range(1, 600)]
        prev = Z(ts[0])
        for a, b in zip(ts, ts[1:]):
            cur = Z(b)
            if prev * cur < 0:
                r = mp.findroot(lambda s: Lf(s), mp.mpc(0.5, (a + b) / 2)); zl.append((float(mp.im(r)), float(abs(mp.re(r) - mp.mpf(1) / 2))))
            prev = cur
        zz = [(float(mp.im(mp.zetazero(n))), float(abs(mp.re(mp.zetazero(n)) - mp.mpf(1) / 2))) for n in range(1, 4)]
    off = max([d for _, d in zl + zz] or [1])
    return dict(status='LENS', values=dict(identity_rel_err=ident, E_rho_3_2=e32, zeros_L=zl, zeros_zeta=zz, max_offline=off),
                note=f'E(rho, s) = (sqrt3/2)^s 6 zeta(s) L(s, chi_-3): rel. error ' + ', '.join(f'{v_:.0e}' for v_ in ident.values()) + f' at s = 3/2, 2, 5/2 (E(rho, 3/2) = {e32:.11f}); '
                     f'{len(zz) + len(zl)} zeros of zeta x L for t < 30, all on Re s = 1/2 to {off:.0e} (known mathematics, FACT check; proves nothing about RH)')

# ---------------------------------------------------------------- B6: gauge couplings at the string scale
def d_B6(ctx):
    v = _vac(ctx); MZ = 91.1876; a3 = 0.1180; s2 = 0.23129; aem = 1 / 127.951
    inv = np.array([3 / 5 * (1 - s2) / aem, s2 / aem, 1 / a3])                 # GUT-normalised 1/alpha_1, 1/alpha_2, 1/alpha_3 at MZ
    bSM, bMS = np.array([41 / 10, -19 / 6, -7]), np.array([33 / 5, 1, -3])
    Ms, Mso = v['Ms'], max(v['m32'], MZ)
    def run(mu):
        if mu <= Mso: return inv - bSM / (2 * math.pi) * math.log(mu / MZ)
        return inv - bSM / (2 * math.pi) * math.log(Mso / MZ) - bMS / (2 * math.pi) * math.log(mu / Mso)
    a_ms = run(Ms); d23 = float(a_ms[1] - a_ms[2])
    mus = np.logspace(3, 19, 4000); d = np.array([run(m)[1] - run(m)[2] for m in mus]); i = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
    m23 = float(mus[i[0]]) if len(i) else None
    kY = float((a_ms[0] * 5 / 3) / a_ms[1])
    st = 'PASS' if abs(d23) <= 1 else ('EDGE' if abs(d23) <= 3 else 'FAIL')
    return dict(status=st, values=dict(M_s_GeV=Ms, M_soft_GeV=Mso, inv_alpha_at_Ms=[float(x) for x in a_ms], d23=d23, M_23_GeV=m23, k_Y_needed=kY),
                note=f'at M_s = {Ms:.2g} GeV (soft scale {Mso:.2g}): 1/alpha_(1,2,3) = ' + ', '.join(f'{x:.1f}' for x in a_ms) + f'; 1/alpha_2 - 1/alpha_3 = {d23:.2f}'
                     + (f' (alpha_2 = alpha_3 at {m23:.2g} GeV)' if m23 else '') + f'; hypercharge normalisation needed k_Y = {kY:.2f} (SU(5) value 5/3)')

# ---------------------------------------------------------------- B7: proton decay
def d_B7(ctx):
    b6 = (ctx.get('B6') or {}).get('values') or d_B6(ctx)['values']
    Mx = b6['M_s_GeV']; aX = 1 / float(np.mean(b6['inv_alpha_at_Ms'])); mp_ = 0.938272
    tau = Mx ** 4 / (aX ** 2 * mp_ ** 5) * 6.582e-25 / 3.156e7
    import proton_pd as _PP   # C430 RESCORE: U(1)_5 = 3B protection (U86) supersedes the generic dim-6 estimate
    _d = _PP.proton(M_s=Mx, m_soft=8.9e12*67393.6**-0.75, g_s=0.1065); _w = _PP.proton(M_s=Mx, m_soft=8.9e12*67393.6**-0.75, g_s=0.1065, lifted=True, any_match=True)
    td, tw = float(_d['tau_epi_yr']), float(_w['tau_epi_yr']); ok = td > 2.4e34
    return dict(status=('PASS' if tw > 2.4e34 else 'EDGE') if ok else 'FAIL', values=dict(M_X_GeV=Mx, alpha_X=aX, tau_p_yr=min(td, 1e300), tau_worst_yr=min(tw, 1e300), tau_dim6_unprotected_yr=tau, limit_yr=2.4e34),
                note=f'U(1)_5 = 3B protected: tau_p ~ {min(td,1e300):.1e} yr (worst case {min(tw,1e300):.1e}) vs Super-K 2.4e34 yr; unprotected dimension-6 at M_X = {Mx:.2g} GeV would be {tau:.1e} yr; dimension-5 suppressed by m_soft ~ m_3/2 (reported, not scored). '
                     'Caveat (not scored): the SM-like quiver has no X bosons and U(1)_B is a perturbative (Stueckelberg-massive) symmetry, so this generic M_s^-2 estimate is an upper bound on the rate')

# ---------------------------------------------------------------- C4: dark radiation from the volume modulus
def d_C4(ctx, nH=1, z=1.0):   # C430 RESCORE: at most 1 true Higgs pair (NHIGGS)
    r = 1 / (2 * nH * z ** 2); dN = 43 / 7 * r * (10.75 / 106.75) ** (1 / 3)
    z_need = math.sqrt(43 / 7 * (10.75 / 106.75) ** (1 / 3) / (0.3 * 2 * nH))
    st = 'PASS' if dN < 0.3 else ('EDGE' if dN < 0.6 else 'FAIL')
    return dict(status=st, values=dict(n_H=nH, z=z, ratio_axion_to_visible=r, dN_eff=dN, z_needed_for_0p3=z_need),
                note=f'volume-modulus decay: axions : Higgses = 1 : {2 * nH * z ** 2:g} -> Delta N_eff = {dN:.2f} (bound ~0.3); needs Giudice-Masiero z >= {z_need:.2f} with {nH} Higgs pairs')

# ---------------------------------------------------------------- A1: the quartic flat direction to sixth order (PREREG_C427_A1)
def d_A1(ctx):
    best = ((ctx.get('0.2') or {}).get('values') or {}).get('best')
    if not best: return dict(status='OPEN', values={}, note='waits for a solved vacuum (0.2)')
    import e2_vacuum as EV
    from r2sys.checkpoint import stage
    v = _vac(ctx); res = {}
    for o in (18, 24):
        def job(o=o):
            r = EV.higher_order_test(best, order=o, max_order=6, return_store=True)
            st, null, smax = r['_store'], np.array(r['_null']), r['_smax']
            roots = [complex(x) for x in (r.get('order4') or {}).get('roots', []) if x != 'inf']
            if len(null) != 2 or len(roots) < 3: return dict(n_flat=len(null), note='not the two-dimensional flat plane')
            tri = min(itertools.combinations(roots, 3), key=lambda c: max(abs(a - b) for a, b in itertools.combinations(c, 2)))
            c = np.array([1.0 + 0j, np.mean(tri)]); c = c / np.linalg.norm(c)
            Q = lambda k, c: (lambda vv: sum(w * np.prod([vv[i] for i in combo]) for combo, w in st.get(k, [])))(c @ null)
            g = lambda k: float(np.linalg.norm([(Q(k, c + 1e-6 * e) - Q(k, c - 1e-6 * e)) / 2e-6 for e in np.eye(2)]) / smax)
            return dict(n_flat=2, u=[str(x) for x in c], allowed={k: (r.get(f'order{k}') or {}).get('allowed_products') for k in (3, 4, 5, 6)},
                        grad_at_u={k: g(k) for k in (4, 5, 6)}, Q6_max=(r.get('order6') or {}).get('Q_max_rel'))
        res[o] = stage('C427_A1_flat', dict(F=best['F'], H=best['H'], order=o), job)
    if any('grad_at_u' not in r for r in res.values()): return dict(status='EDGE', values=res, note='flat plane not two-dimensional; A1 method does not apply')
    lift = [k for k in (4, 5, 6) if all(r['grad_at_u'][k] > 1e-6 for r in res.values())]
    if lift: return dict(status='PASS', values=res, note=f'the quartic triple-root direction is stabilised by the order-{lift[0]} superpotential at both series orders')
    m = v['m32']
    return dict(status='ESTIMATE', values=dict(res, m_flat_GeV=m), note=(
        f'odd orders forbidden by the characters; at the quartic triple-root direction u the gradients of Q4 and Q6 vanish '
        f'({res[18]["grad_at_u"][4]:.0e}, {res[18]["grad_at_u"][6]:.0e} at order 18; {res[24]["grad_at_u"][6]:.0e} at 24): u is F-flat in W through order 6; '
        f'its mass comes from supersymmetry breaking, m ~ m_3/2 = {m:.1e} GeV after uplift (ESTIMATE) - far above BBN and fifth-force bounds'))

# ---------------------------------------------------------------- A6: uplift to Minkowski / dS (PREREG_C427_A6)
def d_A6(ctx):
    from scipy.optimize import minimize
    v = _vac(ctx); W0, gs, a, A = v['W0'], v['gs'], 2 * math.pi, 1.0
    def V(x, d=0.0):
        lv, ts = x
        if ts <= 0.05 or lv > 40 or lv < 0: return 1e3
        Vol = math.exp(lv)
        return 8 * a * a * A * A * math.sqrt(ts) * math.exp(-2 * a * ts) / (3 * Vol) - 4 * a * A * W0 * ts * math.exp(-a * ts) / Vol ** 2 + 3 * XI_LEAD * W0 ** 2 / (4 * gs ** 1.5 * Vol ** 3) + d / Vol ** (4 / 3)
    opt = dict(xatol=1e-10, fatol=1e-34, maxiter=40000)
    r0 = minimize(V, [math.log(v['Vol']), v['tau_s']], method='Nelder-Mead', options=opt)
    def hess(x, d, h=1e-4):
        E = np.eye(2) * h; return np.linalg.eigvalsh(np.array([[(V(x + E[i] + E[j], d) - V(x + E[i] - E[j], d) - V(x - E[i] + E[j], d) + V(x - E[i] - E[j], d)) / (4 * h * h) for j in range(2)] for i in range(2)]))
    d0 = -r0.fun * math.exp(r0.x[0]) ** (4 / 3)
    def at(f):
        r = minimize(lambda x: V(x, f * d0), r0.x, method='Nelder-Mead', options=opt)
        ok = r.x[0] < 30 and all(e > 0 for e in hess(r.x, f * d0)); return r, ok   # Nelder-Mead success flag dropped (fatol below float precision)
    lo, hi = 0.0, 3.0
    for _ in range(60):                                                    # largest uplift that keeps a local minimum
        mid = (lo + hi) / 2; (lo, hi) = (mid, hi) if at(mid)[1] else (lo, mid)
    fmax = lo; a_, b_ = 0.0, fmax
    for _ in range(60):                                                    # Minkowski: V_min = 0
        mid = (a_ + b_) / 2; r, ok = at(mid); (a_, b_) = (mid, b_) if r.fun < 0 else (a_, mid)
    rM, okM = at(a_); eig = hess(rM.x, a_ * d0); rX, _ = at(fmax * 0.999)
    vals = dict(AdS=dict(Vol=math.exp(r0.x[0]), tau_s=r0.x[1], V=r0.fun), Minkowski=dict(uplift_factor=a_, Vol=math.exp(rM.x[0]), tau_s=rM.x[1], V=rM.fun, hessian=[float(e) for e in eig]),
                max_dS=dict(uplift_factor=fmax, V_over_AdS_depth=rX.fun / abs(r0.fun)), label='two-field truncation')
    ok = okM and rM.fun > -1e-3 * abs(r0.fun) and all(e > 0 for e in eig)
    return dict(status='PASS' if ok else 'FAIL', values=vals,
                note=f'LVS AdS minimum (Vol {math.exp(r0.x[0]):.3g}, tau_s {r0.x[1]:.2f}) uplifted by an anti-D3 term: Minkowski at {a_:.2f} x the AdS depth with Vol {math.exp(rM.x[0]):.3g}, '
                     f'Hessian eigenvalues positive ({eig[0]:.1e}, {eig[1]:.1e}); metastable dS up to V = {rX.fun / abs(r0.fun):.2f} x the AdS depth before the runaway (two-field truncation)')

# ---------------------------------------------------------------- A2: twisted (non-polynomial) moduli; A3: glue integrality (PREREG_C427_A2_A3)
H21_LEAD = 49
def d_A2(ctx):
    import e2_vacuum as EV
    from fractions import Fraction as Fr
    bl = EV.blocks(); qs = [q for b in bl for q in b.q]; tot = ev = 0
    for Ks in itertools.product(*[b.basis for b in bl]):
        K = [k for blk in Ks for k in blk]
        if sum(Fr(k) * q for k, q in zip(K, qs)) == 1: tot += 1; ev += (K[EV.SIGVAR] % 2 == 0)
    tw = H21_LEAD - tot
    return dict(status='PASS' if tw == 0 else 'EDGE', values=dict(h21=H21_LEAD, polynomial=tot, polynomial_sigma_even=ev, polynomial_sigma_odd=tot - ev, non_polynomial=tw),
                note=f'h21 = {H21_LEAD}: {tot} polynomial moduli ({ev} sigma-even, all in the period series) + {tw} non-polynomial (twisted-sector) moduli; '
                     'their O7 parity and masses need the twisted-sector periods (Vafa LG-orbifold sectors) - not yet computed')

def d_A3(ctx):
    best = ((ctx.get('0.2') or {}).get('values') or {}).get('best')
    if not best: return dict(status='OPEN', values={}, note='waits for a solved flux (0.2)')
    import e2_vacuum as EV, p1_lattice
    Ls = np.array(EV.sym_lattice()['Ls'], dtype=object); Q = p1_lattice.get()['Q']; out = {}
    for nm in ('F', 'H'):
        pr = [int(x) for x in np.array(best[nm], dtype=object).dot(Ls).dot(Q)]
        g = 0
        for x in pr: g = math.gcd(g, x // 30) if x % 30 == 0 else -1
        out[nm] = dict(integral_on_88=all(x % 30 == 0 for x in pr), gcd=g)
    ok6 = all(o['integral_on_88'] and o['gcd'] > 0 and o['gcd'] % 6 == 0 for o in out.values())
    return dict(status='PASS' if ok6 else 'EDGE', values=out,
                note='flux pairings integral on the 88 untwisted cycles; ' + ('divisible by 6: integral on any exponent-6 glue' if ok6 else
                     f'gcd {out["F"]["gcd"]} / {out["H"]["gcd"]} (not divisible by 6): integrality on the full rank-100 H3 depends on the glue vectors, which need the 12 twisted cycles (A2)'))

# ---------------------------------------------------------------- A5: D3/D7 tadpole, Freed-Witten, K-theory on the lead
def d_A5(ctx):
    L = ctx.get('board') or {}
    keys = ['U82:vac_budget', 'U26:FW', 'U27:FW_visible', 'U27:D7_tadpole']
    got = {k: L.get(k) for k in keys}
    if not any(got.values()): return dict(status='OPEN', values=got, note='waits for the board spin (E3)')
    bad = [k for k, x in got.items() if x == 'OUT']; edge = [k for k, x in got.items() if x in ('EDGE', None)]
    st = 'FAIL' if bad else ('EDGE' if edge else 'EDGE')
    return dict(status=st, values=dict(lights=got, k_theory='no spin sigma-invariant divisor on the fold (C63) -> no Sp(1) D7 probes; the D3-probe (O3) parity '
                                       'needs the O3 count (N_O3 not counted) -> K-theory not decided'),
                note='D3 tadpole budget ' + str(got['U82:vac_budget']) + ', Freed-Witten ' + str(got['U26:FW']) + '/' + str(got['U27:FW_visible']) + ', D7 tadpole ' + str(got['U27:D7_tadpole'])
                     + '; K-theory: no Sp(1) D7 probes exist (no spin invariant divisor), the D3-probe test needs the O3-plane count - EDGE until counted')

# ---------------------------------------------------------------- L5, L6: lens items that need data (Danny's yes for downloads)
def d_L5(ctx):
    return dict(status='OPEN', values={}, note='LENS stepped growth (H-D2590): needs a structure-count-per-epoch table (data download - waits for Danny)')
def d_L6(ctx):
    return dict(status='OPEN', values={}, note='LENS element vortex (H-D2591): needs an r-process abundance table (data download - waits for Danny)')

# ---------------------------------------------------------------- B3: leptons from 3-7 states (PREREG_C427_B3)
def d_B3(ctx):
    import dimer as D
    arrows, _, _, _ = D.dp3(); rank = {0: 1, 1: 1, 2: 1, 3: 2, 4: 1, 5: 3}
    net = {v: sum(rank[a[1]] for a in arrows if a[2] == v) - sum(rank[a[2]] for a in arrows if a[1] == v) for v in rank}
    d7_colour = -net[5]                                                    # 3-7 states needed at the SU(3) node (sign: + = out of node 5)
    nQ = sum(1 for a in arrows if a[1] == 3 and a[2] == 5) * rank[5]; nH = sum(1 for a in arrows if a[1] in (0, 1, 2, 4) and a[2] == 3)
    allowed_L = [n for n in range(0, 7) if (nQ + nH + n) % 2 == 0]
    loop = 'H_i (i -> 3), L (3 -> D7), e (D7 -> i): closes for every Higgs node i'
    ok = 3 in allowed_L
    return dict(status='EDGE' if ok else 'FAIL', values=dict(net_chirality=net, d7_colour_states=d7_colour, doublets_from_D3=nQ + nH, allowed_lepton_doublets=allowed_L, yukawa_loop=loop),
                note=f'D3 fields alone: net chirality ' + ', '.join(f'{k}:{v:+d}' for k, v in net.items()) + f'; SU(3) anomaly needs {abs(d7_colour)} coloured 3-7 states; '
                     f'Witten SU(2): {nQ} quark + {nH} Higgs doublets = {nQ + nH} -> lepton-type doublets allowed {allowed_L}: ' + ('3 allowed' if ok else '3 lepton doublets need one more doublet (a 4th Higgs or a vector-like doublet from D7)')
                     + f'; renormalisable lepton Yukawa {loop}; the lepton masses need the D7 embedding (intersections, worldvolume flux) - not yet derived')

# ---------------------------------------------------------------- E2: lithium-7 (PREREG_C427_E2_B4_C3)
def d_E2(ctx):
    import regcache
    R = regcache.load(); eta = R['eta_B'][0]
    dN = ((ctx.get('C4') or {}).get('values') or d_C4(ctx)['values'])['dN_eff']
    li = 5.5e-10 * (eta / 6.16e-10) ** 2.12 * ((3.044 + dN) / 3.044) ** (-0.28)
    obs, so = R['Li7_H'][0], R['Li7_H'][1]; z1 = (li - obs) / math.hypot(so, 0.12 * li)
    dif, sd = R['Li7_H_diffusion'][0], R['Li7_H_diffusion'][1]; z2 = math.log10(li / dif) / math.hypot(sd, math.log10(1.12))
    st = 'PASS' if min(abs(z1), abs(z2)) <= 2 else ('EDGE' if abs(z2) <= 3 else 'FAIL')
    return dict(status=st, values=dict(Li7_H_pred=li, dN_eff=dN, z_spite=z1, z_diffusion=z2),
                note=f'standard BBN with Delta N_eff {dN:.2f}: Li7/H = {li:.2e} vs Spite plateau {obs:.1e} ({z1:+.1f} sigma) and diffusion-corrected {dif:.2e} ({z2:+.1f} sigma); '
                     'no late decay at BBN (lightest modulus gone at ~1e6 GeV): the lithium problem stands unless stellar depletion')

# ---------------------------------------------------------------- B4: neutrinos via an E3 Majorana mass (ESTIMATE)
def d_B4(ctx):
    v = _vac(ctx); Ms = v['Ms']; MR = Ms * math.exp(-2 * math.pi * v['tau_s']); vu = 174.0
    y3 = math.sqrt(0.05e-9 * MR) / vu
    y1_max = math.sqrt(7.3e-7 * 1e-9 * MR) / vu                            # m_nu1 <= 7.3e-7 eV (C155)
    nat = 1e-3 <= y3 <= 1
    return dict(status='ESTIMATE', values=dict(M_s=Ms, M_R=MR, y_nu3_needed=y3, y_nu1_max_from_mnu1=y1_max, natural=nat),
                note=f'E3 Majorana mass on the small cycle M_R = M_s e^(-2 pi tau_s) = {MR:.1e} GeV; m_nu3 = 0.05 eV needs y_nu3 = {y3:.3f} ('
                     + ('natural' if nat else 'unnatural') + f'); m_nu1 <= 7.3e-7 eV caps y_nu1 at {y1_max:.1e}; theta12 and the PMNS pattern need the D7 Yukawas (B3)')

# ---------------------------------------------------------------- C3: matter asymmetry (Affleck-Dine along L H_u)
def d_C3(ctx):
    b4 = (ctx.get('B4') or {}).get('values') or d_B4(ctx)['values']
    ok_y = b4['y_nu1_max_from_mnu1'] > 0.26
    return dict(status='OPEN', values=dict(y_nu1_needed=0.26, y_nu1_max_seesaw=b4['y_nu1_max_from_mnu1'], seesaw_compatible=ok_y, reheating='needs the inflaton (C1: none at this vacuum)'),
                note=f'Affleck-Dine along L H_u needs y_nu1 > 0.26 with m_nu1 <= 7.3e-7 eV; the E3 seesaw allows y_nu1 <= {b4["y_nu1_max_from_mnu1"]:.1e} -> '
                     + ('compatible' if ok_y else 'INCOMPATIBLE (the AD route via L H_u fails with this seesaw)') + '; the reheating temperature waits for an inflaton sector (C1)')

# ---------------------------------------------------------------- B8: hidden-sector EFT validity (PREREG_C427_B5_B8)
def _vol_lvs(W0, gs):
    ts = tau_s(gs); return 3 * W0 * math.sqrt(ts) / (4 * 2 * math.pi) * math.exp(2 * math.pi * ts)
def d_B8(ctx):
    import scales
    from scipy.optimize import brentq
    v = _vac(ctx); W0, Vol, gs = v['W0'], v['Vol'], v['gs']
    lam = lambda V_: MP * (W0 / V_ ** 2) ** (1 / 3); mG = lambda V_: 3.4 * 1.9 * lam(V_)
    Ms = scales.MS(Vol, gs); st = 'PASS' if mG(Vol) < Ms else ('EDGE' if lam(Vol) < Ms else 'FAIL')
    Vneed = brentq(lambda lv: math.log(mG(10 ** lv) / scales.MS(10 ** lv, gs)), 2, 12); Vneed = 10 ** Vneed
    gs_need = brentq(lambda g: math.log(_vol_lvs(W0, g) / Vneed), 0.02, 0.5)
    c1 = ((ctx.get('C1') or {}).get('values') or {}).get('vol_needed_for_COBE') or {}
    return dict(status=st, values=dict(Lambda_hid=lam(Vol), m_glueball=mG(Vol), M_s=Ms, Vol_needed=Vneed, g_s_needed_same_W0=gs_need, C1_vol_needed=c1.get('Vol')),
                note=f'hidden condensate {lam(Vol):.1e} GeV, glueball {mG(Vol):.1e} GeV vs M_s {Ms:.1e} GeV -> ' + ('EFT valid' if st == 'PASS' else 'above the string scale')
                     + f'; valid for Vol >= {Vneed:.1e} (g_s ~ {gs_need:.3f} at the same W0). The blow-up inflaton (C1) also needs Vol ~ 1e6: two sectors point to a '
                     'larger volume than the board band (1.6e4-1e5)')

# ---------------------------------------------------------------- B5: strong CP / QCD axion (ESTIMATE)
def d_B5(ctx):
    v = _vac(ctx); tb = v['Vol'] ** (2 / 3); out = {}
    for nm, f, S in (('bulk', MP / (math.sqrt(4 * math.pi) * tb), 2 * math.pi * tb), ('local', v['Ms'] / math.sqrt(4 * math.pi), 2 * math.pi * v['tau_s'])):
        q = (S - 4 * math.log(v['Ms'] / 0.2) > -math.log(1e-10))           # e^-S M_s^4 < 1e-10 Lambda_QCD^4
        th = min(1.0, (f / 9e11) ** (-1.165 / 2)); out[nm] = dict(f_a=f, quality_ok=bool(q), theta_needed=th, log10_suppression=-S / math.log(10))
    return dict(status='ESTIMATE', values=out, note='QCD axion candidates: ' + '; '.join(f'{k} f_a {x["f_a"]:.1e} GeV, PQ quality ' + ('ok' if x['quality_ok'] else 'SPOILED')
                + f', relic needs theta ~ {x["theta_needed"]:.1e}' for k, x in out.items()) + ' (which axion couples to QCD needs the D7/D3 placement)')

# ---------------------------------------------------------------- D1-D5: dark sector (PREREG_C427_D)
def _board(ctx, prefixes):
    L = ctx.get('board') or {}
    return {k: v for k, v in L.items() if any(k.startswith(p) for p in prefixes)}
_RANK = {'OUT': 3, 'FAIL': 3, 'EDGE': 2, 'IN': 1, None: 0}
def _worst(d): return max(d.values(), key=lambda x: _RANK.get(x, 0)) if d else None
def d_D1(ctx):
    lt = _board(ctx, ('U48:', 'U57:'))
    allin = bool(lt) and all(v == 'IN' for v in lt.values())
    return dict(status='PASS' if allin else 'OPEN', values=dict(lights=lt),
                note='r = v_D/v: both dP3 points share the soft scale, so r is set by the dark-side electroweak tuning (as unsolved as v itself); '
                     f'board dark lights: {sum(v == "IN" for v in lt.values())} IN / {sum(v == "EDGE" for v in lt.values())} EDGE / {sum(v == "OUT" for v in lt.values())} OUT')
def d_D2(ctx):
    import regcache
    R = regcache.load(); P = R['S8_Planck']; out = {}
    for k in ('S8_DESY6', 'S8_KiDSLegacy'):
        if k in R: out[k] = round((P[0] - R[k][0]) / math.hypot(P[1], R[k][1]), 2)
    need = 1 - R['S8_DESY6'][0] / P[0]; lt = (ctx.get('board') or {}).get('U48:lensing_S8_DES')
    st = {'IN': 'PASS', 'EDGE': 'EDGE', 'OUT': 'FAIL'}.get(lt, 'OPEN')
    return dict(status=st, values=dict(LCDM_tension_sigma=out, suppression_needed=need, board_light=lt),
                note=f'Planck LCDM vs ' + ', '.join(f'{k[3:]} {v} sigma' for k, v in out.items()) + f'; DES Y6 needs a {100 * need:.1f} % suppression of S8; '
                     f'the dark-wall model (toy S8 formula, U48) reads {lt} - a dark-acoustic transfer function would replace the toy')
def d_D3(ctx):
    lt = _board(ctx, ('U57:',)); w = _worst(lt)
    return dict(status={'IN': 'PASS', 'EDGE': 'EDGE', 'OUT': 'FAIL'}.get(w, 'OPEN'), values=dict(lights=lt, dials='dD_e, dD_a, dD_p, dD_h, knob_mgD, xi_D (dark-atom parameters, not derived)'),
                note='small scales (dark atoms: cores, clusters, plasma): ' + ', '.join(f'{k[4:]} {v}' for k, v in lt.items()) + '; controlled by the dark-atom dials, none derived yet')
def d_D4(ctx):
    b8 = (ctx.get('B8') or {}).get('values') or d_B8(ctx)['values']
    ok = b8['Lambda_hid'] < b8['M_s']
    return dict(status='PASS' if ok else 'FAIL', values=b8, note=f'hidden condensate {b8["Lambda_hid"]:.1e} GeV vs M_s {b8["M_s"]:.1e} GeV (B8): ' + ('below' if ok else 'above') + ' the string scale')
def d_D5(ctx):
    lt = _board(ctx, ('U58:', 'U59:', 'U62:', 'U63:'))
    return dict(status='DATA' if lt else 'OPEN', values=dict(lights=lt),
                note='with the derived w = -1 (static thread) the rolling-field lights (' + ', '.join(f'{k} {v}' for k, v in lt.items()) + ') measure the same DESI-type data tension as E1')

# ---------------------------------------------------------------- A4: Lambda; A5b: O3-plane candidates (PREREG_C427_A4_A5b)
def d_A4(ctx):
    v06 = (ctx.get('0.6') or {}).get('values') or {}
    return dict(status='ESTIMATE', values=v06, note='the 0.2 search is local (series radius around the symmetric point): its counts cannot calibrate the Ashok-Douglas density over the '
                f'whole moduli space; Lambda stays the 0.6 estimate (log10 N_vac {v06.get("log10_N_vac", "n/a")})')

WEIGHTS_LEAD = (7, 2, 12, 6, 3)                                         # 30 x the LG charges; O7: y3 -> -y3 (index 2)
def d_A5b(ctx):
    from fractions import Fraction as Fr
    w = WEIGHTS_LEAD; M = 2 * 30 * 12
    mons = [(4, 1, 0, 0, 0), (0, 15, 0, 0, 0), (0, 0, 2, 1, 0), (0, 0, 0, 5, 0), (0, 0, 0, 0, 10)]   # P1 = y1^4 y2 + y2^15 + y3^2 y4 + y4^5 + y5^10
    cands = []
    for mask in range(1, 32):
        S = [i for i in range(5) if mask >> i & 1]
        if 2 not in S: continue
        ok = any(Fr(12 * k, M).denominator == 2 and all(Fr(w[i] * k, M).denominator == 1 for i in S if i != 2) for k in range(M))
        if not ok: continue
        on = all(any(m[j] > 0 for j in range(5) if j not in S) for m in mons)  # every monomial vanishes when the coordinates outside S are 0
        if on and len(S) == 1: cands.append(dict(nonzero=['y%d' % (i + 1) for i in S], isotropy=f'Z_{w[2]} (ambient orbifold point)'))
        elif on: cands.append(dict(nonzero=['y%d' % (i + 1) for i in S], note='positive-dimensional fixed locus'))
    iso = [c for c in cands if 'isotropy' in c]
    return dict(status='PASS' if not cands else 'EDGE', values=dict(candidates=cands),
                note=f'fixed points of y3 -> -y3 off the O7: {len(iso)} isolated candidate(s) ' + ', '.join(str(c['nonzero']) + ' at a ' + c['isotropy'] for c in iso)
                     + '; whether it is an O3 plane after the resolution (h11 large) decides the D3-probe K-theory test - EDGE until resolved')

# ---------------------------------------------------------------- H1: pulls and chi^2 of the Gaussian lights (PREREG_C427_H1)
def d_H1(ctx):
    import subprocess
    v = _vac(ctx)
    p_ = subprocess.run([sys.executable, os.path.join(WH, 'h1_pulls.py'), repr(v['W0']), repr(v['gs']), json.dumps(ctx.get('_over') or {})], capture_output=True, text=True, timeout=3000)
    line = [l for l in p_.stdout.splitlines() if l.startswith('H1JSON')]
    if not line: return dict(status='FAIL', values=dict(stderr=p_.stderr[-600:]), note='H1 helper failed')
    J = json.loads(line[-1][6:]); rec = [tuple(x) for x in J['pulls']]; r = dict(L=range(J['n_lights']))
    from scipy.stats import chi2 as X2
    zs = [z for _, z in rec if z == z]; c2 = float(sum(z * z for z in zs)); dof = len(zs); p = float(X2.sf(c2, dof)) if dof else None
    top = sorted(rec, key=lambda x: -abs(x[1]))[:3]
    st = 'OPEN' if not dof else ('PASS' if p > 0.05 else ('EDGE' if p > 0.003 else 'FAIL'))
    return dict(status=st, values=dict(pulls=rec, chi2=c2, dof=dof, p=p, n_lights=len(r['L']), threshold_lights=len(r['L']) - dof),
                note=f'{dof} Gaussian-pull lights at the solved vacuum: chi^2 = {c2:.1f} for {dof} dof (p = {p:.2g}); largest |z|: ' + ', '.join(f'{f} {z:+.1f}' for f, z in top)
                     + f'; without the largest: chi^2 = {c2 - top[0][1] ** 2:.1f} for {dof - 1} dof (p = {X2.sf(c2 - top[0][1] ** 2, dof - 1):.2g}); the other {len(r["L"]) - dof} lights are threshold tests, not pulls' if dof else 'no pull lights recorded')

# ---------------------------------------------------------------- V1: the volume tension probe (PREREG_C427_V1)
def d_V1(ctx):
    import ufe_engine as UE, field as FD
    v = _vac(ctx); W0 = v['W0']; rows = []
    for gs in (v['gs'], 0.10, 0.095, 0.09, 0.086, 0.08, 0.075, 0.07):
        c = {'0.2': {'values': {'best': {'W0': W0, 'g_s': gs}}}}
        b = UE.board_score(W0, gs); c1 = d_C1(c)['values']; b8 = d_B8(c)['values']
        rows.append(dict(g_s=gs, Vol=_vac(c)['Vol'], IN=b['IN'], EDGE=b['EDGE'], OUT=b['OUT'], As_ratio=c1['As_ratio_range'], n_s=c1['n_s_range'], mG_over_Ms=b8['m_glueball'] / b8['M_s']))
    base = rows[0]['IN']; cobe = [r_ for r_ in rows if r_['As_ratio'] and min(abs(math.log(x)) for x in r_['As_ratio']) <= math.log(3)]
    worth = any(r_['IN'] >= max(base, 108) for r_ in cobe)
    cwd = os.getcwd(); os.chdir(UE.ROOT)
    try:
        L0 = FD.spin_field(UE.LEAD_CAND, quiet=True, over={'W0': W0, 'g_s': v['gs'], 'W0_from': 'flux'})['L']
        gc = cobe[0]['g_s'] if cobe else 0.086
        L1 = FD.spin_field(UE.LEAD_CAND, quiet=True, over={'W0': W0, 'g_s': gc, 'W0_from': 'flux'})['L']
    finally: os.chdir(cwd)
    flips = {k: (L0[k], L1.get(k)) for k in L0 if L0[k] != L1.get(k)}
    return dict(status='PASS' if worth else 'EDGE', values=dict(curve=rows, cobe_points=[r_['g_s'] for r_ in cobe], flips_at_cobe=flips),
                note=(f'probe at W0 {W0:.3g}: COBE (A_s within x3) needs g_s ~ ' + ', '.join(f'{r_["g_s"]:g}' for r_ in cobe) + f' (Vol ~ {cobe[0]["Vol"]:.1e})' if cobe else 'no COBE point in the probe')
                     + f'; board IN there {cobe[0]["IN"] if cobe else "-"} vs {base} at the solved vacuum; flips: ' + ', '.join(f'{k} {a}->{b}' for k, (a, b) in flips.items())
                     + '; n_s stays 0.960-0.965 (blow-up inflation fixes n_s ~ 1 - 2/N) and the hidden glueball stays above M_s -> '
                     + ('a second window is worth a PC search' if worth else 'trade-off: BBN / N_eff / hypercharge prefer the small volume, COBE the large one'))

# ---------------------------------------------------------------- C1s: SERAPIS inflaton (the lead's branch) at the solved volume (PREREG_C427_C1s)
def _serapis(Vol):
    import ufe_engine as UE, field as FD
    C = 72 / (4 * (2 * math.pi) ** 3 * Vol); cwd = os.getcwd(); os.chdir(UE.ROOT)
    try: terms, pY, pD = FD.WH._board()['_u4_raw'](C, 0.0)
    finally: os.chdir(cwd)
    return {t: dict(value=o, pull=p, kind=k) for t, k, o, p in terms}
def d_C1s(ctx):
    v = _vac(ctx); t = _serapis(v['Vol'])
    ns, r, run = t['n_s'], t.get('r'), t.get('running')
    win = []
    for V in np.logspace(4, 5.5, 31):
        try:
            if abs(_serapis(float(V))['n_s']['pull']) <= 2: win.append(float(V))
        except (ValueError, ZeroDivisionError, KeyError): pass
    rok = (r['pull'] == 1.0) if r and r['kind'] != 'gauss' else True
    st = 'PASS' if abs(ns['pull']) <= 2 and rok and (not run or abs(run['pull']) <= 2) else ('EDGE' if abs(ns['pull']) <= 3 else 'FAIL')
    return dict(status=st, values=dict(Vol=v['Vol'], n_s=ns, r=r, running=run, vol_window=[min(win), max(win)] if win else None),
                note=f'SERAPIS at Vol {v["Vol"]:.3g}: n_s {ns["value"]:.4f} ({ns["pull"]:+.1f} sigma), r {r["value"]:.2e}, running {run["value"]:+.4f} ({run["pull"]:+.1f} sigma); '
                     + (f'n_s within 2 sigma for Vol {min(win):.2g}-{max(win):.2g}' if win else 'no Vol window'))

# ---------------------------------------------------------------- CM: CubeMind research inbox (Danny 3 Dec: "give it to cubemind to research ... wire it in")
CM_ITEMS = ['D2', 'B3', 'A2', 'A5b', 'B8', 'H1', 'B2']                  # UFE_DEEP_RESEARCH_TASK.md, in order
def cm_home():
    return os.environ.get('CUBEMIND_HOME') or os.path.join(os.path.expanduser('~'), 'CubeMind_janus')
def cm_node():
    """the CubeMind node that is actually running: the candidate whose node1.log was written most recently"""
    home = os.path.expanduser('~'); c = [os.environ.get('CUBEMIND_NODE') or '', os.path.join(home, 'Desktop', 'Neural Net', 'node1'), os.path.join(cm_home(), 'node1')]
    c = [x for x in c if x and os.path.isdir(os.path.join(x, 'node1_data'))]
    return max(c, key=lambda x: os.path.getmtime(os.path.join(x, 'node1_data', 'node1.log')) if os.path.exists(os.path.join(x, 'node1_data', 'node1.log')) else 0) if c else os.path.join(cm_home(), 'node1')
def d_CM(ctx):
    """reads CubeMind's research proposals (node1_data/workbench/ufe_<id>.md). A proposal is only read and listed here: it becomes an
    engine stage after Danny marks it APPROVED (a line 'APPROVED' in the file) and Claude locks and wires it - nothing runs automatically."""
    import glob, re
    wb = os.path.join(cm_node(), 'node1_data', 'workbench'); props = {}
    files = sorted(set(glob.glob(os.path.join(wb, 'ufe_*.md')) + glob.glob(os.path.join(wb, '**', 'ufe_*.md'), recursive=True)))
    for d_ in glob.glob(os.path.join(wb, '*research_task*')):                # the programmer files each instruction in its own folder (PLAN.md)
        pl = os.path.join(d_, 'PLAN.md')
        if os.path.exists(pl): files.append(pl)
    for fn in files:
        if os.path.basename(fn) == 'PLAN.md':
            m_ = re.search(r'ufe_([A-Za-z0-9]+)\.md', open(fn, encoding='utf-8', errors='replace').read(400)); iid = m_.group(1) if m_ else os.path.basename(os.path.dirname(fn))[:30]
        else: iid = os.path.basename(fn)[4:-3]
        try: txt = open(fn, encoding='utf-8', errors='replace').read()
        except OSError: continue
        props[iid] = dict(file=fn, approved=bool(re.search(r'^\s*APPROVED\b', txt, re.M)), sources=len(re.findall(r'\b\d{4}\.\d{4,5}\b', txt)),
                          bytes=len(txt), title=(txt.strip().splitlines() or [''])[0][:120])
    have = [i for i in CM_ITEMS if any(k.lower().startswith(i.lower()) for k in props)]
    task = os.path.exists(os.path.join(cm_home(), 'UFE_DEEP_RESEARCH_TASK.md'))
    pres = os.path.join(wb, 'presentation'); pfiles = sorted(os.listdir(pres)) if os.path.isdir(pres) else []
    want = dict(paper=any(f.lower().startswith(('ufe_paper', 'paper')) for f in pfiles), summary=any('summary' in f.lower() for f in pfiles),
                graphs=sum(f.lower().endswith(('.png', '.svg')) for f in pfiles), slides=any('slide' in f.lower() for f in pfiles))
    st = 'OPEN' if len(have) < len(CM_ITEMS) else 'PASS'
    return dict(status=st, values=dict(cubemind_home=cm_home(), cubemind_node=cm_node(), task_filed=task, proposals=props, covered=have, waiting=[i for i in CM_ITEMS if i not in have],
                                       approved=[k for k, p in props.items() if p['approved']], presentation=dict(want, files=pfiles[:40])),
                note=(f'CubeMind research: {len(props)} proposal(s) in the workbench, items covered {have or "none"}, waiting {[i for i in CM_ITEMS if i not in have]}; '
                      f'approved for wiring: {[k for k, p in props.items() if p["approved"]] or "none"}; presentation: paper {want["paper"]}, summary {want["summary"]}, graphs {want["graphs"]}, slides {want["slides"]}' if task else 'CubeMind task file not found (UFE_DEEP_RESEARCH_TASK.md)'))

# ---------------------------------------------------------------- C428 gaps batch 1 (PREREG_C428_GAPS1)
def d_A5c(ctx):
    from fractions import Fraction as Fr
    from scipy.spatial import ConvexHull
    w = (WEIGHTS_LEAD[0], WEIGHTS_LEAD[1], WEIGHTS_LEAD[4]); n = WEIGHTS_LEAD[2]       # local C^3/Z12 at (0,0,1,0,0): coordinates y1, y2, y5
    pts = [(Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(0), Fr(1))] + [p for p in (tuple(Fr(k * x, n) % 1 for x in w) for k in range(1, n)) if sum(p) == 1]
    X = np.array([[float(c) for c in p] for p in pts]); v = np.array(w) / (2 * n); rng = np.random.default_rng(428); seen = {}
    for trial in range(400):
        h = np.sum(X[:, :2] ** 2, 1) if trial == 0 else rng.random(len(pts))
        hull = ConvexHull(np.c_[X[:, :2], h]); simp = [tuple(sorted(s_)) for s_, eq in zip(hull.simplices, hull.equations) if eq[2] < -1e-12]
        if len(simp) != n or any(abs(abs(np.linalg.det(X[list(s_)])) - 1 / n) > 1e-9 for s_ in simp): continue
        key = tuple(sorted(simp))
        if key in seen: continue
        seen[key] = sum(all(abs((x % 1) - 0.5) < 1e-9 for x in np.linalg.inv(X[list(s_)]).T @ v) for s_ in simp)
    counts = sorted(set(seen.values()))
    return dict(status='EDGE', values=dict(junior_points=len(pts) - 3, triangulations=len(seen), n_O3=counts, d3_charge_shift=[c / 4 for c in counts]),
                note=f'Z12 point resolved (C^3/Z12 weights {w}, {len(pts) - 3} junior points, {len(seen)} fine triangulation(s) found): the involution leaves {counts} isolated fixed points '
                     f'-> {counts} O3-planes, D3 charge shift {[c / 4 for c in counts]}; the board tadpole room assumes none - global O3/O7 bookkeeping and the K-theory probe parity next')

def d_C3b(ctx):
    import ufe_engine as UE, field as FD
    v = _vac(ctx); cwd = os.getcwd(); os.chdir(UE.ROOT)
    try:
        _ov = dict(ctx.get('_over') or {}); g, dd, der, src, where, Fm = FD.wire(UE.LEAD_CAND, over=dict(_ov, W0=v['W0'], g_s=v['gs'], W0_from='flux'))   # C430 REF2 N3: same over as the board
    finally: os.chdir(cwd)
    T, mphi = {**dd, **der}.get('T_rh'), {**dd, **der}.get('m_inflaton')
    _bd = {**dd, **der}
    M1 = ((ctx.get('B4') or {}).get('values') or d_B4(ctx)['values'])['M_R']; vu = 174.0
    eps = 3 * M1 * 0.05e-9 / (8 * math.pi * vu ** 2)   # C430 REF2 N3: SUSY DI, as the board rail
    thermal = bool(T and T >= max(M1, 1e9))
    nonth = bool(mphi and mphi > 2 * M1)
    eta = 7.04 * (8 / 23) * 1.5 * (T / mphi) * eps if (T and mphi and nonth) else 0.0
    if _bd.get('lepto_eta_max') is not None: eta = _bd['lepto_eta_max']   # board rail (incl. modulus dilution) when it is on
    elif eta and _bd.get('T_d_moduli'): eta = eta / (1 + (_ov.get('lepto_phi0') if _ov.get('lepto_phi0') is not None else 1.0) ** 2 * T / (6 * _bd['T_d_moduli']))   # same dilution
    st = 'PASS' if thermal or eta >= 6.1e-10 else ('EDGE' if eta >= 6.1e-10 / 3 else 'FAIL')
    return dict(status=st, values=dict(T_rh=T, m_inflaton=mphi, M1=M1, eps_max=eps, thermal_ok=thermal, nonthermal_kinematic=nonth, eta_B_max=eta),
                note=f'SERAPIS reheating T_rh {T:.1e} GeV vs M1 = {M1:.1e} GeV: thermal leptogenesis ' + ('works' if thermal else 'closed (T_rh < M1)')
                     + f'; inflaton ({mphi:.1e} GeV) -> N N open: eta_B <= {eta:.1e} at BR = 1 with the Davidson-Ibarra maximum eps {eps:.1e} (target 6.1e-10)')

def d_B8b(ctx):
    v = _vac(ctx); out = {}
    for N in (2, 3, 4, 5):
        out[N] = 3 * N / (2 * math.pi) * math.log(6.5 * MP / v['Ms'])
    return dict(status='ESTIMATE', values=dict(tau_h_min=out, M_s=v['Ms']),
                note='a hidden SU(N) condensate on its own rigid 4-cycle has its glueball below M_s once tau_h >= ' + ', '.join(f'{t:.1f} (N={N})' for N, t in out.items())
                     + ' - the B8 FAIL holds only if the hidden sector sits on the LVS small cycle; tau_h is not fixed by the solved vacuum')

def d_D2b(ctx):
    import regcache
    R = regcache.load(); P = R['S8_Planck'][0]; out = {}
    for k in ('S8_DESY6', 'S8_KiDSLegacy'):
        if k in R: sup = max(0.0, 1 - R[k][0] / P); out[k] = dict(suppression=sup, f_needed=sup / 4)
    big = any(x['f_needed'] > 0.1 for x in out.values())
    return dict(status='ESTIMATE', values=dict(targets=out, analogue='Delta P/P ~ -8 f (astro-ph/9712057)', refs=['2306.01844', '2212.02487']),
                note='a non-clustering (dark-acoustic) dark-matter fraction f lowers S8 by ~4 f: ' + ', '.join(f'{k[3:]} needs f ~ {x["f_needed"] * 100:.1f} %' for k, x in out.items())
                     + ' - a few-percent atomic dark-matter fraction, not all of the dark matter' + (' (FLAG: f > 10 %)' if big else '') + '; the dark-atom model must supply this fraction')

# ---------------------------------------------------------------- D1b: the dark wall from r = v_D/v alone (PREREG_C428_D1b)
def d_D1b(ctx):
    import ufe_engine as UE, field as FD
    from collections import Counter
    v = _vac(ctx); pre = ('U48:', 'U57:'); grid = []; cwd = os.getcwd(); os.chdir(UE.ROOT)
    try:
        base = FD.spin_field(UE.LEAD_CAND, quiet=True, over={'W0': v['W0'], 'g_s': v['gs'], 'W0_from': 'flux'})['L']
        for r in (1, 2, 3, 5, 10, 30, 100, 300, 1000):
            for xi in (0.05, 0.1, 0.2, 0.4):
                L = FD.spin_field(UE.LEAD_CAND, quiet=True, over={'W0': v['W0'], 'g_s': v['gs'], 'W0_from': 'flux', 'vD_ratio': r, 'xi_D': xi})['L']
                dk = {k: x for k, x in L.items() if k.startswith(pre)}
                grid.append(dict(r=r, xi_D=xi, counts=dict(Counter(L.values())), bad={k: x for k, x in dk.items() if x != 'IN'}))
    finally: os.chdir(cwd)
    allin = [g_ for g_ in grid if not g_['bad']]; okedge = [g_ for g_ in grid if all(x == 'EDGE' for x in g_['bad'].values())]
    never = sorted(set.intersection(*[set(k for k, x in g_['bad'].items() if x == 'OUT') for g_ in grid])) if grid else []
    st = 'PASS' if allin else ('EDGE' if okedge else 'FAIL')
    best = min(grid, key=lambda g_: (sum(x == 'OUT' for x in g_['bad'].values()), -g_['counts'].get('IN', 0)))
    return dict(status=st, values=dict(grid=grid, never_fixed=never, best=best, hand_dials_dark={k: x for k, x in base.items() if k.startswith(pre) and x != 'IN'}),
                note=f'dark wall from r = v_D/v (mirror at the second dP3 point), r 1-1000 x xi_D 0.05-0.4: ' + (f'all dark lights IN at {allin[0]["r"]}, {allin[0]["xi_D"]}' if allin else
                     f'no point fixes {never} (structural for the mirror model); best r {best["r"]}, xi_D {best["xi_D"]} with {sum(x == "OUT" for x in best["bad"].values())} dark OUT')
                     + f'; the hand-set dark dials (not derived) leave {len([1 for k, x in base.items() if k.startswith(pre) and x == "OUT"])} dark OUT')

# ---------------------------------------------------------------- B3b: 3-7 spectrum from RR tadpoles (PREREG_C428_B3b)
def d_B3b(ctx):
    import dimer as D
    arrows, _, _, _ = D.dp3(); rank = {0: 1, 1: 1, 2: 1, 3: 2, 4: 1, 5: 3}
    net = {v: sum(rank[a[1]] for a in arrows if a[2] == v) - sum(rank[a[2]] for a in arrows if a[1] == v) for v in rank}
    F = 'F'; s37 = []
    for v, n in net.items():
        k = abs(n) // 1
        for j in range(k):
            s37.append((f'x{v}_{j}', v, F) if n > 0 else (f'y{v}_{j}', F, v))
    allarr = [(a[0], a[1], a[2]) for a in arrows] + s37
    doublets = sum(rank[5] for a in arrows if a[1] == 3 and a[2] == 5) + sum(1 for a in arrows if a[2] == 3 and a[1] in (0, 1, 2, 4)) + sum(1 for a in s37 if 3 in (a[1], a[2]))
    tri = []
    out_ = {}
    for a in allarr: out_.setdefault(a[1], []).append(a)
    kinds = {}
    for a in allarr:
        if F not in (a[1], a[2]): continue
        for b in out_.get(a[2], []):
            for c in out_.get(b[2], []):
                if c[2] == a[1] and len({a[1], b[1], c[1]}) == 3:
                    nodes = sorted({a[1], b[1], c[1]}, key=str); key = tuple(nodes); kinds[key] = kinds.get(key, 0) + 1
    tri = [dict(nodes=list(k), count=n, coloured=5 in k, doublet=3 in k) for k, n in kinds.items()]
    lepton = any(t['doublet'] and not t['coloured'] for t in tri)
    even = doublets % 2 == 0
    st = 'PASS' if even and lepton else ('EDGE' if even else 'FAIL')
    n37 = dict(doublets=sum(1 for a in s37 if 3 in (a[1], a[2])), coloured=sum(1 for a in s37 if 5 in (a[1], a[2])), singlets=sum(1 for a in s37 if not ({3, 5} & {a[1], a[2]})))
    return dict(status=st, values=dict(net_chirality=net, spectrum_37=n37, total_doublets=doublets, triangles_with_D7=tri, lepton_yukawa=lepton),
                note=f'RR tadpoles fix the 3-7 spectrum: {n37["doublets"]} doublets, {n37["coloured"]} coloured, {n37["singlets"]} singlets; total SU(2) doublets {doublets} ('
                     + ('even: Witten anomaly cancels' if even else 'odd: Witten anomaly') + '); renormalisable couplings with D7 states: '
                     + ', '.join(f'{t["nodes"]} x{t["count"]}' for t in tri) + ('; a lepton Yukawa exists' if lepton else
                     '; every one carries colour or no doublet - no renormalisable lepton Yukawa: lepton masses need higher-order or instanton terms'))

# ---------------------------------------------------------------- A2b: Vafa count of every complex-structure modulus (PREREG_C428_A2b)
def d_A2b(ctx):
    import e2_vacuum as EV
    from fractions import Fraction as Fr
    import collections
    q = [Fr(x, 30) for x in WEIGHTS_LEAD]; bl = EV.blocks()
    B12 = [{0: k[0], 1: k[1]} for k in bl[0].basis]; B34 = [{2: k[0], 3: k[1]} for k in bl[1].basis]
    def parts(fixed):
        p = []
        if 0 in fixed: p.append(B12)
        elif 1 in fixed: p.append([{1: j} for j in range(14)])
        if 2 in fixed: p.append(B34)
        elif 3 in fixed: p.append([{3: j} for j in range(4)])
        if 4 in fixed: p.append([{4: j} for j in range(9)])
        return p
    C = collections.Counter(); mod = []
    for k in range(30):
        th = [(k * x) % 1 for x in q]; fixed = [i for i in range(5) if th[i] == 0]; tw = sum(t - Fr(1, 2) for t in th if t != 0)
        sig_gs = -1 if 2 not in fixed else 1                               # sigma = -1 on y3 only: phase on the twisted ground state if y3 is not fixed
        for combo in itertools.product(*parts(fixed)):
            m = {}
            for c_ in combo: m.update(c_)
            base = sum(m.get(i, 0) * q[i] for i in fixed) - Fr(1, 2) * sum(1 - 2 * q[i] for i in fixed); qL, qR = base + tw, base - tw
            if (qL + Fr(3, 2)) % 1 or (qR + Fr(3, 2)) % 1: continue
            C[(qL, qR)] += 1
            if (qL, qR) == (Fr(1, 2), Fr(1, 2)): mod.append(dict(sector=k, even=(sig_gs * (-1) ** m.get(2, 0)) == 1))
    h21 = C[(Fr(1, 2), Fr(1, 2))]; h11 = C[(Fr(1, 2), Fr(-1, 2))]; tot = sum(C.values())
    unt = [x for x in mod if x['sector'] == 0]; tws = [x for x in mod if x['sector'] != 0]
    ctl = (h21 == H21_LEAD and tot == 4 + 2 * h11 + 2 * h21 and len(unt) == 43 and sum(x['even'] for x in unt) == 36)
    if not ctl: return dict(status='FAIL', values=dict(h21=h21, h11=h11, total=tot, untwisted=len(unt), untwisted_even=sum(x['even'] for x in unt)), note='Vafa count control failed - no verdict')
    ev = sum(x['even'] for x in tws)
    return dict(status='EDGE' if ev else 'PASS', values=dict(h21=h21, h11=h11, chi=2 * (h11 - h21), untwisted=len(unt), twisted=len(tws), twisted_sigma_even=ev,
                                                       twisted_sectors=sorted({x['sector'] for x in tws})),
                note=f'Vafa count (control passed: h21 {h21}, h11 {h11}, chi {2 * (h11 - h21)}, 43 untwisted / 36 sigma-even reproduced): {len(tws)} twisted moduli from sectors '
                     f'{sorted({x["sector"] for x in tws})}, {ev} of them sigma-even -> kept by the orientifold and not in the period series; their masses need the twisted-sector periods')

# ---------------------------------------------------------------- H1b: every pull the board computes (PREREG_C428_H1b)
def d_H1b(ctx):
    import subprocess
    from scipy.stats import chi2 as X2
    v = _vac(ctx)
    p_ = subprocess.run([sys.executable, os.path.join(WH, 'h1_pulls.py'), repr(v['W0']), repr(v['gs']), json.dumps(ctx.get('_over') or {})], capture_output=True, text=True, timeout=3000, env=dict(os.environ, LB_TRACK=f'_h1b_{os.getpid()}_{ctx.get("_track", "")}'))
    line = [l for l in p_.stdout.splitlines() if l.startswith('H1JSON')]
    if not line: return dict(status='FAIL', values=dict(stderr=p_.stderr[-600:]), note='H1b helper failed')
    J = json.loads(line[-1][6:]); P = {}
    for f, z in J['pulls']: P.setdefault('gl:' + f, z)
    for k, z in J.get('unit_pulls', {}).items(): P[k] = z
    for dup in ('U4:pull_running_ACT', 'U4:pull_theta12_JUNO'): P.pop(dup, None)          # already counted through gl (running, theta12)
    spite = P.pop('U44:pull_BBN_elements_Li7H', None)
    zs = [z for z in P.values()]; c2 = float(sum(z * z for z in zs)); dof = len(zs); p = float(X2.sf(c2, dof))
    c2s = c2 - P.get('U44:pull_BBN_elements_Li7H_with_stellar_diffusion', 0) ** 2 + (spite or 0) ** 2; ps = float(X2.sf(c2s, dof))
    top = sorted(P.items(), key=lambda kv: -abs(kv[1]))[:4]
    st = 'PASS' if p > 0.05 else ('EDGE' if p > 0.003 else 'FAIL')
    return dict(status=st, values=dict(pulls=P, chi2=c2, dof=dof, p=p, chi2_spite=c2s, p_spite=ps),
                note=f'{dof} pulls (gl lights + unit outputs): chi^2 = {c2:.1f} for {dof} dof (p = {p:.2g}); largest |z|: ' + ', '.join(f'{k} {z:+.1f}' for k, z in top)
                     + f'; with the Spite lithium value instead: chi^2 = {c2s:.1f} (p = {ps:.2g})')

# ---------------------------------------------------------------- T1: D3 tadpole vs SERAPIS n_s over every window vacuum (PREREG_C429_T1)
def d_T1(ctx):
    import ufe_engine as UE, field as FD, e2_vacuum as EV
    cands = list(getattr(UE, 'LAST_CANDS', []) or getattr(sys.modules.get('__main__'), 'LAST_CANDS', []) or [])   # the engine may run as __main__
    if not cands: return dict(status='OPEN', values={}, note='no walker candidates in this process (run the full pass)')
    v = _vac(ctx); cwd = os.getcwd(); os.chdir(UE.ROOT)
    try: g, dd, der, src, where, Fm = FD.wire(UE.LEAD_CAND, over={'W0': v['W0'], 'g_s': v['gs'], 'W0_from': 'flux'})
    finally: os.chdir(cwd)
    room = float(dd.get('room_left', 136)); rows = []; seen = set()
    for c in cands:
        k = (round(c['W0'], 4), round(c['g_s'], 5), c['N'])
        if k in seen: continue
        seen.add(k); Vol = float(EV.lvs_vol(c['W0'], c['g_s']))
        try: pull = _serapis(Vol)['n_s']['pull']
        except Exception: pull = None
        rows.append(dict(N=c['N'], W0=c['W0'], g_s=c['g_s'], Vol=Vol, ns_pull=pull, tadpole_ok=c['N'] <= room, tadpole_ok_O3=c['N'] <= room + 1.75))
    both = [r for r in rows if r['tadpole_ok'] and r['ns_pull'] is not None and abs(r['ns_pull']) <= 2]
    tad = [r for r in rows if r['tadpole_ok']]; ns = [r for r in rows if r['ns_pull'] is not None and abs(r['ns_pull']) <= 2]
    need_room = min((r['N'] for r in ns), default=None)
    best_tad = min(tad, key=lambda r: abs(r['ns_pull']) if r['ns_pull'] is not None else 99, default=None)
    st = 'PASS' if both else 'FAIL'
    return dict(status=st, values=dict(room_left=room, n_vacua=len(rows), tadpole_ok=len(tad), ns_ok=len(ns), both=len(both), both_list=both[:10],
                                       best_tadpole_ok=best_tad, smallest_N_with_ns_ok=need_room),
                note=f'{len(rows)} window vacua: {len(tad)} fit the D3 tadpole (N <= {room:.0f} = 136 - 48 D7-wall budget), {len(ns)} fit SERAPIS n_s, {len(both)} fit both'
                     + ('' if both else f'; the smallest N with a good n_s is {need_room:.0f} (needs {need_room - room:.0f} more D3 charge: a lighter D7-wall budget or a larger tadpole); '
                        f'the tadpole-fitting vacua have n_s pulls ' + ', '.join(f'{r["ns_pull"]:+.1f}' if r['ns_pull'] is not None else 'n/a' for r in tad)))

def d_T1b(ctx):
    """PREREG_C429_T1b: T1 with one D7 wall (no mirror dark copy of the visible quiver)"""
    import ufe_engine as UE, e2_vacuum as EV
    cands = list(getattr(UE, 'LAST_CANDS', []) or getattr(sys.modules.get('__main__'), 'LAST_CANDS', []) or [])
    if not cands: return dict(status='OPEN', values={}, note='no walker candidates in this process (run the full pass)')
    room = 136 - 24.0; roomO3 = room + 1.75; rows = []; seen = set()
    cache = UE._load_json(UE.board_cache_fn(), {}) if hasattr(UE, 'board_cache_fn') else {}
    for c in cands:
        k = (round(c['W0'], 4), round(c['g_s'], 5), c['N'])
        if k in seen: continue
        seen.add(k); Vol = float(EV.lvs_vol(c['W0'], c['g_s']))
        try: pull = _serapis(Vol)['n_s']['pull']
        except Exception: pull = None
        b = cache.get(f"{round(c['W0'], 2)}|{round(c['g_s'], 4)}", {})
        rows.append(dict(N=c['N'], W0=c['W0'], g_s=c['g_s'], Vol=Vol, ns_pull=pull, IN=b.get('IN'), fit=c['N'] <= room, fit_O3=c['N'] <= roomO3))
    both = [r for r in rows if r['fit'] and r['ns_pull'] is not None and abs(r['ns_pull']) <= 2]
    best = max(both, key=lambda r: (r['IN'] or 0, -abs(r['ns_pull'])), default=None)
    v = _vac(ctx); cur = next((r for r in rows if abs(r['W0'] - v['W0']) < 1e-3 and abs(r['g_s'] - v['gs']) < 1e-4), None)
    return dict(status='PASS' if both else 'FAIL', values=dict(room_left=room, room_left_O3=roomO3, n_vacua=len(rows), both=len(both), best=best, both_list=sorted(both, key=lambda r: -(r['IN'] or 0))[:10], current=cur),
                note=f'one D7 wall (room {room:.0f}, {roomO3:.2f} with the 7 O3s): {len(both)} window vacua fit both the tadpole and SERAPIS n_s'
                     + (f'; best: N {best["N"]:.0f}, W0 {best["W0"]:.3g}, g_s {best["g_s"]:.4f}, n_s pull {best["ns_pull"]:+.1f}, board IN {best["IN"]}' if best else '')
                     + (f'; the current vacuum (N {cur["N"]:.0f}) ' + ('fits' if cur['fit'] else 'does not fit') if cur else '') + ' - adopting one wall is a model choice for Danny')

# ---------------------------------------------------------------- D6: partial dark copy down the del Pezzo ladder (PREREG_C429_D6; Danny's hypothesis)
def d_D6(ctx, room_N=100.0):
    import dpquiver as DQ
    cr = os.path.join(WH, 'cloud_runs')
    Q = {'dP0': [np.array([[0, 3, -3], [-3, 0, 3], [3, -3, 0]])], 'dP1': [np.array(json.load(open(os.path.join(cr, 'C122_dP1_quiver.json')))['arrows'])]}
    R = json.load(open(os.path.join(cr, 'C122_dPn_quivers.json')))
    for k in ('dP2', 'dP3'): Q[k] = [np.array(b['A']) for b in R[k]]
    room = (136 - 24) - room_N; roomO3 = room + 1.75; best = {}; fits = []
    for k, As in Q.items():
        for A in As:
            N = len(A); fields = int(np.abs(A).sum() // 2)
            for n in itertools.product(range(0, 4), repeat=N):
                if not (max(n) >= 2 and 1 in n): continue
                d7 = sum(abs(x) for x in DQ.anomaly(A, list(n))) // 2
                row = dict(dP=k, fields=fields, ranks=list(n), D7=int(d7), confining=max(n))
                if k not in best or (d7, -max(n)) < (best[k]['D7'], -best[k]['confining']): best[k] = row
                if d7 <= room: fits.append(row)
    ladder = [best[k]['D7'] for k in ('dP3', 'dP2', 'dP1', 'dP0') if k in best]
    ratios = [round(ladder[i + 1] / ladder[i], 3) if ladder[i] else None for i in range(len(ladder) - 1)]
    conf3 = [f for f in fits if f['confining'] >= 3]
    st = 'PASS' if fits else 'FAIL'
    return dict(status=st, values=dict(room=room, room_O3=roomO3, cheapest=best, ladder_D7=ladder, ladder_ratios=ratios, n_fitting=len(fits), fitting_examples=sorted(fits, key=lambda f: (f['D7'], -f['confining']))[:8], fitting_SU3=len(conf3)),
                note=f'partial dark copies (a confining node + a dark U(1), ranks 0-3) down the ladder: cheapest D7 charge ' + ', '.join(f'{k} {v["D7"]} (ranks {v["ranks"]})' for k, v in best.items())
                     + f'; room left after the visible quiver and the N = {room_N:.0f} vacuum: {room:.0f} ({roomO3:.2f} with O3s) -> {len(fits)} assignments fit ({len(conf3)} with an SU(3)-like node). '
                     f'Ladder of minimal costs dP3->dP0: {ladder}, ratios {ratios} - ' + ('constant (self-similar)' if len(set(r for r in ratios if r)) == 1 else 'not a constant ratio (no fractal signal in the D7 cost)'))

# ---------------------------------------------------------------- GP: grab (walker over every eligible vacuum) and press (derive stages on the top 8) (PREREG_C429_GP)
def d_GP(ctx, K=8):
    import ufe_engine as UE
    ranked = list(getattr(UE, 'LAST_RANKED', []) or getattr(sys.modules.get('__main__'), 'LAST_RANKED', []) or [])
    if not ranked: return dict(status='OPEN', values={}, note='no walker ranking in this process (run the full pass)')
    rows = []; seen = set()
    for c in ranked:
        k = (round(c['W0'], 3), round(c['g_s'], 4))
        if k in seen: continue
        seen.add(k)
        if len(rows) >= K: break
        cx = {'0.2': {'values': {'best': c}}, '_track': f'gp{len(rows)}'}; r = dict(N=c['N'], W0=c['W0'], g_s=c['g_s'], IN=(c.get('board') or {}).get('IN'), OUT=(c.get('board') or {}).get('OUT'))
        try: t = d_C1s(cx)['values']; r.update(ns_pull=t['n_s']['pull'], running_pull=(t.get('running') or {}).get('pull'))
        except Exception: r.update(ns_pull=None)
        try: h = d_H1b(cx)['values']; r.update(chi2=h['chi2'], dof=h['dof'], p=h['p'])
        except Exception: r.update(chi2=None, p=None)
        try: r['eta_B'] = d_C3b(cx)['values']['eta_B_max']
        except Exception: r['eta_B'] = None
        try: r['d23'] = d_B6(cx)['values']['d23']
        except Exception: r['d23'] = None
        try: r['dNeff'] = d_C4(cx)['values']['dN_eff']; r['Li7'] = d_E2(cx)['values']['Li7_H_pred']
        except Exception: pass
        try: r['uplift'] = d_A6(cx)['status']
        except Exception: r['uplift'] = None
        r['hard'] = sum([r.get('ns_pull') is not None and abs(r['ns_pull']) <= 2, (r.get('p') or 0) > 0.05, r.get('uplift') == 'PASS', (r.get('eta_B') or 0) >= 6.1e-10 / 3])
        rows.append(r)
    top = max(rows, key=lambda r: (r['hard'], -(r.get('chi2') or 1e9), r.get('IN') or 0))
    rec = ranked[0]; same = abs(top['W0'] - rec['W0']) < 1e-6 and abs(top['g_s'] - rec['g_s']) < 1e-8
    st = 'PASS' if top['hard'] == 4 else ('EDGE' if top['hard'] == 3 else 'FAIL')
    fmt = lambda r: f"N {r['N']:.0f} W0 {r['W0']:.3g} g_s {r['g_s']:.4f}: IN {r['IN']}, n_s {r.get('ns_pull') if r.get('ns_pull') is None else round(r['ns_pull'], 1)}, chi2 {r.get('chi2') if r.get('chi2') is None else round(r['chi2'], 1)}/{r.get('dof')}, eta_B {r.get('eta_B') or 0:.1e}, uplift {r.get('uplift')}, hard {r['hard']}/4"
    return dict(status=st, values=dict(pressed=rows, top=top, agrees_with_walker=same),
                note=f'grabbed {len(ranked)} eligible vacua, pressed the top {len(rows)}; best: ' + fmt(top) + ('; agrees with the walker' if same else '; the walker picked ' + fmt(next(r for r in rows if abs(r['W0'] - rec['W0']) < 1e-6) if any(abs(r['W0'] - rec['W0']) < 1e-6 for r in rows) else rows[0]) + ' (vacuum of record unchanged - Danny decides)'))

STAGES = [('B1', 'flavour: perturbative route at dP3 (G48)', d_B1), ('B2', 'flavour: E3 / Kahler routes (ESTIMATE)', d_B2),
          ('C1', 'reference model: blow-up inflation (not the lead inflaton)', d_C1), ('C1s', 'inflaton: SERAPIS at the solved volume', d_C1s), ('C2', 'reheating + moduli problem', d_C2), ('A7', 'control of the expansion', d_A7),
          ('DE', 'dark energy from the solved spectrum vs DESI', d_E1), ('L1', 'LENS vortex funnel (H-D2592)', d_L1), ('L3', 'LENS dual residue engines (D2593)', d_L3),
          ('L4', 'LENS E(rho, s) and zeros (prize lens)', d_L4), ('B6', 'gauge couplings at M_s (unification)', d_B6),
          ('B7', 'proton decay', d_B7), ('C4', 'dark radiation (moduli axions)', d_C4),
          ('A1', '0.2b flat direction to sixth order', d_A1),
          ('A6', 'uplift to Minkowski / dS', d_A6),
          ('A2', 'twisted (non-polynomial) moduli', d_A2), ('A3', 'flux integrality on the full H3 (glue)', d_A3),
          ('A5', 'tadpoles, Freed-Witten, K-theory', d_A5), ('L5', 'LENS stepped growth (data)', d_L5), ('L6', 'LENS element vortex (data)', d_L6),
          ('B3', 'leptons from D7 states', d_B3),
          ('LI7', 'lithium-7', d_E2), ('B4', 'neutrino masses (E3 seesaw)', d_B4), ('C3', 'matter asymmetry (Affleck-Dine)', d_C3),
          ('B8', 'hidden-sector EFT validity', d_B8), ('B5', 'strong CP (QCD axion)', d_B5),
          ('D1', 'dark wall r = v_D/v', d_D1), ('D2', 'S8 (lensing)', d_D2), ('D3', 'small scales (dark atoms)', d_D3), ('D4', 'hidden condensate scale', d_D4), ('D5', 'rolling-field lights vs w = -1', d_D5),
          ('A4', 'Lambda (vacuum count)', d_A4), ('A5b', 'O3-plane candidates', d_A5b),
          ('H1', 'pulls and chi^2 of the Gaussian lights', d_H1),
          ('V1', 'volume tension probe (g_s 0.07-0.11)', d_V1),
          ('A5c', 'O3 planes after resolving the Z12 point', d_A5c), ('C3b', 'leptogenesis with the SERAPIS inflaton', d_C3b), ('B8b', 'hidden condensate on its own cycle', d_B8b), ('D2b', 'interacting DM fraction for S8', d_D2b), ('D1b', 'dark wall from r = v_D/v', d_D1b), ('B3b', '3-7 spectrum from RR tadpoles', d_B3b), ('A2b', 'Vafa count of all moduli + O7 parity', d_A2b), ('H1b', 'every board pull (chi^2)', d_H1b), ('T1', 'D3 tadpole vs SERAPIS n_s', d_T1), ('T1b', 'tadpole vs n_s with one D7 wall', d_T1b), ('D6', 'partial dark copy down the dP ladder (Danny H)', d_D6), ('GP', 'grab and press over every eligible vacuum', d_GP),
          ('CM', 'CubeMind research inbox', d_CM)]

# C429: stages built in parallel modules (ufe_derive_tw: twisted moduli; ufe_derive_e3: E3 instantons)
for _m in ('ufe_derive_tw', 'ufe_derive_e3', 'ufe_derive_dk', 'ufe_tiers', 'ufe_landscape', 'ufe_simplify'):
    try:
        _mod = __import__(_m); STAGES = STAGES[:-1] + [s for s in _mod.STAGES if s[0] not in {x[0] for x in STAGES}] + STAGES[-1:]   # keep CM last
    except Exception: pass                                                # a broken parallel module never stops the engine
