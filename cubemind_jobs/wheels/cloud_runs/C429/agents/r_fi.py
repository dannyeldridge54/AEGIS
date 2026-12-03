"""r_fi: flavour expansion parameter r = <Phi>/Lambda from the visible-sector
D-term / FI term of a dP_n quiver on D3 branes at a singularity in LVS.

Physics (sources actually read):
  * 1312.0014 (Cicoli, Klevers, Krippendorf, Mayrhofer, Quevedo, Valandro,
    "Explicit de Sitter flux vacua for global string models with chiral
    matter") eqs (4.6),(4.9),(4.11),(4.15):
        V_D = (1/Re f)(sum q|C|^2 - xi)^2 ,  xi = 4 q tau_vs / Vol  (M_P=1)
        V_F(|C|) = c2 m0^2|C|^2 + c3 A|C|^3 + (c4/Vol^a4 - d4/Vol)|C|^4
        m0^2 ~ Vol^-a2 (a2 = 3 or 4 sequestered, 2 with flavour D7s),
        A ~ Vol^-2, quartic ~ Vol^-1.
    c2 > 0  -> |C| = 0, xi = 0, tau_vs = 0  (quiver locus).
    c2 < 0  -> |C| ~ M_P/Vol^(a2-2), tau_vs ~ Vol^(5-2 a2) << 1 (still singular).
  * 1206.5237 (Cicoli, Krippendorf, Mayrhofer, Quevedo, Valandro, global dP
    embedding): xi_1 = -4 q tau_+/Vol (eq 60); a VEV M << M_s leaves
    tau_+ ~ (M/M_s)^2, i.e. r^2 ~ tau.
  * 0810.5660 (Conlon, Maharana, Quevedo): leading soft terms vanish at the
    singularity, subleading only -> visible fields sit at Phi = 0.
  NOTE: the arXiv id 1304.0022 is the *other* paper ("D3/D7 branes at
  singularities: constraints from global embedding and moduli stabilisation");
  the dS/chiral-matter paper with eq (4.15) is 1312.0014.

Key structural point: tau_vs (hence xi) has no potential of its own besides the
D-term (no non-perturbative effect on a collapsed dP carrying D3s), so xi is
NOT an external constant: the D-term only enforces D-flatness |Phi|^2 = xi
(+ residual -m^2/g^2, negligible), and |Phi| is chosen by the F-term (soft)
potential along the D-flat direction.  Hence "xi ~ m_soft^2/g^2" is only the
tiny D-term offset, not the VEV itself.

Units: GeV.  M_P = reduced Planck mass.
"""
from __future__ import annotations

import math

import numpy as np

M_P = 2.435e18  # reduced Planck mass, GeV


def string_scale(Vol, g_s):
    """LVS convention M_s = g_s^(1/4) M_P / sqrt(4 pi Vol)."""
    return g_s ** 0.25 * M_P / math.sqrt(4 * math.pi * Vol)


def m32_lvs(Vol, g_s, W0):
    """m_3/2 = sqrt(g_s/(8 pi)) W0 M_P / Vol."""
    return math.sqrt(g_s / (8 * math.pi)) * W0 * M_P / Vol


def _min_along_dflat(m0sq_signed, A, lam):
    """Minimise V(x)=m0sq*x^2 + A*x^3 + lam*x^4 for x=|C|>=0.
    Returns the global minimiser (0 if none deeper)."""
    if lam <= 0:
        return math.inf  # runaway along D-flat direction
    # V'(x)/x = 2 m0sq + 3 A x + 4 lam x^2 = 0
    roots = np.roots([4 * lam, 3 * A, 2 * m0sq_signed])
    cands = [0.0] + [r.real for r in roots if abs(r.imag) < 1e-12 * max(1, abs(r.real)) and r.real > 0]
    V = lambda x: m0sq_signed * x**2 + A * x**3 + lam * x**4
    return min(cands, key=V)


def r_fi(m32=8.9e12, Vol=6.74e4, g_s=0.1065, seq_power=0.5, W0=3.79,
         c2=-1.0, c3=0.0, A_power=1.0, c4_minus_d4=1.0, q=1.0,
         g2=None, Lambda="Ms"):
    """Return dict(r, xi, ...) for the bifundamental VEV that Higgses dP_n.

    m0   = m32 / Vol**seq_power          (seq_power 1/2 <-> alpha2=3, 1 <-> alpha2=4,
                                           0 <-> desequestered alpha2=2)
    A    = m32 / Vol**A_power            (alpha3=2 <-> A_power=1)
    lam  = c4_minus_d4 / Vol             (alpha4=1, dimensionless quartic)
    c2 < 0 : tachyonic soft mass (not derived; sign is an input)
    c3     : cubic (A-term-like) coefficient. Default 0: along an exactly F-flat
             direction W_3 = (1/3) C.dW = 0, so the A-term cubic vanishes and the
             VEV is set by quadratic vs the 1/Vol quartic (from -d4 tau_vs^2/Vol^3
             with tau_vs ~ Vol|C|^2).  c3>0 reproduces 1312.0014's
             |C| ~ M_P/Vol^(alpha2-2); c3<0 can give |C| ~ A/lam ~ m32 even for
             c2>0 (charge/colour-breaking-type minimum).
    Lambda : 'Ms' (default, local quiver cutoff) or a number in GeV.
    """
    Ms = string_scale(Vol, g_s)
    if g2 is None:
        g2 = 4 * math.pi * g_s  # D3 gauge coupling at the singularity, Re f ~ 1/g_s
    Lam = Ms if Lambda == "Ms" else float(Lambda)
    m0 = m32 / Vol**seq_power
    A = m32 / Vol**A_power
    lam = c4_minus_d4 / Vol

    out = dict(Ms=Ms, Lambda=Lam, m0=m0, A=A, lam=lam, g2=g2,
               m32_check=m32_lvs(Vol, g_s, W0))
    if c2 >= 0 and c3 >= 0:
        # positive soft mass: Phi=0 minimum, D-term then forces xi=0 (tau_vs=0)
        out.update(C=0.0, xi=0.0, xi_planck=0.0, tau_vs=0.0, r=0.0,
                   Dterm_offset=0.0, verdict="BLOCKED",
                   why="c2>0: soft mass positive -> <Phi>=0, xi=0 (1312.0014 after 4.15; 0810.5660)")
        return out
    x = _min_along_dflat(c2 * m0**2, c3 * A, lam)
    if not math.isfinite(x):
        out.update(C=math.inf, r=math.inf, xi=math.inf, verdict="BLOCKED",
                   why="net quartic c4-d4<=0: runaway along D-flat (resolution) direction")
        return out
    xi = x**2 + abs(c2) * m0**2 / g2           # D-flat + residual offset m^2/g^2
    xi_pl = xi / M_P**2
    tau_vs = xi_pl * Vol / (4 * q)             # 1312.0014 eq (4.9)
    r = x / Lam
    # small-r requirement: quiver (singular) regime tau_vs << 1, r << 1
    if x == 0:
        verdict, why = "BLOCKED", "no non-zero minimum"
        out.update(C=0.0, xi=0.0, xi_planck=0.0, tau_vs=0.0, r=0.0, Dterm_offset=0.0,
                   verdict=verdict, why=why)
        return out
    if r >= 1 or tau_vs >= 1:
        verdict, why = "BLOCKED", "VEV >= cutoff / tau_vs >= 1: geometric regime, quiver texture invalid"
    else:
        verdict = "CONDITIONAL"
        if x > 0 and c2 >= 0:
            why0 = "c2>=0 but c3<0: cubic-driven minimum (A/lam); "
        else:
            why0 = ""
        why = why0 + ("scaling derived (1312.0014 eq 4.15), but requires c2<0 (tachyonic, input), "
               "O(1) ratios c2/c3, c4-d4 unknown, and sequestering power seq_power")
    out.update(C=x, xi=xi, xi_planck=xi_pl, tau_vs=tau_vs, r=r,
               Dterm_offset=abs(c2) * m0**2 / g2 / max(xi, 1e-300),
               verdict=verdict, why=why)
    return out


FITS = dict(r_u=0.01, r_d=0.007, r_e=0.3, r_M5=0.004)


if __name__ == "__main__":
    for p, c3 in ((0.0, 0), (0.5, 0), (1.0, 0), (0.5, 1), (1.0, 1), (0.5, -1), (1.0, -1)):
        d = r_fi(seq_power=p, c3=c3)
        print(f"c3={c3:+d}", end=" ")
        print(f"seq_power={p}: r={d['r']:.3g} <Phi>={d['C']:.3g} GeV xi={d['xi']:.3g} GeV^2 "
              f"tau_vs={d['tau_vs']:.3g} {d['verdict']}")
    d = r_fi(c2=+1)
    print("c2>0:", d["r"], d["verdict"])
