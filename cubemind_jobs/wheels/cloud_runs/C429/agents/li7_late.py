"""
li7_late.py -- APPROXIMATE late-decaying-particle BBN response for Li7/H and D/H.

*** THIS IS A FITTED/INTERPOLATED APPROXIMATION TO PUBLISHED CONTOURS, NOT A BBN CODE. ***
It reproduces the published *trends* to within roughly a factor ~2 in the abundance
axis (m_X Y_X) and ~0.3 dex in lifetime. Use it as a board light / screen only.
Anything near an IN/EDGE boundary must be re-checked with a real non-thermal BBN code
(e.g. ACROPOLIS for EM, the BFHS-2026 / KKMT pipelines for hadronic).

Calibration anchors (what was actually read):
  * Jedamzik astro-ph/0402344, Table I: hadronic decays at tau = 1.5e3 s with
    Omega_X h^2 = 1e-4 (m=200 GeV) / 6e-4 (m=4 TeV) give Li7/H 2.1e-10 / 2.4e-10
    (SBBN 4.16e-10 at Omega_b h^2=0.026) but D/H 4.1e-5 / 4.0e-5.
    Omega_X h^2 -> m_X Y_X: m_X Y_X = 3.64e-9 GeV * Omega_X h^2.
  * Kusakabe, Cheoun, Kim 1404.3090, Eq.(20): model-independent floor for nucleon
    injection, D/H > [2.56 + 0.227 (5.24 - 1e10 Li7/H)] e-5; optimal injection ~800 s,
    Delta n/n_b ~ 1e-5.
  * Kawasaki-Kohri-Moroi-Takaesu 1709.01211: hadronic D overproduction dominates
    1e2 < tau < 1e7 s, bound weakens ~ m_X^0.3; e+e- photodissociation dominates tau>1e4 s.
  * Poulin-Serpico 1502.01250 / 1503.04852: Be7 (1.59 MeV) vs D (2.22 MeV) threshold;
    only sub-pair-threshold photon lines (m ~ 3-4.4 MeV) separate them.
  * Ovchynnikov 2611.26691 (quoting 2006.14803, 2011.06519): heavy photon emitters that
    lower Li7 threefold destroy a large fraction of D.
  * D/H observed: 2.508 +- 0.029 e-5 (PDG 2025, as adopted in 2605.26824 and 2611.26691).

He3/D is a crude proxy (He3 made ~1.5x D by He4 dissociation).
Not modelled: Yp (n/p) effects for tau < ~100 s, Li6 (hadronic tau>~1e3 s gives
Li6/Li7 ~ 0.03-0.05, already above current stellar limits ~0.006-0.017), 
CMB mu-distortion (tau > ~1e6 s), N_eff. The KKMT e+e- (tau~100 s, mY~1e-7 GeV,
m=1 TeV) Li7-lowering region is NOT reproduced quantitatively (it is excluded per
2605.26824 as quoted by 2611.26691).
"""
import math

# ---- baselines ---------------------------------------------------------------
LI_SBBN = 5.0e-10            # board value (PRIMAT/PArthENoPE range ~4.7-5.6e-10)
DH_SBBN = 2.47e-5            # SBBN theory midpoint (PRIMAT ~2.44, other rates ~2.51)
DH_OBS, DH_SIG_OBS = 2.508e-5, 0.029e-5
DH_SIG_TH = 0.04e-5          # nuclear-rate theory error
DH_SIG = math.hypot(DH_SIG_OBS, DH_SIG_TH)
LI_BAND = (1.06e-10, 2.35e-10)   # observed plateau 2-sigma band (PDG-style, used by 2611.26691)
LI_EDGE_MAX = 3.0e-10
HE3_SBBN = 1.0e-5            # He3/H SBBN (~1.0e-5)
HE3D_MAX = 0.83 + 0.27       # KKMT 1709.01211 Eq.(2.2) upper bound
ETA = 6.1e-10
NB_OVER_S = ETA / 7.04       # n_b/s
ME2 = 0.26112                # m_e^2 [MeV^2]


def _gate_up(x, x0, p=4.0):
    """smooth 0->1 as x rises through x0 (power-law logistic)."""
    if x <= 0:
        return 0.0
    return 1.0 / (1.0 + (x0 / x) ** p)


def li7_late(m_X_GeV, tau_s, mY_GeV, Bh):
    """Approximate Li7/H and D/H after a late decay.

    m_X_GeV : decaying particle mass [GeV]
    tau_s   : lifetime [s]
    mY_GeV  : m_X * n_X/s before decay [GeV]
    Bh      : hadronic branching ratio (the rest is treated as EM, i.e. e/gamma cascade)

    Returns dict(Li7H, Li7H_ratio (to SBBN), DH, DH_shift (absolute), DH_pull, He3D,
                 light_Li7, light_DH, light_He3D, joint) with lights 0=IN, 1=EDGE, 2=OUT.
    """
    m, tau, mY = float(m_X_GeV), float(tau_s), max(float(mY_GeV), 0.0)
    Bh = min(max(float(Bh), 0.0), 1.0)
    lt = math.log10(tau)

    # ---------------- hadronic: neutron injection (Be7(n,p)Li7, Li7(p,a)a) ----------------
    nX_nb = (mY / m) / NB_OVER_S
    N_n = 0.5 * (m / 200.0) ** 0.45                       # eff. neutrons/decay (Jedamzik-calibrated)
    W_Li = math.exp(-0.5 * ((lt - 2.75) / 0.5) ** 2)      # window peaked ~600 s (800-1000 s optimum)
    x = N_n * Bh * nX_nb * W_Li / 1e-5
    f_had = 0.1 + 0.9 / (1.0 + 1.25 * x)                  # saturates: Li7 itself (~10%) survives
    # D from He4 hadrodissociation + n capture; reprocessed away for tau << 200 s
    W_D = (tau / 200.0) ** 3 / (1.0 + (tau / 200.0) ** 3)
    dD_sp = 1.9e-5 * (mY * Bh / 3.6e-13) * (m / 200.0) ** -0.45 * W_D
    li_after_had = LI_SBBN * f_had
    dD_floor = 0.227e-5 * max(LI_SBBN - li_after_had, 0.0) / 1e-10   # Kusakabe Eq.20 floor
    dD_had = max(dD_sp, dD_floor)

    # ---------------- EM cascade: photodissociation ----------------
    mY_em = mY * (1.0 - Bh)
    T_MeV = math.sqrt(1.32 / tau)                          # t = 1.32 s / T_MeV^2 (post e+e-)
    E_C = ME2 / (22.0 * T_MeV)                             # cascade cutoff [MeV]
    g_D = _gate_up(E_C, 2.22)
    g_Be = _gate_up(E_C, 1.59)
    g_He = _gate_up(E_C, 19.8)
    zeta_D = 3e-9 * (tau / 1e5) ** -0.6                    # GeV, ~e-fold D destruction (rough)
    zeta_Be = zeta_D                                       # sigma(Be7,gamma) <~ sigma(D,gamma)
    f_em_li = math.exp(-mY_em / zeta_Be * g_Be)
    f_em_D = math.exp(-mY_em / zeta_D * g_D)
    dD_he4 = 0.08e-5 * (mY_em / 3e-12) * g_He              # He4 photodiss. makes D (tau >~ 4e6 s)
    # He3 (+T): He4 hadro/photo-dissociation makes He3 at roughly the D rate (x~1.5);
    # He3 is only photodestroyed for E_C > 5.49 MeV, so D-destroying cascades raise He3/D.
    g_He3 = _gate_up(E_C, 5.49)
    He3 = (HE3_SBBN + 1.5 * (dD_sp + dD_he4)) * math.exp(-mY_em / (3 * zeta_D) * g_He3)

    Li = li_after_had * f_em_li
    D = (DH_SBBN + dD_had + dD_he4) * f_em_D
    pull = (D - DH_OBS) / DH_SIG
    he3d = He3 / D
    lHe = 0 if he3d < HE3D_MAX else (1 if he3d < 1.3 * HE3D_MAX else 2)

    if LI_BAND[0] <= Li <= LI_BAND[1]:
        lLi = 0
    elif 0.8 * LI_BAND[0] <= Li <= LI_EDGE_MAX:
        lLi = 1
    else:
        lLi = 2
    lD = 0 if abs(pull) < 2 else (1 if abs(pull) < 3 else 2)
    return dict(Li7H=Li, Li7H_ratio=Li / LI_SBBN, DH=D, DH_shift=D - DH_SBBN,
                DH_pull=pull, He3D=he3d, light_Li7=lLi, light_DH=lD, light_He3D=lHe,
                joint=max(lLi, lD, lHe),
                E_cut_MeV=E_C)


# ------------------------------------------------------------------------------
def _test():
    ok = True
    # 1. null decay reproduces SBBN: Li OUT, D IN
    r = li7_late(445, 1e3, 0.0, 1.0)
    ok &= abs(r["Li7H_ratio"] - 1) < 1e-12 and r["light_Li7"] == 2 and r["light_DH"] == 0
    # 2. Jedamzik anchor: 200 GeV, 1.5e3 s, Omega h^2=1e-4 -> Li ~x0.5, D ~4e-5 (OUT)
    r = li7_late(200, 1.5e3, 3.64e-13, 1.0)
    print("Jedamzik 200 GeV anchor:", {k: (round(v, 14) if isinstance(v, float) else v) for k, v in r.items()})
    ok &= 0.4 < r["Li7H_ratio"] < 0.7 and r["DH"] > 3.5e-5 and r["light_DH"] == 2
    # 3. Kusakabe floor respected whenever hadronic Li reduction occurs
    r = li7_late(445, 900, 1e-12, 1.0)
    ok &= r["DH_shift"] >= 0.227e-5 * (LI_SBBN - r["Li7H"]) / 1e-10 - 1e-12
    # 4. tiny abundance -> nothing happens
    r = li7_late(445, 1e3, 1e-18, 1.0)
    ok &= abs(r["Li7H_ratio"] - 1) < 1e-3 and r["light_DH"] == 0
    # 5. heavy EM emitter at ~3e4 s lowering Li x3 destroys D (literature: 2011.06519)
    best = None
    for k in range(-14, -5):
        for s in range(0, 10):
            mY = 10 ** (k + s / 10)
            r = li7_late(445, 3e4, mY, 0.0)
            if r["Li7H_ratio"] < 0.4:
                best = r
                break
        if best:
            break
    print("EM 3e4 s first Li x2.5 point:", best)
    ok &= best is not None and best["light_DH"] == 2
    # 6. full scan for the 445 GeV dark pion: any joint IN (both lights 0)?
    n_in = n_tot = 0
    edge = []
    for it in range(0, 81):                 # tau 1e0 .. 1e8 s
        tau = 10 ** (it / 10)
        for iy in range(0, 101):            # mY 1e-18 .. 1e-8 GeV
            mY = 10 ** (-18 + iy / 10)
            for Bh in (1.0, 0.1, 1e-2, 1e-3, 1e-4, 1e-6, 0.0):
                r = li7_late(445.0, tau, mY, Bh)
                n_tot += 1
                if r["joint"] == 0:
                    n_in += 1
                elif r["joint"] <= 1:
                    edge.append((tau, mY, Bh, r["Li7H"], r["DH"]))
    print(f"445 GeV scan: {n_tot} points, joint IN = {n_in}, joint<=EDGE = {len(edge)}")
    if edge:
        print("  first EDGE points:", edge[:5])
    ok &= n_in == 0
    print("TEST", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    _test()
