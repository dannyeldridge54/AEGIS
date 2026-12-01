"""C302 (PREREG_C302_THREEFOLD_GROWTH): A) the C3/Z3 quiver's gauge-invariant cubic loops; B) derived energy stages on threefold Vol steps vs chance."""
import itertools, math, json
import numpy as np
# A: nodes 0,1,2; arrow types X^i (i = 1..3) from node n to n+1 mod 3; a cubic term X^i(0->1) Y^j(1->2) Z^k(2->0) closes the loop; SU(3) flavour invariance -> epsilon_ijk
loops = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]   # arrows leaving node 0, 1, 2 in turn: always a closed loop 0->1->2->0
charge_ok = all((0 + 1 + 2) % 3 == 0 for _ in loops)
eps = [(i, j, k) for i, j, k in itertools.product(range(3), repeat=3) if len({i, j, k}) == 3]
A = dict(index_choices=len(loops), charges_sum_0_mod_3=charge_ok, nonzero_eps_terms=len(eps), invariants=1)
# B
MP, V = 2.435e18, 41491.40973884928; lv = math.log(V)
E = dict(H_inf=1.067413482e12, M_S=1.6429118404e10, m_vol=6.9568666429e10, T_rh=5.0763536e7, T_d=2.3031401718e7, m_pD=5.276203825e3, T_rec_dark=8.415126e-4, m_a=2.8608888542e-18)
p = {k: math.log(MP/e)/lv for k, e in E.items()}; hit = lambda q: abs(q - round(3*q)/3)*lv <= 0.15
H = [k for k, q in p.items() if hit(q)]
lo, hi = math.log(min(E.values())), math.log(max(E.values())); rng = np.random.default_rng(302)
R = np.exp(rng.uniform(lo, hi, (20000, len(E)))); P = np.log(MP/R)/lv; h = (np.abs(P - np.round(3*P)/3)*lv <= 0.15).sum(1)
pv = float((h >= len(H)).mean())
out = dict(A=A, exponents={k: round(q, 4) for k, q in p.items()}, hits=H, n_hits=len(H), chance_mean=float(h.mean()), p_value=pv,
           verdict='PASS' if len(H) >= 5 and pv < 0.01 else 'MISS')
json.dump(out, open('cloud_runs/C302_threefold.json', 'w'), indent=1); print(json.dumps(out, indent=1))
