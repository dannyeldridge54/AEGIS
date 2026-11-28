"""Batch C (PREREG_D2317)."""
import json, math, os, cmath, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
def sig(k, n): return sum(d ** k for d in range(1, n + 1) if n % d == 0)
def E4(t, N=80): q = cmath.exp(2j * math.pi * t); return 1 + 240 * sum(sig(3, n) * q ** n for n in range(1, N))
def E6(t, N=80): q = cmath.exp(2j * math.pi * t); return 1 - 504 * sum(sig(5, n) * q ** n for n in range(1, N))
def lneta_abs(y):                      # ln|eta(iy + x)| for large y, x-independent to e^{-2 pi y}; exact product on the imaginary axis
    q = math.exp(-2 * math.pi * y); return -math.pi * y / 12 + sum(math.log(1 - q ** n) for n in range(1, 200))
RHO = complex(0.5, math.sqrt(3) / 2)
def slope(f, y, h=1e-4): return (f(y * (1 + h)) - f(y * (1 - h))) / (2 * h)       # d f / d ln y
def c1():
    i = dict(E4_rho=abs(E4(RHO)), E6_i=abs(E6(1j)))
    f1 = lambda y: -0.5 * math.log(abs(E4(complex(0, y)))) - math.log(2 * y)                       # ln m32^2 for W = E4^(-1/4)
    f2 = lambda y: 2 * math.log(abs(E4(complex(0, y)))) - 20 * lneta_abs(y) - math.log(2 * y)      # W = E4/eta^10
    f3 = lambda y: -4 * lneta_abs(y) - math.log(2 * y)                                             # W = eta^-2
    s1 = {str(y): slope(f1, y) for y in (5, 20, 54)}; s2 = slope(f2, 20); s3 = slope(f3, 20)
    e2 = 5 * math.pi * 20 / 3 - 1; e3 = math.pi * 20 / 3 - 1
    ok = i['E4_rho'] < 1e-10 and i['E6_i'] < 1e-10 and all(abs(v + 1) < 0.02 for v in s1.values()) and abs(s2 - e2) / e2 < 0.02 and abs(s3 - e3) / e3 < 0.02
    return dict(zeros=i, slope_E4m14=s1, slope_E4_over_eta10=(s2, e2), slope_eta_m2=(s3, e3), verdict='NO-GO CONFIRMED' if ok else 'CHECK FAILED')
def c2():
    H = 5.7e12 / 2.435e18; pts = []; n_ctrl = 0
    for N1, N2 in itertools.combinations(range(2, 41), 2):
        a, b = 2 * math.pi / N1, 2 * math.pi / N2
        for A, B in itertools.product((0.1, 0.3, 1, 3, 10), repeat=2):
            x = a * A / (b * B)
            if x <= 0: continue
            sc = math.log(x) / (a - b)
            if sc <= 0 or a * sc < 1 or b * sc < 1: continue
            W0 = -(A * math.exp(-a * sc) - B * math.exp(-b * sc))
            def V(s):
                W = W0 + A * math.exp(-a * s) - B * math.exp(-b * s); Wp = -a * A * math.exp(-a * s) + b * B * math.exp(-b * s)
                D = Wp - 3 * W / (2 * s); return (1 / (2 * s) ** 3) * ((2 * s) ** 2 / 3 * D * D - 3 * W * W)
            h = 1e-4 * sc; Vpp = (V(sc + h) - 2 * V(sc) + V(sc - h)) / h ** 2
            if Vpp <= 0: continue
            n_ctrl += 1; m = math.sqrt(2 * sc * sc / 3 * Vpp)
            if m >= H: pts.append(dict(N1=N1, N2=N2, A=A, B=B, sigma_c=sc, W0=W0, m_sigma_MP=m, m_sigma_GeV=m * 2.435e18))
    frac = len(pts) / n_ctrl if n_ctrl else 0
    best = max(pts, key=lambda p: p['sigma_c']) if pts else None
    return dict(n_controlled=n_ctrl, n_heavy=len(pts), frac=frac, sigma_range=[min(p['sigma_c'] for p in pts), max(p['sigma_c'] for p in pts)] if pts else None,
                absW0_range=[min(abs(p['W0']) for p in pts), max(abs(p['W0']) for p in pts)] if pts else None, largest_sigma_point=best,
                verdict='AVAILABLE' if frac >= 0.01 else ('RARE' if pts else 'NONE'))
if __name__ == '__main__':
    out = dict(C1=c1(), C2=c2()); json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2317_batch_c.json'), 'w'), indent=1, default=float)
    for k, v in out.items(): print(k, v['verdict'], {a: b for a, b in v.items() if a != 'verdict'})
