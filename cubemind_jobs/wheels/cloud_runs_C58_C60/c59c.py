"""C59c: hypercharge room per stack divisor. A massless U(1)_Y needs flux in H^2(D) not pulled back from X (a class trivial in X):
room = h11(D) - rank(restriction of H^2(X)).  h11(D) = chi(D) - 2 chi(O_D) (h10 = 0 assumed); rank from the refined ring."""
import numpy as np, json
z = np.load('C59_ring.npz'); Ke, c2e, lab = z['Ke'], z['c2e'], [tuple(map(int, x)) for x in z['lab']]; m = len(lab)
out = {}
for a, (r, k) in enumerate(lab):
    if r == 1 or k > 0: continue
    chi = Ke[a, a, a] + c2e[a]; chiO = Ke[a, a, a]/6 + c2e[a]/12; h11 = chi - 2*chiO
    rank = np.linalg.matrix_rank(Ke[a], tol=1e-8)
    out[f'{r}' + ('' if k < 0 else f'.{k}')] = dict(chi=float(chi), chiO=float(chiO), h11=float(h11), rank_from_X=int(rank), Y_room=float(h11 - rank))
for k, v in out.items(): print(k, v)
json.dump(out, open('C59_hypercharge_room.json', 'w'), indent=1)
