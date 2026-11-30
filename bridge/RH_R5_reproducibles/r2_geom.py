import json, math, os, sys, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
T = np.array(json.load(open(os.path.join(ROOT, 'field_tests/results/riemann_zeta_zeros_2000.json'))))
x = T/(2*math.pi)*np.log(T/(2*math.pi*math.e)) + 7/8; x = x - x[0]
d = (x[None, :] - x[:, None]); d = d[(d > 0) & (d < 3)]
R2 = {}
for bw in (0.05, 0.1, 0.15):
    edges = np.arange(0, 3 + 1e-9, bw); h, _ = np.histogram(d, edges); c = (edges[:-1] + edges[1:])/2
    norm = len(x)*bw                                          # expected pairs per bin for density 1
    mont = 1 - (np.sin(np.pi*c)/(np.pi*c))**2
    exp = norm*mont; m = exp > 5
    chi2 = float((((h - exp)**2)/exp)[m].sum()); dof = int(m.sum()) - 1
    chi2p = float((((h - norm)**2)/norm)[m].sum())
    R2[str(bw)] = dict(chi2_dof_montgomery=chi2/dof, chi2_dof_poisson=chi2p/dof, bins=dof + 1)
r2_pass = all(v['chi2_dof_montgomery'] <= 2 for v in R2.values())
# geometry sweep: zero heights of zeta x L(chi_-3) to t = 30 (D2629) vs the 773 CY shapes
Z = [8.039737, 11.249206, 14.134725, 15.704619, 18.261997, 20.455771, 21.02204, 24.059415, 25.010858, 26.577869, 28.218165]
cy = json.load(open(os.path.join(ROOT, 'geometry/cy_index_v2.json')))
shapes = list(cy['by_hash'].values())
inv = {k: [] for k in ('h11', 'h21', 'chi')}
for s in shapes:
    h = s.get('hodge') if isinstance(s, dict) else None
    if h: inv['h11'].append(int(h[0])); inv['h21'].append(int(h[1])); inv['chi'].append(int(s['chi']))
def frac(heights, vals):
    tgt = {int(round(z)) for z in heights}; return sum(1 for v in vals if abs(v) in tgt)/max(len(vals), 1)
rnd = random.Random(5); geo = {}
for k, vals in inv.items():
    obs = frac(Z, vals); null = [frac([rnd.uniform(1, 30) for _ in Z], vals) for _ in range(500)]
    p = (1 + sum(1 for v in null if v >= obs))/501; geo[k] = dict(obs=obs, null_median=float(np.median(null)), p=p, hit=bool(p*3 < 0.01))
out = dict(R2=R2, R2_verdict='PASS' if r2_pass else 'FAIL', n_shapes=len(inv['h11']), geometry=geo, geometry_verdict='HIT' if any(v['hit'] for v in geo.values()) else 'NULL', lock='PREREG_D2633_RH_SWEEP_FIT_GEOM')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2633_rh_r2_geometry.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
