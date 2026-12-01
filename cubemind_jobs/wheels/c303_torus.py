"""C303 (PREREG_C303_TORUS_MIRROR): stages mirrored out/in through the Higgs centre, E_out*E_in = v^2, vs chance."""
import math, json, numpy as np
E = dict(M_P=2.435e18, H_inf=1.067413482e12, M_S=1.6429118404e10, m_vol=6.9568666429e10, T_rh=5.0763536e7, T_d=2.3031401718e7, m_pD=5.276203825e3,
         T_rec_dark=8.415126e-4, m_a=2.8608888542e-18, m_nu3=5.02e-11, rho_L=2.25e-12)
TOL = 0.35
def pairs(L, c):   # L: ln energies; greedy one-to-one best-first matching of above/below the centre
    up = [x for x in L if x > c]; dn = [x for x in L if x < c]
    C = sorted((abs(a + b - 2*c), i, j) for i, a in enumerate(up) for j, b in enumerate(dn) if abs(a + b - 2*c) <= TOL)
    ui, dj, out = set(), set(), []
    for d, i, j in C:
        if i not in ui and j not in dj: ui.add(i); dj.add(j); out.append((i, j, d))
    return out, up, dn
def run(cen):
    c = math.log(cen); names = list(E); L = [math.log(E[k]) for k in names]
    P, up, dn = pairs(L, c); nm = lambda x: names[L.index(x)]
    found = [(nm(up[i]), nm(dn[j]), round(d, 3)) for i, j, d in P]
    near = sorted(((nm(a), nm(b), round(a + b - 2*c, 2)) for a in up for b in dn), key=lambda t: abs(t[2]))[:6]
    rng = np.random.default_rng(303); lo, hi = min(L), max(L)
    sims = [len(pairs(list(rng.uniform(lo, hi, len(L))), c)[0]) for _ in range(20000)]
    return dict(centre=cen, pairs=found, n=len(found), above=len(up), below=len(dn), closest=near, chance_mean=float(np.mean(sims)), p=float(np.mean(np.array(sims) >= len(found))))
v = run(246.22); h = run(125.25)
out = dict(main=v, robust_mh=h, verdict='PASS' if v['n'] >= 3 and v['p'] < 0.01 else 'MISS')
json.dump(out, open('cloud_runs/C303_torus.json', 'w'), indent=1); print(json.dumps(out, indent=1))
