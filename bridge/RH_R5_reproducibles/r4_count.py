import json, math, os, sys
import numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); sys.path.insert(0, HERE)
import epstein as E
mp.mp.dps = 25; T = 100.0; rho = mp.mpc(-0.5, mp.sqrt(3)/2)
def lamE(t): s = mp.mpc(0.5, t); return float(mp.re(mp.pi**(-s)*mp.gamma(s)*E.E_v3(rho, s)))
def count_line():
    ts = list(np.arange(1.0, T, 0.02)); vals = [lamE(t) for t in ts]; n = 0
    for i in range(len(ts) - 1):
        a, b = vals[i], vals[i + 1]
        if a*b < 0: n += 1; continue
        loc = max(abs(a), abs(b))
        if loc and min(abs(a), abs(b)) < 1e-3*loc:          # near-touch: refine to catch a close pair
            g = np.linspace(ts[i], ts[i + 1], 201); w = [lamE(x) for x in g]
            n += sum(1 for p, q in zip(w, w[1:]) if p*q < 0)
    return n
def lamL(s): return (mp.mpf(3)/mp.pi)**((s + 1)/2)*mp.gamma((s + 1)/2)*mp.dirichlet(s, [0, 1, -1])
def argcount(f, s0, s1):
    c = [mp.mpc(s0, 1), mp.mpc(s1, 1), mp.mpc(s1, T), mp.mpc(s0, T), mp.mpc(s0, 1)]; tot = 0.0
    for a, b in zip(c, c[1:]):
        n = int(abs(b - a)/0.05) + 1; pts = [a + (b - a)*k/n for k in range(n + 1)]; prev = f(pts[0]); i = 0
        while i < len(pts) - 1:
            nxt = f(pts[i + 1]); d = float(mp.arg(nxt/prev))
            if abs(d) > 0.5 and abs(pts[i + 1] - pts[i]) > 1e-5: pts.insert(i + 1, (pts[i] + pts[i + 1])/2); continue
            tot += d; prev = nxt; i += 1
    return tot/(2*math.pi)
V1 = count_line()
Nz = int(mp.nzeros(T)); NL = argcount(lamL, -0.5, 1.5); V2 = Nz + round(NL)
V3 = T/(2*math.pi)*math.log(T/(2*math.pi*math.e)) + 7/8 + T/(2*math.pi)*math.log(3*T/(2*math.pi*math.e))
out = dict(T=T, V1_on_line=V1, V2_total=V2, N_zeta=Nz, N_L_arg=NL, V3_smooth=V3, all_on_line=V1 == V2, verdict='PASS' if V1 == V2 and abs(V3 - V2) <= 2 else 'FAIL', lock='PREREG_D2635_RH_R4_COUNT')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2635_rh_r4_count.json'), 'w'), indent=1); print(out)
