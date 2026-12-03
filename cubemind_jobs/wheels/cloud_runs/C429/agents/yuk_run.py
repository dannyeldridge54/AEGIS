#!/usr/bin/env python3
"""
yuk_run.py -- Yukawa ratios at the string scale M_s for the UFE vacuum.

Running: SM (2-loop) from M_Z up to m_soft, tree-level tan-beta matching
    y_u^SM = y_u^MSSM sin(beta),  y_{d,e}^SM = y_{d,e}^MSSM cos(beta),
gauge couplings continuous (no SUSY threshold corrections, as in 2510.01312
with eta=0), then MSSM (2-loop) from m_soft up to M_s.

RGEs (full 3x3 complex matrices, so CKM runs too):
  SM   gauge 2-loop incl. Yukawa traces; Yukawa 1-loop + full 2-loop
       (Machacek-Vaughn / Arason et al. PRD46 (1992) 3945, GUT-normalised g1);
       Higgs quartic 1-loop (enters only at 2 loops in Yukawas).
  MSSM gauge 2-loop incl. Yukawa traces; Yukawa 1-loop + full 2-loop
       (Martin-Vaughn hep-ph/9311340).
Inputs at M_Z: arXiv:2510.01312 eq.(2.4) (PDG 2024, MS-bar) + UTfit CKM.
Validation: same paper, Table 2 (SM) and Table 6 (MSSM, M_SUSY = 3 TeV).

Conventions: L = -Qbar Yu u Htilde - Qbar Yd d H - Lbar Ye e H, so the
hermitian combinations acting on the doublet index are H_f = Y_f Y_f^dag and
the RGEs are left-multiplied:  dY_f/dt = beta_f(H) . Y_f ,  t = ln mu.
"""
import numpy as np
from scipy.integrate import solve_ivp

K = 1.0 / (16 * np.pi**2)
MZ = 91.1876

# ---------------- inputs at M_Z (2510.01312 eq. 2.4) ----------------
G0 = np.array([0.461228, 0.65096, 1.2123])          # g1 GUT-normalised
YU0 = np.array([7.04e-6, 3.56e-3, 0.967])
YD0 = np.array([1.54e-5, 3.06e-4, 1.630e-2])
YE0 = np.array([2.77713e-6, 5.85042e-4, 0.99378e-2])
LAM0 = 0.55853 / 4.0        # paper: V = lam/4 |phi|^4  ->  lam_s (V=lam_s|phi|^4)
CKM0 = dict(s12=0.2251, s23=0.04193, s13=0.00370, delta=1.139)

I3 = np.eye(3)


def ckm_matrix(s12, s23, s13, delta):
    c12, c23, c13 = [np.sqrt(1 - s * s) for s in (s12, s23, s13)]
    e = np.exp(1j * delta)
    return np.array([
        [c12 * c13, s12 * c13, s13 / e],
        [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
        [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


def tr(a):
    return np.trace(a).real


# ---------------- packing ----------------
def pack(g, lam, Yu, Yd, Ye):
    return np.concatenate([g, [lam], *[np.concatenate([Y.real.ravel(), Y.imag.ravel()]) for Y in (Yu, Yd, Ye)]])


def unpack(x):
    g = x[0:3]; lam = x[3]
    Ys = []
    for k in range(3):
        o = 4 + 18 * k
        Ys.append((x[o:o + 9] + 1j * x[o + 9:o + 18]).reshape(3, 3))
    return g, lam, Ys[0], Ys[1], Ys[2]


# ---------------- SM two-loop ----------------
SM_b = np.array([41 / 10, -19 / 6, -7.0])
SM_bij = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
SM_c = np.array([[17 / 10, 1 / 2, 3 / 2], [3 / 2, 3 / 2, 1 / 2], [2, 2, 0]])  # rows g1,g2,g3 ; cols u,d,e


def rhs_sm(t, x, loops=2):
    g, lam, Yu, Yd, Ye = unpack(x)
    g1s, g2s, g3s = g**2
    Hu, Hd, He = Yu @ Yu.conj().T, Yd @ Yd.conj().T, Ye @ Ye.conj().T
    tHu, tHd, tHe = tr(Hu), tr(Hd), tr(He)
    T = 3 * tHu + 3 * tHd + tHe
    # gauge
    bg = K * g**3 * SM_b
    # Yukawa 1-loop
    bu = 1.5 * (Hu - Hd) + (T - (17 / 20 * g1s + 9 / 4 * g2s + 8 * g3s)) * I3
    bd = 1.5 * (Hd - Hu) + (T - (1 / 4 * g1s + 9 / 4 * g2s + 8 * g3s)) * I3
    be = 1.5 * He + (T - 9 / 4 * (g1s + g2s)) * I3
    # quartic 1-loop (lam_s : V = lam_s |phi|^4, m_h^2 = 2 lam_s v^2)
    blam = K * (24 * lam**2 - lam * (9 / 5 * g1s + 9 * g2s) + 3 / 8 * (2 * g2s**2 + (g2s + 3 / 5 * g1s)**2)
                + 4 * lam * T - 2 * (3 * tr(Hu @ Hu) + 3 * tr(Hd @ Hd) + tr(He @ He)))
    if loops >= 2:
        bg = bg + K**2 * g**3 * (SM_bij @ g**2 - SM_c @ np.array([tHu, tHd, tHe]))
        ng = 3
        lA = 2 * lam  # Arason normalisation m_h^2 = lam_A v^2
        Y4 = (17 / 20 * g1s + 9 / 4 * g2s + 8 * g3s) * tHu + (1 / 4 * g1s + 9 / 4 * g2s + 8 * g3s) * tHd \
            + 3 / 4 * (g1s + g2s) * tHe
        chi4 = 9 / 4 * (3 * tr(Hu @ Hu) + 3 * tr(Hd @ Hd) + tr(He @ He) - 2 / 3 * tr(Hu @ Hd))
        common = -chi4 + 1.5 * lA**2 + 2.5 * Y4
        bu2 = (1.5 * Hu @ Hu - Hu @ Hd - 0.25 * Hd @ Hu + 11 / 4 * Hd @ Hd + T * (5 / 4 * Hd - 9 / 4 * Hu)
               - 2 * lA * (3 * Hu + Hd) + (223 / 80 * g1s + 135 / 16 * g2s + 16 * g3s) * Hu
               - (43 / 80 * g1s - 9 / 16 * g2s + 16 * g3s) * Hd
               + (common + (9 / 200 + 29 / 45 * ng) * g1s**2 - 9 / 20 * g1s * g2s + 19 / 15 * g1s * g3s
                  - (35 / 4 - ng) * g2s**2 + 9 * g2s * g3s - (404 / 3 - 80 / 9 * ng) * g3s**2) * I3)
        bd2 = (1.5 * Hd @ Hd - Hd @ Hu - 0.25 * Hu @ Hd + 11 / 4 * Hu @ Hu + T * (5 / 4 * Hu - 9 / 4 * Hd)
               - 2 * lA * (3 * Hd + Hu) + (187 / 80 * g1s + 135 / 16 * g2s + 16 * g3s) * Hd
               - (79 / 80 * g1s - 9 / 16 * g2s + 16 * g3s) * Hu
               + (common - (29 / 200 + 1 / 45 * ng) * g1s**2 - 27 / 20 * g1s * g2s + 31 / 15 * g1s * g3s
                  - (35 / 4 - ng) * g2s**2 + 9 * g2s * g3s - (404 / 3 - 80 / 9 * ng) * g3s**2) * I3)
        be2 = (1.5 * He @ He - 9 / 4 * T * He - 6 * lA * He + (387 / 80 * g1s + 135 / 16 * g2s) * He
               + (common + (51 / 200 + 11 / 5 * ng) * g1s**2 + 27 / 20 * g1s * g2s - (35 / 4 - ng) * g2s**2) * I3)
        bu = bu + K * bu2; bd = bd + K * bd2; be = be + K * be2
    return pack(bg, blam, K * bu @ Yu, K * bd @ Yd, K * be @ Ye)


# ---------------- MSSM two-loop ----------------
MS_b = np.array([33 / 5, 1.0, -3.0])
MS_bij = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]])
MS_c = np.array([[26 / 5, 14 / 5, 18 / 5], [6, 6, 2], [4, 4, 0]])


def rhs_mssm(t, x, loops=2):
    g, lam, Yu, Yd, Ye = unpack(x)
    g1s, g2s, g3s = g**2
    Hu, Hd, He = Yu @ Yu.conj().T, Yd @ Yd.conj().T, Ye @ Ye.conj().T
    tHu, tHd, tHe = tr(Hu), tr(Hd), tr(He)
    bg = K * g**3 * MS_b
    bu = 3 * Hu + Hd + (3 * tHu - (13 / 15 * g1s + 3 * g2s + 16 / 3 * g3s)) * I3
    bd = 3 * Hd + Hu + (3 * tHd + tHe - (7 / 15 * g1s + 3 * g2s + 16 / 3 * g3s)) * I3
    be = 3 * He + (3 * tHd + tHe - (9 / 5 * g1s + 3 * g2s)) * I3
    if loops >= 2:
        bg = bg + K**2 * g**3 * (MS_bij @ g**2 - MS_c @ np.array([tHu, tHd, tHe]))
        tUU, tDD, tEE, tUD = tr(Hu @ Hu), tr(Hd @ Hd), tr(He @ He), tr(Hu @ Hd)
        # Martin-Vaughn; right-multiplied products Y.A.B -> left-multiplied B.A in this convention
        bu2 = (-3 * (3 * tUU + tUD) * I3 - (3 * tHd + tHe) * Hd - 9 * tHu * Hu
               - 4 * Hu @ Hu - 2 * Hd @ Hd - 2 * Hu @ Hd
               + (16 * g3s + 4 / 5 * g1s) * tHu * I3 + (6 * g2s + 2 / 5 * g1s) * Hu + 2 / 5 * g1s * Hd
               + (2743 / 450 * g1s**2 + g1s * g2s + 136 / 45 * g1s * g3s + 15 / 2 * g2s**2
                  + 8 * g2s * g3s - 16 / 9 * g3s**2) * I3)
        bd2 = (-3 * (3 * tDD + tUD + tEE) * I3 - 3 * tHu * Hu - 3 * (3 * tHd + tHe) * Hd
               - 4 * Hd @ Hd - 2 * Hu @ Hu - 2 * Hd @ Hu
               + ((16 * g3s - 2 / 5 * g1s) * tHd + 6 / 5 * g1s * tHe) * I3 + 4 / 5 * g1s * Hu
               + (6 * g2s + 4 / 5 * g1s) * Hd
               + (287 / 90 * g1s**2 + g1s * g2s + 8 / 9 * g1s * g3s + 15 / 2 * g2s**2
                  + 8 * g2s * g3s - 16 / 9 * g3s**2) * I3)
        be2 = (-3 * (3 * tDD + tUD + tEE) * I3 - 3 * (3 * tHd + tHe) * He - 4 * He @ He
               + ((16 * g3s - 2 / 5 * g1s) * tHd + 6 / 5 * g1s * tHe) * I3 + 6 * g2s * He
               + (27 / 2 * g1s**2 + 9 / 5 * g1s * g2s + 15 / 2 * g2s**2) * I3)
        bu = bu + K * bu2; bd = bd + K * bd2; be = be + K * be2
    return pack(bg, 0.0, K * bu @ Yu, K * bd @ Yd, K * be @ Ye)


# ---------------- observables ----------------
def observables(Yu, Yd, Ye):
    def svd(Y):
        H = Y @ Y.conj().T
        w, U = np.linalg.eigh(H)          # ascending
        return np.sqrt(np.abs(w)), U
    yu, Uu = svd(Yu); yd, Ud = svd(Yd); ye, _ = svd(Ye)
    V = Uu.conj().T @ Ud
    s13 = abs(V[0, 2]); c13 = np.sqrt(1 - s13**2)
    s12 = abs(V[0, 1]) / c13; s23 = abs(V[1, 2]) / c13
    c12, c23 = np.sqrt(1 - s12**2), np.sqrt(1 - s23**2)
    J = np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1]))
    sd = J / (c12 * s12 * c23 * s23 * c13**2 * s13)
    delta = np.arcsin(np.clip(sd, -1, 1))
    # resolve quadrant using Re part (delta ~ 1.14 < pi/2 in our case; keep principal unless cos<0)
    return dict(yu=yu, yd=yd, ye=ye, th12=np.arcsin(s12), th23=np.arcsin(s23), th13=np.arcsin(s13),
                delta=delta, J=J)


def initial_state():
    V = ckm_matrix(**CKM0)
    Yu = V.conj().T @ np.diag(YU0)     # Yd diagonal basis -> CKM in Yu
    return pack(G0, LAM0, Yu.astype(complex), np.diag(YD0).astype(complex), np.diag(YE0).astype(complex))


def _run(f, x, mu0, mu1, loops=2):
    if mu1 == mu0:
        return x
    s = solve_ivp(f, (np.log(mu0), np.log(mu1)), x, args=(loops,), method='DOP853', rtol=1e-10, atol=1e-14)
    if not s.success:
        raise RuntimeError(s.message)
    return s.y[:, -1]


def run_sm(mu, loops=2):
    return unpack(_run(rhs_sm, initial_state(), MZ, mu, loops))


def match_sm_to_mssm(x, tanb):
    g, lam, Yu, Yd, Ye = unpack(x)
    b = np.arctan(tanb)
    return pack(g, 0.0, Yu / np.sin(b), Yd / np.cos(b), Ye / np.cos(b))


def run_full(m_soft, M_s, tanb, loops=2):
    x = _run(rhs_sm, initial_state(), MZ, m_soft, loops)
    x = match_sm_to_mssm(x, tanb)
    return unpack(_run(rhs_mssm, x, m_soft, M_s, loops))


def _ratio_dict(o, g):
    yu, yd, ye = o['yu'], o['yd'], o['ye']
    return dict(yc_yt=yu[1] / yu[2], ys_yb=yd[1] / yd[2], ymu_ytau=ye[1] / ye[2],
                yu_yt=yu[0] / yu[2], yd_yb=yd[0] / yd[2], ye_ytau=ye[0] / ye[2],
                yb_ytau=yd[2] / ye[2], yt=yu[2], yb=yd[2], ytau=ye[2],
                th12=o['th12'], th23=o['th23'], th13=o['th13'], delta=o['delta'], J=o['J'],
                g1=g[0], g2=g[1], g3=g[2])


def ratios(m_soft, M_s, tanb, loops=2):
    """Yukawa ratios, CKM angles (rad), and MSSM Yukawas/gauge at M_s.
    SM 2-loop M_Z -> m_soft, tree tan-beta matching, MSSM 2-loop m_soft -> M_s."""
    g, lam, Yu, Yd, Ye = run_full(m_soft, M_s, tanb, loops)
    return _ratio_dict(observables(Yu, Yd, Ye), g)


def ratios_sm(mu, loops=2):
    g, lam, Yu, Yd, Ye = run_sm(mu, loops)
    return _ratio_dict(observables(Yu, Yd, Ye), g)


# ---------------- validation vs 2510.01312 ----------------
T2 = {  # Table 2 (PDG2024, SM): yu e-6, yc e-3, yt, yd e-5, ys e-4, yb e-2, ye e-6, ymu e-4, ytau e-2
    1e3: [6.15, 3.11, 0.8616, 1.35, 2.68, 1.401, 2.8227, 5.9465, 1.0101, 0.22704, 4.275e-2, 3.77e-3, 0.467453, 0.63811, 1.0583],
    1e9: [3.90, 1.98, 0.5838, 0.87, 1.72, 0.844, 2.8508, 6.0056, 1.0201, 0.22706, 4.560e-2, 4.03e-3, 0.509051, 0.57639, 0.6872],
    1e12: [3.37, 1.71, 0.5138, 0.75, 1.50, 0.719, 2.7978, 5.8939, 1.0012, 0.22707, 4.650e-2, 4.11e-3, 0.534498, 0.55157, 0.6052],
    1e16: [2.87, 1.45, 0.4454, 0.65, 1.29, 0.606, 2.6935, 5.6745, 0.9639, 0.22708, 4.743e-2, 4.19e-3, 0.575240, 0.52296, 0.5310],
}
T6 = {  # Table 6: MSSM, M_SUSY=3 TeV, values at M_GUT=2e16, eta=0
    5: [2.79, 1.41, 0.5058, 0.49, 0.97, 0.548, 2.0010, 4.2154, 0.7170, 0.22702, 3.862e-2, 3.40e-3],
    10: [2.76, 1.39, 0.4947, 0.49, 0.98, 0.550, 2.0095, 4.2334, 0.7223, 0.22702, 3.874e-2, 3.41e-3],
    30: [2.76, 1.39, 0.5020, 0.52, 1.03, 0.600, 2.1128, 4.4515, 0.7889, 0.22702, 3.823e-2, 3.37e-3],
}
SC = [1e-6, 1e-3, 1, 1e-5, 1e-4, 1e-2, 1e-6, 1e-4, 1e-2]
NAMES = ['yu', 'yc', 'yt', 'yd', 'ys', 'yb', 'ye', 'ymu', 'ytau', 'th12', 'th23', 'th13', 'g1', 'g2', 'g3']


def _vec(g, Yu, Yd, Ye):
    o = observables(Yu, Yd, Ye)
    return list(o['yu'] / SC[0:3]) + list(o['yd'] / SC[3:6]) + list(o['ye'] / SC[6:9]) + \
        [o['th12'], o['th23'], o['th13']] + list(g)


def _rat(v):  # the six intra-sector ratios from a 9-vector of scaled Yukawas
    y = [v[i] * SC[i] for i in range(9)]
    return dict(yc_yt=y[1] / y[2], ys_yb=y[4] / y[5], ymu_ytau=y[7] / y[8],
                yu_yt=y[0] / y[2], yd_yb=y[3] / y[5], ye_ytau=y[6] / y[8])


def validate(verbose=True):
    out = []
    p = print if verbose else (lambda *a, **k: None)
    p("=== Validation vs arXiv:2510.01312 Table 2 (SM, PDG2024) ===")
    p("rows: ours(2-loop), paper, dev% 2-loop, dev% 1-loop.  NOTE: Table 2 as extracted matches our ONE-loop run to <0.4%;")
    p("our 2-loop SM reproduces Buttazzo et al. 1307.3536 (g3(MPl)=0.4873, yt(MPl)=0.383) -- see check_buttazzo().")
    p(f"{'scale':>8} " + " ".join(f"{n:>9}" for n in NAMES))
    for mu, ref in T2.items():
        g, lam, Yu, Yd, Ye = run_sm(mu)
        v = _vec(g, Yu, Yd, Ye)
        p(f"{mu:8.0e} " + " ".join(f"{a:9.4g}" for a in v))
        g1l, _, a1, b1, c1 = run_sm(mu, loops=1)
        v1 = _vec(g1l, a1, b1, c1)
        p(f"{'dev%1L':>8} " + " ".join(f"{100 * (a / b - 1):9.2f}" for a, b in zip(v1, ref)))
        p(f"{'paper':>8} " + " ".join(f"{a:9.4g}" for a in ref))
        p(f"{'dev%':>8} " + " ".join(f"{100 * (a / b - 1):9.2f}" for a, b in zip(v, ref)))
        ra, rb = _rat(v), _rat(ref)
        p("   ratios(ours/paper): " + ", ".join(f"{k}={ra[k]:.4g}/{rb[k]:.4g} ({100*(ra[k]/rb[k]-1):+.2f}%)" for k in ra))
        out.append((mu, v, ref))
    p("\n=== Validation vs Table 6 (MSSM, M_SUSY=3 TeV, at 2e16 GeV, eta=0) ===")
    for tb, ref in T6.items():
        g, lam, Yu, Yd, Ye = run_full(3e3, 2e16, tb)
        v = _vec(g, Yu, Yd, Ye)[:12]
        b = np.arctan(tb)   # paper tabulates y_u^MSSM sin(beta), y_{d,e}^MSSM cos(beta)
        v = [a * np.sin(b) for a in v[:3]] + [a * np.cos(b) for a in v[3:9]] + v[9:]
        p(f"tanb={tb:>3} ours  " + " ".join(f"{a:9.4g}" for a in v))
        p(f"          paper " + " ".join(f"{a:9.4g}" for a in ref))
        p(f"          dev%  " + " ".join(f"{100 * (a / b - 1):9.2f}" for a, b in zip(v, ref)))
        ra, rb = _rat(v), _rat(ref)
        p("   ratios(ours/paper): " + ", ".join(f"{k}={ra[k]:.4g}/{rb[k]:.4g} ({100*(ra[k]/rb[k]-1):+.2f}%)" for k in ra))
        out.append((tb, v, ref))
    return out


def check_buttazzo():
    # Buttazzo et al. 1307.3536 inputs at Mt=173.10; their MPl values g1=0.6168(GUT), g2=0.5057, g3=0.4873, yt=0.3825
    x = pack(np.array([0.35830 * np.sqrt(5 / 3), 0.64779, 1.1666]), 0.12604, np.diag([0, 0, 0.93690]).astype(complex),
             np.zeros((3, 3), complex), np.zeros((3, 3), complex))
    g, l, Yu, Yd, Ye = unpack(_run(rhs_sm, x, 173.10, 1.22e19))
    print(f"Buttazzo check @1.22e19: g={np.round(g, 4)} (ref 0.6168 0.5057 0.4873)  yt={abs(Yu[2, 2]):.4f} (ref 0.3825)")


# ---------------- UFE grid ----------------
M32, VOL = 8.9e12, 6.74e4
MS_STRING = 1.51e15   # scales.MS of the vacuum


def m_soft_of(p):
    return M32 / VOL**p


def grid(ps=(0.75, 0.5), tanbs=(1, 1.3, 2, 5, 10), M_s=MS_STRING):
    rows = []
    for p in ps:
        ms = m_soft_of(p)
        for tb in tanbs:
            rows.append((p, ms, tb, ratios(ms, M_s, tb)))
    return rows


if __name__ == "__main__":
    np.set_printoptions(linewidth=200)
    validate()
    check_buttazzo()
    print("\n=== SM-only reference ratios ===")
    for mu in (1e16, MS_STRING):
        r = ratios_sm(mu)
        print(f"SM @ {mu:.3g}: yc/yt={r['yc_yt']:.4e} ys/yb={r['ys_yb']:.4e} ymu/ytau={r['ymu_ytau']:.4e} "
              f"yu/yt={r['yu_yt']:.4e} yd/yb={r['yd_yb']:.4e} ye/ytau={r['ye_ytau']:.4e} "
              f"th12={r['th12']:.5f} th23={r['th23']:.5f} th13={r['th13']:.5f}")
    print(f"\n=== UFE grid: SM(2L) M_Z->m_soft, MSSM(2L) m_soft->M_s={MS_STRING:.3g} GeV ===")
    hdr = ['p', 'm_soft', 'tanb', 'yc/yt', 'ys/yb', 'ymu/ytau', 'yu/yt', 'yd/yb', 'ye/ytau', 'yb/ytau',
           'yt', 'yb', 'ytau', 'th12', 'th23', 'th13', 'delta']
    print(" ".join(f"{h:>10}" for h in hdr))
    for p, ms, tb, r in grid():
        vals = [p, ms, tb, r['yc_yt'], r['ys_yb'], r['ymu_ytau'], r['yu_yt'], r['yd_yb'], r['ye_ytau'],
                r['yb_ytau'], r['yt'], r['yb'], r['ytau'], r['th12'], r['th23'], r['th13'], r['delta']]
        print(" ".join(f"{v:10.4g}" for v in vals))
    print("\n=== loop-order check (1-loop vs 2-loop) at p=0.75, tanb=2 ===")
    for L in (1, 2):
        r = ratios(m_soft_of(0.75), MS_STRING, 2, loops=L)
        print(f"loops={L}: yc/yt={r['yc_yt']:.5e} ys/yb={r['ys_yb']:.5e} ymu/ytau={r['ymu_ytau']:.5e} "
              f"th23={r['th23']:.5f} th13={r['th13']:.5f}")
