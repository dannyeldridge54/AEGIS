"""C65f: meet-in-the-middle over U(4) fluxes F = D_A/2 + sum c_j G_j, c_j in [-3, 3], for the 4 placements with a breaking curve.
Exact gates: I_S = 0, n_L = +-3, n_R = -+3; then F^2 < 0, D-term in the curve cone, budget."""
exec(open('c65d.py').read().split('res = []')[0])
targets = []
for A in pl:
    for b, c in itertools.permutations([s for s in spin if s != A and np.any(np.abs(Ke[A, s]) > 1e-9)], 2):
        if W.genus_term(A, c) != -2: targets.append((A, b, c)) if lab[A][0] == 5 else None
print('placements with a breaking curve:', [(lab[A][0], lab[b][0], lab[c][0], W.genus_term(A, c)) for A, b, c in targets])
found = []
for A, b, c in targets:
    G = W.lat(A, even); r = len(G); h = r//2; rng = np.arange(-5, 6)
    def lin(F): MF = F @ Ke[A]; Fp = -(F @ S.T); return np.stack([-0.5*(((F - Fp) @ Ke[A]) @ I[A] + MF @ eO), MF @ I[b], MF @ I[c]], 1)
    C1 = np.array(list(itertools.product(rng, repeat=h)), float); C2 = np.array(list(itertools.product(rng, repeat=r - h)), float)
    base = lin((0.5*I[A])[None, :])[0]
    V1 = lin(C1 @ G[:h]) - 0*base; V2 = lin(C2 @ G[h:])          # lin is linear in F up to the base shift (added once below)
    V1 = lin(C1 @ G[:h] + 0.5*I[A]) ; V2 = lin(C2 @ G[h:]) - lin(np.zeros((1, m)))
    H = {}
    for j, v in enumerate(np.round(V2, 6)): H.setdefault(tuple(v), []).append(j)
    hits = 0
    for i, v in enumerate(np.round(V1, 6)):
        for s in (1, -1):
            need = tuple(np.round(np.array([0.0, 3.0*s, -3.0*s]) - v, 6) + 0.0)
            for j in H.get(need, [])[:50]:
                F = C1[i] @ G[:h] + C2[j] @ G[h:] + 0.5*I[A]; F2 = F @ Ke[A] @ F
                if F2 >= -1e-9 or 4*(-0.5*F2) + W.bulk > room: continue
                hits += 1
                if W.jointJ([(A, F)]): found.append(dict(U4=lab[A][0], SpL=lab[b][0], SpR=lab[c][0], budget=float(4*(-0.5*F2) + W.bulk), AC_2g2=W.genus_term(A, c), F=F.tolist())); break
    print('placement', (lab[A][0], lab[b][0], lab[c][0]), 'rank', r, 'index-matching fluxes', hits, 'with D-term', sum(1 for f in found if (f['U4'], f['SpL'], f['SpR']) == (lab[A][0], lab[b][0], lab[c][0])), flush=True)
found.sort(key=lambda f: f['budget']); print('PS models with breaking curve:', len(found)); [print({k: v for k, v in f.items() if k != 'F'}) for f in found[:6]]
json.dump(found[:200], open('C65_f3bb_PS_mitm5.json', 'w'), indent=1, default=float)
