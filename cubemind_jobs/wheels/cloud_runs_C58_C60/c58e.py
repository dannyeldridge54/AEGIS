import json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); n = K.shape[0]
V = json.load(open('C58_families2.json'))['viable']; good = []
for x in V:
    a = x['a']; F = np.zeros(n)
    for k, c in x['flux'].items(): F[int(k)] = c
    G = F.copy(); G[a] -= 0.5                                   # F - D_a/2 (c1(D_a) = -D_a|_{D_a})
    fw = all(abs(v - round(v)) < 1e-9 for v in (np.tensordot(G, K[a], axes=(0, 0))[1:]))
    F2 = float(F @ K[a] @ F)                                    # int_{D_a} F^2
    if fw: good.append(dict(x, F2=F2, D3_per_brane=0.5*F2))
pairs = {}
for g in good: pairs.setdefault((g['a'], g['b']), []).append(g)
best = sorted(good, key=lambda g: abs(g['D3_per_brane']))
print('FW-consistent three-family options:', len(good), 'over', len(pairs), 'stack pairs')
for g in best[:10]: print('  ', g)
json.dump(dict(fw_ok=good, n_pairs=len(pairs)), open('C58_families_FW.json', 'w'), indent=1)
