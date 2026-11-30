import itertools, json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); poly = Polytope(D['coords']); cy = poly.dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); n = K.shape[0]
chi = {i: float(K[i, i, i] + c2[i]) for i in range(1, n)}; basis = list(cy.divisor_basis()); rays = np.array(cy.toric_kahler_cone().rays())
Kb = K[:, :, basis]                                          # kappa(i, j, basis b)
def dterm_ok(a, F):
    v = rays @ (np.tensordot(F, Kb[a], axes=(0, 0)))         # kappa(D_a, F, J_r) for every cone generator r
    return (v.min() < -1e-9 and v.max() > 1e-9) or np.all(np.abs(v) < 1e-9), v
O7 = 1; prime = [i for i in range(1, n) if i != O7]; coeffs = (-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2)
viable = []
for a, b in itertools.permutations(prime, 2):
    if not np.any(K[a, b, 1:]): continue
    for k, l in itertools.combinations(range(1, n), 2):
        for c, e in itertools.product(coeffs, repeat=2):
            F = np.zeros(n); F[k] = c; F[l] = e
            I = float(np.dot(K[a, b], F))
            if abs(abs(I) - 3) > 1e-9: continue
            ok, v = dterm_ok(a, F)
            if ok: viable.append(dict(a=a, b=b, chi_a=chi[a], chi_b=chi[b], flux={k: c, l: e}, I=I))
uniq = {}
for x in viable: uniq.setdefault((x['a'], x['b']), x)
print('viable (a carries flux, b none; I = 3; D-term of a solvable in the Kahler cone):', len(viable), 'distinct stack pairs:', len(uniq))
for (a, b), x in list(uniq.items())[:15]: print('  ', x)
json.dump(dict(viable=viable[:2000], pairs=[list(k) for k in uniq]), open('C58_families2.json', 'w'), indent=1)
