"""volstab.py -- can LVS hold the volume during high-scale inflation at the UFE numbers?

Planck units M_p = 2.435e18 GeV = 1.  LVS (leading order, e^{K_cs}=1, prefactor g_s/8pi):
  U(V,ts) = P[ (8/3) a^2 A^2 sqrt(ts) e^{-2 a ts}/V - 4 a A W0 ts e^{-a ts}/V^2 + 3 xi W0^2/(4 V^3) ]
A_s and xi_hat are solved so that (V, ts) = (6.74e4, 1.8) is the extremum (a_s = 2pi).
Uplift D/V^{4/3} tuned to Minkowski. Inflaton energy enters as V_inf / (V/V0)^n (n=2: e^K of a
field-theory inflaton sector; n=4/3: D3/anti-D3-like). We find the critical V_inf that erases
the minimum (the barrier) and compare.

light_lvs_barrier encoding: 0 = held by a derived mechanism (IN), 1 = held only with a tuned /
non-derived input (e.g. beta ~ 1e-5 Kahler mixing), 2 = runaway, no derived hold (OUT).
"""
import numpy as np
from scipy.optimize import minimize_scalar, brentq

MP = 2.435e18
GS, W0, VOL, TS, AS = 0.1065, 3.79, 6.74e4, 1.8, 2*np.pi
AS_PL, R_TENS = 2.1e-9, 4.6e-4
P = GS/(8*np.pi)


def lvs_params(V0=VOL, ts=TS, W0=W0, a=AS):
    """Solve d_ts U = d_V U = 0 at (V0, ts) for x=A e^{-a ts} and xi_hat."""
    # d_ts: (8/3)a^2 x^2 (1/(2sqrt t) - 2a sqrt t)/V - 4 a W0 x (1 - a t)/V^2 = 0
    s = np.sqrt(ts)
    x = 4*a*W0*(1 - a*ts)/V0 / ((8/3)*a**2*(1/(2*s) - 2*a*s))
    # d_V: -(8/3)a^2 x^2 s/V^2 + 8 a W0 x t/V^3 - 9 xi W0^2/(4 V^4) = 0
    xi = (-(8/3)*a**2*x**2*s/V0**2 + 8*a*W0*x*ts/V0**3)*4*V0**4/(9*W0**2)
    A = x*np.exp(a*ts)
    return A, xi


def U(V, t, A, xi, W0=W0, a=AS, D=0.0):
    e = A*np.exp(-a*t)
    return P*((8/3)*a**2*e**2*np.sqrt(t)/V - 4*a*e*W0*t/V**2 + 3*xi*W0**2/(4*V**3)) + D/V**(4/3)


def valley(V, A, xi, W0=W0, D=0.0):
    """U minimised over the small cycle ts at fixed V."""
    r = minimize_scalar(lambda t: U(V, t, A, xi, W0, D=D), bounds=(0.3, 12), method="bounded",
                        options=dict(xatol=1e-10))
    return r.fun


def lvs_vacuum(V0=VOL, W0=W0, ts=TS):
    A, xi = lvs_params(V0, ts, W0)
    Vads = valley(V0, A, xi, W0)
    D = -Vads*V0**(4/3)                       # Minkowski uplift
    grid = np.geomspace(V0*1.01, V0*1e3, 600)
    u = np.array([valley(v, A, xi, W0, D) for v in grid])
    Vbar = u.max()                             # barrier height above Minkowski minimum
    m32 = np.sqrt(GS/(8*np.pi))*W0/V0
    return dict(A=A, xi=xi, Vads=Vads, D=D, Vbar=Vbar, m32=m32)


def crit_inflation(V0=VOL, W0=W0, n=2.0, ts=TS):
    """Largest V_inf (normalised at V0, scaling (V0/V)^n) for which a local volume minimum survives."""
    vac = lvs_vacuum(V0, W0, ts)
    A, xi, D = vac["A"], vac["xi"], vac["D"]
    grid = np.geomspace(V0/30, V0*1e3, 500)
    base = np.array([valley(v, A, xi, W0, D) for v in grid])

    def has_min(E):
        u = base + E*(V0/grid)**n
        d = np.diff(u)
        return np.any((d[:-1] < 0) & (d[1:] > 0))
    lo, hi = 0.0, 1e3*abs(vac["Vads"])
    for _ in range(80):
        mid = 0.5*(lo+hi)
        lo, hi = (mid, hi) if has_min(mid) else (lo, mid)
    return lo, vac


def required_volume(Vinf, W0=W0, n=2.0, eps=1.0):
    """Volume (W0, g_s fixed; ts from LVS log scaling) at which eps*barrier >= Vinf.
    eps<1 models Kahler-moduli inflation whose plateau is a suppressed piece of the LVS potential."""
    a = AS
    def f(lnV):
        V = np.exp(lnV)
        ts = TS + np.log(V/VOL)/a              # a ts ~ ln V + const at fixed A, W0
        E, _ = crit_inflation(V, W0, n, ts)
        return np.log(eps*E/Vinf)
    return np.exp(brentq(f, np.log(50.0), np.log(VOL)))


def evaluate():
    Vinf = 1.5*np.pi**2*AS_PL*R_TENS
    H = np.sqrt(Vinf/3)
    Ecrit2, vac = crit_inflation(n=2.0)
    Ecrit43, _ = crit_inflation(n=4/3)
    m32 = vac["m32"]
    out = dict(Vinf=Vinf, H_GeV=H*MP, m32_GeV=m32*MP, H_over_m32=H/m32,
               V_ads=vac["Vads"], V_barrier=vac["Vbar"], Vinf_crit_n2=Ecrit2, Vinf_crit_n43=Ecrit43)
    out["ratio"] = Vinf/Ecrit2                         # V_inf / (depth of the well it must not erase)
    out["ratio_vs_ads"] = Vinf/abs(vac["Vads"])
    # (1) CKLQ 0806.0809: KKLT H<~m32 ; LVS H<~m32^{3/2} (M_p=1); BDHWWW 1501.05812 eq 5.24 H<m32/sqrt(V)
    out["cklq_kklt_ok"] = H < m32
    out["cklq_lvs_Hmax_GeV"] = m32**1.5*MP
    out["cklq_lvs_violation"] = H/m32**1.5
    out["bdh_Hmax_GeV"] = m32/np.sqrt(VOL)*MP
    out["bdh_violation"] = H/(m32/np.sqrt(VOL))
    out["Hmax_numeric_GeV"] = np.sqrt(Ecrit2/3)*MP
    # (2) Kahler-moduli inflation: plateau is a piece of the LVS potential -> V_inf <~ barrier
    out["kmi_r_max_here"] = Ecrit2/(1.5*np.pi**2*AS_PL)
    out["kmi_ratio"] = 1.0                              # O(1) by construction (blow-up/fibre plateau ~ |V_AdS|)
    Vreq = required_volume(Vinf, n=2.0, eps=1.0)
    Vreq_fib = required_volume(Vinf, n=2.0, eps=0.3)    # loop-suppressed fibre plateau (eps~0.1-0.5)
    out.update(kmi_V_required=Vreq, fibre_V_required=Vreq_fib,
               kmi_m32_at_Vreq_GeV=np.sqrt(GS/(8*np.pi))*W0/Vreq*MP,
               fibre_m32_at_Vreq_GeV=np.sqrt(GS/(8*np.pi))*W0/Vreq_fib*MP)
    # (3) KL racetrack on the big cycle: needs a_b tau_b ~ ln(1/W0-scale) ~ O(10-30)
    tau_b = VOL**(2/3)
    out["KL_rank_needed"] = 2*np.pi*tau_b/30.0          # N with a_b = 2pi/N and a_b tau_b ~ 30
    # (4) shifted volume then relax: hold at V_req during inflation, then roll to VOL.
    phi = lambda V: np.sqrt(2/3)*np.log(V)              # canonical volume field
    out["shift_dphi"] = phi(VOL) - phi(Vreq)
    out["kination_reach_dphi"] = np.log(Vinf/vac["Vbar"])/np.sqrt(6)  # kination distance until rho drops to barrier
    out["overshoot"] = out["kination_reach_dphi"] > out["shift_dphi"]

    mech = {
        "CKLQ bound (1)": f"H/m32={H/m32:.2f} passes KKLT H<m32 but LVS bound is H<~m32^1.5: "
                          f"Hmax~{out['cklq_lvs_Hmax_GeV']:.2g} GeV, violated x{out['cklq_lvs_violation']:.0f}",
        "Kahler-moduli inflation (2)": f"ratio O(1) by construction, but r_max at Vol 6.74e4 ~ "
                          f"{out['kmi_r_max_here']:.1e}; r=4.6e-4 needs Vol<~{Vreq:.0f} (fibre ~{Vreq_fib:.0f}), "
                          f"i.e. m32~{out['kmi_m32_at_Vreq_GeV']:.1e} GeV, not 8.9e12",
        "KL racetrack / uplift (3)": f"uplift lowers the barrier; big-cycle racetrack needs rank N~{out['KL_rank_needed']:.0f} "
                          f"and abandons LVS volume stabilisation",
        "shift-then-relax (4)": f"BDHWWW shifts need m32>H sqrt(V) (fails x{out['bdh_violation']:.0f}); a small-V "
                          f"inflationary minimum must be supplied by an inflaton-dependent coupling (=beta tuning), "
                          f"and relaxation over dphi={out['shift_dphi']:.1f} Mp risks overshoot "
                          f"(kination reach {out['kination_reach_dphi']:.1f} Mp)",
    }
    out["mechanism"] = mech
    out["hold"] = False
    out["light_lvs_barrier"] = 2
    out["verdict"] = ("No derived mechanism holds Vol=6.74e4 at H~5e12 GeV. All standard routes fail "
                      "quantitatively; the only hold is the tuned inflaton-volume Kahler mixing "
                      "(beta*tau_b~1/3, beta~1e-5) -> light 1 if that input is accepted, 2 (OUT) in DERIVED tier. "
                      "Consistent alternatives: lower r to <~%.0e, or Vol<~%.0f (m32~1e14-1e15 GeV, fibre-inflation-like)."
                      % (out["kmi_r_max_here"], Vreq))
    return out


if __name__ == "__main__":
    o = evaluate()
    for k, v in o.items():
        if k != "mechanism":
            print(f"{k:24s} {v}")
    for k, v in o["mechanism"].items():
        print(f"  {k}: {v}")
