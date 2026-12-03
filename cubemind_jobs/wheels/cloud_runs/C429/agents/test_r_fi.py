import math
import sys

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, "/tmp/claude-0/agentF")
from r_fi import r_fi, string_scale, m32_lvs, M_P, FITS  # noqa: E402

V0, GS, W0 = 6.74e4, 0.1065, 3.79


def test_inputs_consistent():
    assert abs(m32_lvs(V0, GS, W0) / 8.9e12 - 1) < 0.01
    assert abs(string_scale(V0, GS) / 1.512e15 - 1) < 0.01


def test_positive_soft_mass_blocked():
    d = r_fi(c2=+1.0)
    assert d["r"] == 0 and d["xi"] == 0 and d["verdict"] == "BLOCKED"


def test_desequestered_geometric():
    assert r_fi(seq_power=0.0)["verdict"] == "BLOCKED"


def test_paper_scaling():
    # 1312.0014: |C| ~ M_P/Vol^(a2-2), tau_vs ~ Vol^(5-2 a2); check exponents numerically
    # c3>0 (cubic balance, paper): |C| ~ Vol^(2-a2); c3=0 (quartic balance): Vol^((1-a2)/2)
    for p, a2 in ((0.5, 3), (1.0, 4)):
        Vs = np.array([1e4, 1e5, 1e6])
        for c3, expect in ((1.0, 2 - a2), (0.0, (1 - a2) / 2)):
            C = [r_fi(m32=m32_lvs(v, GS, W0), Vol=v, seq_power=p, c3=c3)["C"] for v in Vs]
            slope = np.polyfit(np.log(Vs), np.log(C), 1)[0]
            assert abs(slope - expect) < 0.1, (p, c3, slope)


def test_negative_cubic_gives_m32_scale():
    d = r_fi(seq_power=1.0, c2=+1.0, c3=-1.0)
    assert d["verdict"] == "CONDITIONAL" and 0.3 < d["C"] / 8.9e12 < 1.0


def test_full_two_field_minimum_is_D_flat():
    # minimise V_D + V_F over (x=|Phi|, xi) with xi free (tau_vs has no other potential)
    d = r_fi(seq_power=0.5)
    s = d["C"]
    g2, m0, A, lam = d["g2"], d["m0"], d["A"], d["lam"]

    def V(z):
        x, y = z * s, None
        x = abs(z[0]) * s
        xi = z[1] * s**2
        VD = 0.5 * g2 * (x**2 - xi) ** 2
        VF = -m0**2 * x**2 + lam * x**4
        return (VD + VF) / (m0**2 * s**2)

    res = minimize(V, [0.7, 0.5], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=20000))
    x, xi = abs(res.x[0]), res.x[1]
    assert abs(x - 1) < 1e-3, x
    assert abs(xi - d["xi"] / s**2) < 1e-3


def test_band_vs_fits():
    # O(1) coefficient scan for seq_power=1/2: r must stay in a band; report overlap with fits
    rs = [r_fi(seq_power=0.5, c2=-a, c3=b, c4_minus_d4=c)["r"]
          for a in (0.3, 1, 3) for b in (-1, 0, 1) for c in (0.3, 1, 3)]
    lo, hi = min(rs), max(rs)
    assert 5e-4 < lo < FITS["r_M5"] < hi < 0.05  # band ~ [7.7e-4, 2.2e-2]
    assert lo < FITS["r_d"] < FITS["r_u"] < hi
    assert FITS["r_e"] > hi  # r_e ~ 0.3 not reached with O(1) coefficients


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("PASS", name)
