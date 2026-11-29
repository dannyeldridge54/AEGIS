"""D2505: mirror s <-> 1-s of the visible sector vs the record's dark/visible mass ratio (PREREG_D2505)."""
import json, math, os, sys
import mpmath as mp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import shapes
s = 1.5
kappa = float(mp.pi**(1 - 2*s)*mp.gamma(s)/mp.gamma(1 - s))
def E_cont(tau, sv):                      # analytic continuation via the completed series: E(1-s) = kappa(s) E(s)
    return float(mp.pi**(1 - 2*(1 - sv))*mp.gamma(1 - sv)/mp.gamma(sv))*0 if False else None
# check E(1-s)/E(s) = kappa independently: Epstein zeta at s' = 1 - s = -1/2 via mpmath's Chowla-Selberg-free route is not available, so use D2501's regularised lattice result
d2501 = json.load(open('field_tests/results/d2501_tension_sum.json'))
chk = {k: v['R']['0.001']/float(shapes.E({'rho': complex(0.5, math.sqrt(3)/2), 'i': 1j}[k], s)) for k, v in d2501['points'].items() if k in ('rho', 'i')}
ratio_rec = 12.811/0.93827
cands = {f'p={p}': abs(kappa)**-p for p in (1.0, 0.5, 0.25)}
hits = {k: abs(v/ratio_rec - 1) for k, v in cands.items()}
out = dict(kappa=kappa, kappa_check_from_D2501=chk, kappa_check_rel=max(abs(v/kappa - 1) for v in chk.values()),
           ratio_record=ratio_rec, candidates=cands, rel_miss=hits, comparisons=3,
           verdict='MATCH' if min(hits.values()) < 0.05 else 'NULL')
json.dump(out, open('field_tests/results/d2505_mirror.json', 'w'), indent=1); print(json.dumps(out, indent=1))
