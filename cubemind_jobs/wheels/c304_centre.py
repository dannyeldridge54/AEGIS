"""C304 (PREREG_C304_DARK_PROTON_CENTRE): stages charted from the dark proton outwards: (a) mirror pairs, (b) unfolding ratios."""
import math, json, numpy as np
C = 5276.203825
E = dict(M_P=2.435e18, H_inf=1.067413482e12, m_vol=6.9568666429e10, M_S=1.6429118404e10, T_rh=5.0763536e7, T_d=2.3031401718e7, m_h=125.25, m_p=0.93827,
         T_rec_dark=8.415126e-4, m_nu3=5.02e-11, rho_L=2.25e-12, m_a=2.8608888542e-18)
TOL, RT = 0.35, (1.5, (1 + 5**.5)/2, 2.0, 1 + 2**.5, 3.0)
def mirrors(d):
    up = [x for x in d if x > 0]; dn = [x for x in d if x < 0]
    P = sorted((abs(a + b), i, j) for i, a in enumerate(up) for j, b in enumerate(dn) if abs(a + b) <= TOL); ui, dj, n = set(), set(), 0
    for _, i, j in P:
        if i not in ui and j not in dj: ui.add(i); dj.add(j); n += 1
    return n
def ratios(d):
    out = []
    for side in ([x for x in d if x > 0], [-x for x in d if x < 0]):
        s = sorted(side); out += [s[k + 1]/s[k] for k in range(len(s) - 1) if s[k] > 0]
    return out
def hits(r): return sum(any(abs(x/t - 1) <= 0.02 for t in RT) for x in r)
names = list(E); d = [math.log(E[k]/C) for k in names]
nA = mirrors(d); r = ratios(d); nB = hits(r); fB = nB/len(r)
rng = np.random.default_rng(304); lo, hi = min(d), max(d); sA, sB = [], []
for _ in range(20000):
    x = list(rng.uniform(lo, hi, len(d))); sA.append(mirrors(x)); rr = ratios(x); sB.append(hits(rr)/max(len(rr), 1))
pA = float(np.mean(np.array(sA) >= nA)); pB = float(np.mean(np.array(sB) >= fB))
chart = sorted(((k, round(x/math.log(10), 3)) for k, x in zip(names, d)), key=lambda t: -t[1])
side = lambda sgn: sorted([(k, x) for k, x in zip(names, d) if sgn*x > 0], key=lambda t: abs(t[1]))
rat = {('out' if s > 0 else 'in'): [(a[0] + '->' + b[0], round(b[1]/a[1], 3)) for a, b in zip(side(s), side(s)[1:])] for s in (1, -1)}
out = dict(centre_GeV=C, log10_from_centre=chart, A=dict(pairs=nA, chance=float(np.mean(sA)), p=pA, verdict='PASS' if nA >= 3 and pA < 0.01 else 'MISS'),
           B=dict(ratios=rat, hits=nB, of=len(r), chance_frac=float(np.mean(sB)), p=pB, verdict='PASS' if fB >= .5 and pB < 0.01 else 'MISS'))
json.dump(out, open('cloud_runs/C304_centre.json', 'w'), indent=1); print(json.dumps(out, indent=1))
