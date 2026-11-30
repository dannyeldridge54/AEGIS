import itertools, json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); poly = Polytope(D['coords']); cy = poly.dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); n = K.shape[0]
chi = {i: K[i, i, i] + c2[i] for i in range(1, n)}
basis = list(cy.divisor_basis())
kc = cy.toric_kahler_cone(); rays = np.array(kc.rays())          # Kahler cone generators in the divisor basis
print('Kahler cone generators:', rays.shape)
def kJ(a, F, J):                                                    # kappa(D_a, F, J) with F a toric vector (len n), J in basis coords
    return sum(J[b]*sum(F[k]*K[a, k, basis[b]] for k in range(n)) for b in range(len(basis)))
O7 = 1; cand = []
prime = [i for i in range(1, n) if i != O7]
for a, b in itertools.combinations(prime, 2):
    if all(K[a, b, k] == 0 for k in range(n)): continue           # D_a . D_b = 0: no intersection curve
    for k in range(1, n):
        if K[a, b, k] == 0: continue
        for c in (0.5, 1, 1.5, 2, 3):
            I = K[a, b, k]*c
            if abs(abs(I) - 3) > 1e-9: continue
            F = np.zeros(n); F[k] = c
            sa = [kJ(a, F, J) for J in rays]; sb = [kJ(b, -F, J) for J in rays]
            dterm_a = min(sa) < 0 < max(sa) or all(abs(x) < 1e-9 for x in sa); dterm_b = min(sb) < 0 < max(sb) or all(abs(x) < 1e-9 for x in sb)
            cand.append(dict(a=a, b=b, chi_a=float(chi[a]), chi_b=float(chi[b]), flux_on=k, c=c, I=float(I), Dterm_a=bool(dterm_a), Dterm_b=bool(dterm_b)))
ok = [x for x in cand if x['Dterm_a'] and x['Dterm_b']]
print('index-3 options:', len(cand), '| with D-terms solvable inside the Kahler cone on both stacks:', len(ok))
for x in ok[:12]: print('  ', x)
json.dump(dict(chi={int(k): float(v) for k, v in chi.items()}, candidates=cand, viable=ok), open('C58_families.json', 'w'), indent=1)
