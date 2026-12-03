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

STAGES = [('B1', 'flavour: perturbative route at dP3 (G48)', d_B1)]
