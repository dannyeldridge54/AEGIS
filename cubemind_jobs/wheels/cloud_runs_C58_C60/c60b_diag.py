"""C60b: massless hypercharge with no exotics. Visible a (U3) on copy ra, b (U2) on copy rb (C60a configs, with B-field beta).
Extra U(1)s: c on ra (q_c = -3 q_a), d on rb (q_d = -2 q_b), e, f on a third copy re (q_e = x, q_f = -x): odd Stuckelberg cancels per ray.
Even Stuckelberg: -3 q_a i(dA) - 2 q_b i(dB) + x i(dE) = 0 (sigma-even pairings), dA = F_c - F_a, dB = F_d - F_b, dE = F_e - F_f.
Every chiral bifundamental i-jbar (Y = q_i - q_j) must carry an SM hypercharge for its rep: (3,2) 1/6, (3,1) 1/3 or 2/3, (2,1) 1/2, (1,1) 0 or 1.
Then joint D-terms (one J for all six stacks) and tadpole sum N(-F^2/2) <= 13 - 4.68."""
exec(open('c60_common.py').read())
cfg = json.load(open('C60_Bfield_families.json'))
ALLOW = {(3, 2): {1/6}, (3, 1): {1/3, 2/3}, (2, 1): {1/2}, (1, 1): {0, 1}, (1, 3): {1/3, 2/3}, (1, 2): {1/2}, (2, 3): {1/6}}
def ok_Y(Ni, Nj, Y): return any(abs(abs(Y) - v) < 1e-9 for v in ALLOW[(Ni, Nj)])
def chi(i, j, Fi, Fj): return float(Fi @ Ke[i] @ I[j] - Fj @ Ke[j] @ I[i]) if i != j else float(Ke[i, i] @ (Fi - Fj))
def coeffs(G, rng=(-2, -1, 0, 1, 2)): return np.array(list(itertools.product(rng, repeat=len(G))), dtype=float) @ G
budget = 13 - 4.68; found = []; CNT = dict(lin=0, cost=0, Y=0, Q3=0, J=0); WHY = {}
for c0 in cfg[:6]:
    beta = tuple(c0['beta']); B = Bfield(beta)
    ra, rb = cop[tuple(c0['a'])], cop[tuple(c0['b'])]; Fa, Fb = np.array(c0['Fa']), np.array(c0['Fb'])
    base = 3*(-0.5*Fa @ Ke[ra] @ Fa) + 2*(-0.5*Fb @ Ke[rb] @ Fb)
    dA_all = coeffs(lat(ra)); dB_all = coeffs(lat(rb))
    dA_all = dA_all[np.abs(dA_all @ Ke[ra, ra]) < 1e-9]; dB_all = dB_all[np.abs(dB_all @ Ke[rb, rb]) < 1e-9]   # no a-c, b-d chirality
    for re_r in CL:
        re = cop[(re_r, 0)]
        if re in (ra, rb): continue
        Ce = sorted(curly(re, B), key=lambda t: t[0])[:40]; dE_all = coeffs(lat(re))
        vA = (dA_all @ Ke[ra]) @ Pe; vB = (dB_all @ Ke[rb]) @ Pe; vE = (dE_all @ Ke[re]) @ Pe
        for qa, qb in ((-1/3, -1/2), (1/3, 1/2), (-1/3, -1/6), (1/3, 1/6)):
            for x in (1/3, -1/3, 2/3, -2/3, 1/2, -1/2, 1, -1):
                # solve: -3qa vA[i] - 2qb vB[j] + x vE[k] = 0 ; hash vE side
                H = {}
                for k, v in enumerate(vE): H.setdefault(tuple(np.round(x*v, 6)), []).append(k)
                for i, a_ in enumerate(vA):
                    if not np.any(np.abs(dA_all[i]) > 0): continue
                    for j, b_ in enumerate(vB):
                        key = tuple(np.round(3*qa*a_ + 2*qb*b_, 6))
                        for k in H.get(key, []):
                            CNT['lin'] += 1
                            Fc, Fd = Fa + dA_all[i], Fb + dB_all[j]
                            for ce, Fe in Ce:
                                Ff = Fe - dE_all[k]
                                st = [(ra, 3, qa, Fa), (rb, 2, qb, Fb), (ra, 1, -3*qa, Fc), (rb, 1, -2*qb, Fd), (re, 1, x, Fe), (re, 1, -x, Ff)]
                                cost = base + sum(-0.5*F @ Ke[d] @ F for d, N, q, F in st[2:])
                                if cost > budget + 1e-9 or any(F @ Ke[d] @ F > 1e-9 for d, N, q, F in st): continue
                                CNT['cost'] += 1; bad = False; spec = {}
                                for (d1, N1, q1, F1), (d2, N2, q2, F2) in itertools.combinations(st, 2):
                                    if N1 == N2 and N1 > 1: continue
                                    n = chi(d1, d2, F1, F2)
                                    if abs(n) < 1e-9: continue
                                    if not ok_Y(N1, N2, q1 - q2): bad = True; WHY[f'{N1}x{N2} Y={q1-q2:+.3f}'] = WHY.get(f'{N1}x{N2} Y={q1-q2:+.3f}', 0) + 1; break
                                    spec[f'{N1}x{N2} Y={q1 - q2:+.3f}'] = spec.get(f'{N1}x{N2} Y={q1 - q2:+.3f}', 0) + n
                                if not bad: CNT['Y'] += 1
                                if bad or abs(abs(chi(ra, rb, Fa, Fb)) - 3) > 1e-9: continue
                                CNT['Q3'] += 1
                                okJ, J = joint_J([(d, F) for d, N, q, F in st])
                                if okJ:
                                    found.append(dict(beta=beta, a=lab[ra], b=lab[rb], e=lab[re], qa=qa, qb=qb, x=x, cost=cost, spectrum=spec,
                                                      F={n_: F.tolist() for n_, (d, N, q, F) in zip('abcdef', st)}))
                                    break
    print('config', c0['a'], c0['b'], beta, 'found so far', len(found), flush=True)
json.dump(found, open('C60_hypercharge.json', 'w'), indent=1, default=float)
print(CNT); print(sorted(WHY.items(), key=lambda t: -t[1])[:8]); print('massless-Y, exotic-free, D-term, tadpole-OK models:', len(found))
for f in sorted(found, key=lambda r: r['cost'])[:5]: print({k: v for k, v in f.items() if k != 'F'})
