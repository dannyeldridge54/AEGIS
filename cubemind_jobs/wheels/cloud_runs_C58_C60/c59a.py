"""C59a: refined intersection ring of 467f with the 15 non-toric classes.
Each Z11-cluster ray r in 14..18 restricts to 4 disjoint copies E_r^k (k=0..3), locally identical.
kappa with copies: 0 if two different k appear; else kappa_toric * (1/4 if any copy appears).
Checks: 29 classes; sum of copies reproduces toric numbers; sigma swaps k 0<->1, 2<->3 -> 10 odd classes (C53: h11- = 10)."""
import json, itertools, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); n = K.shape[0]
CL = [14, 15, 16, 17, 18]; plain = [i for i in range(1, n) if i not in CL]
lab = [(i, None) for i in plain] + [(r, k) for r in CL for k in range(4)]; m = len(lab)
Ke = np.zeros((m, m, m)); c2e = np.zeros(m)
for x, y, z in itertools.product(range(m), repeat=3):
    ks = {lab[t][1] for t in (x, y, z)} - {None}
    if len(ks) > 1: continue
    Ke[x, y, z] = K[lab[x][0], lab[y][0], lab[z][0]] * (0.25 if ks else 1)
for x in range(m): c2e[x] = c2[lab[x][0]] * (0.25 if lab[x][1] is not None else 1)
# consistency: toric class = sum of copies
P = np.zeros((n, m))
for x, (r, k) in enumerate(lab): P[r, x] = 1
ok = np.allclose(np.einsum('xyz,ix,jy,kz->ijk', Ke, P, P, P)[1:, 1:, 1:], K[1:, 1:, 1:])
# rank of H^2 spanned: the linear relations among toric divisors (GLSM) carry over; rank of the cubic form's "gram" via random J
rng = np.random.default_rng(0); J = rng.random(m); G = np.einsum('xyz,z->xy', Ke, J); rank = np.linalg.matrix_rank(G, tol=1e-8)
sig = list(range(m))
for x, (r, k) in enumerate(lab):
    if k is not None: sig[x] = lab.index((r, {0: 1, 1: 0, 2: 3, 3: 2}[k]))
S = np.zeros((m, m)); S[sig, range(m)] = 1
G2 = np.einsum('xyz,z->xy', Ke, P.T @ rng.random(n))     # sigma-even J
odd = np.linalg.matrix_rank(G2 @ (np.eye(m) - S), tol=1e-8)
chi_copy = {f'{r}.{k}': float(Ke[x, x, x] + c2e[x]) for x, (r, k) in enumerate(lab) if k is not None and k == 0}
out = dict(n_classes=m, consistency=ok, rank_H2_from_form=int(rank), rank_odd=int(odd), chi_single_copy=chi_copy)
print(out)
np.savez('C59_ring.npz', Ke=Ke, c2e=c2e, lab=np.array([(r, -1 if k is None else k) for r, k in lab]), P=P, sig=np.array(sig))
json.dump(out, open('C59_ring.json', 'w'), indent=1)
