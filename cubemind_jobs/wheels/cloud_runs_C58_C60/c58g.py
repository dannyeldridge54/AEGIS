"""C58g: cheapest three-family flux on both stacks, FW-quantised on each (F + c1(D)/2 integral), primitive-solvable, tadpole cost N*(-1/2)F^2."""
import itertools, json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); n = K.shape[0]
basis = list(cy.divisor_basis()); rays = np.array(cy.toric_kahler_cone().rays()); Kb = K[:, :, basis]
pairs = [tuple(p) for p in json.load(open('C58_families2.json'))['pairs']]
stacks = sorted({x for p in pairs for x in p})
coeffs = (-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2)
def cands(a):
    out = []
    for k, l in itertools.combinations(range(1, n), 2):
        for c, e in itertools.product(coeffs, repeat=2):
            F = np.zeros(n); F[k] += c; F[l] += e
            G = F.copy(); G[a] -= 0.5
            if not all(abs(v - round(v)) < 1e-9 for v in np.tensordot(G, K[a], axes=(0, 0))[1:]): continue
            v = rays @ np.tensordot(F, Kb[a], axes=(0, 0))
            if not ((v.min() < -1e-9 and v.max() > 1e-9) or np.all(np.abs(v) < 1e-9)): continue
            F2 = float(F @ K[a] @ F)
            if F2 > 1e-9: continue                       # primitive flux on a surface has F^2 <= 0 (Hodge index)
            out.append((-0.5*F2, F))
    return out
C = {a: cands(a) for a in stacks}
res = []
for a, b in pairs:
    for Na, Nb in ((3, 2), (2, 3)):
        best = None
        da = {}
        for cost, F in C[a]:
            I = round(float(np.dot(K[a, b], F)) * 2) / 2
            if I not in da or cost < da[I][0]: da[I] = (cost, F)
        for costb, Fb in C[b]:
            Ib = round(float(np.dot(K[a, b], Fb)) * 2) / 2
            for s in (3, -3):
                if Ib + s in da:
                    tot = Na*da[Ib + s][0] + Nb*costb
                    if best is None or tot < best[0]: best = (tot, da[Ib + s][0], costb, Ib + s, Ib)
        if best: res.append(dict(a=a, b=b, Na=Na, Nb=Nb, total=best[0], cost_a=best[1], cost_b=best[2]))
res.sort(key=lambda r: r['total'])
print('candidates per stack:', {a: len(C[a]) for a in stacks})
for r in res[:8]: print(r)
json.dump(res, open('C58_families_cheapest.json', 'w'), indent=1)
