"""C60c: as C60b, plus the q_b = 0 branch (Y = q_a Q_a + q_c Q_c + x (Q_e - Q_f), q_a = +-1/6, q_c = -3 q_a): no U(1) needed beside U(2).
Stacks with zero hypercharge weight are dropped. Exotics are judged only by the full chiral spectrum; joint D-terms; tadpole."""
exec(open('c60_common.py').read())
cfg = json.load(open('C60_Bfield_families_E15.json'))[:30]
ALLOW = {(3, 2): {1/6}, (3, 1): {1/3, 2/3}, (2, 1): {1/2}, (1, 1): {0, 1}}
def ok_Y(Ni, Nj, Y): return any(abs(abs(Y) - v) < 1e-9 for v in ALLOW[tuple(sorted((Ni, Nj), reverse=True))])
def chi(i, j, Fi, Fj): return float(Fi @ Ke[i] @ I[j] - Fj @ Ke[j] @ I[i]) if i != j else float(Ke[i, i] @ (Fi - Fj))
def coeffs(G, rng=(-2, -1, 0, 1, 2)): return np.array(list(itertools.product(rng, repeat=len(G))), dtype=float) @ G
budget = 13 - 4.68; found = []; SAVE = []; CNT = dict(lin=0, cost=0, Y=0, J=0); WHY = {}
for c0 in cfg:
    beta = tuple(c0['beta']); B = Bfield(beta)
    ra, rb = cop[tuple(c0['a'])], cop[tuple(c0['b'])]; Fa, Fb = np.array(c0['Fa']), np.array(c0['Fb'])
    base = 3*(-0.5*Fa @ Ke[ra] @ Fa) + 2*(-0.5*Fb @ Ke[rb] @ Fb)
    dA_all = coeffs(lat(ra)); dA_all = dA_all[np.any(np.abs(dA_all) > 0, axis=1)]
    for re_r in [None] + list(CL):
        re = cop[(re_r, 0)] if re_r else None
        if re in (ra, rb): continue
        Ce = sorted(curly(re, B), key=lambda t: t[0])[:40] if re is not None else [(0, None)]
        dE_all = coeffs(lat(re)) if re is not None else np.zeros((1, m))
        vA = (dA_all @ Ke[ra]) @ Pe; vE = (dE_all @ Ke[re]) @ Pe if re is not None else np.zeros((1, m))
        for qa in (1/6, -1/6):
            for x in ((0,) if re is None else (1/3, -1/3, 2/3, -2/3, 1/2, -1/2, 1, -1)):
                H = {}
                for k, v in enumerate(vE): H.setdefault(tuple(np.round(x*v, 6) + 0.0), []).append(k)
                for i, a_ in enumerate(vA):
                    for k in H.get(tuple(np.round(3*qa*a_, 6) + 0.0), []):
                        CNT['lin'] += 1; Fc = Fa + dA_all[i]
                        for ce, Fe in Ce:
                            st = [(ra, 3, qa, Fa), (rb, 2, 0.0, Fb), (ra, 1, -3*qa, Fc)]
                            if re is not None: st += [(re, 1, x, Fe), (re, 1, -x, Fe - dE_all[k])]
                            if any(F @ Ke[d] @ F > 1e-9 for d, N, q, F in st): continue
                            cost = base + sum(-0.5*F @ Ke[d] @ F for d, N, q, F in st[2:])
                            if cost > budget + 1e-9: continue
                            CNT['cost'] += 1; bad = False; spec = {}
                            for (d1, N1, q1, F1), (d2, N2, q2, F2) in itertools.combinations(st, 2):
                                n = chi(d1, d2, F1, F2)
                                if abs(n) < 1e-9: continue
                                if not ok_Y(N1, N2, q1 - q2): bad = True; WHY[f'{N1}x{N2} Y={q1-q2:+.3f}'] = WHY.get(f'{N1}x{N2} Y={q1-q2:+.3f}', 0) + 1; break
                                kx = f'{N1}x{N2} Y={q1 - q2:+.3f}'; spec[kx] = spec.get(kx, 0) + n
                            if bad: continue
                            CNT['Y'] += 1
                            okJ, J = joint_J_ext([(d, F) for d, N, q, F in st]); SAVE.append([(int(d), int(N), float(q), F.tolist()) for d, N, q, F in st])
                            if okJ:
                                CNT['J'] += 1
                                found.append(dict(beta=beta, a=lab[ra], b=lab[rb], e=(lab[re] if re is not None else None), qa=qa, x=x, cost=float(cost), spectrum=spec,
                                                  F={n_: F.tolist() for n_, (d, N, q, F) in zip('abcef', st)}))
                                break
    print('config', c0['a'], c0['b'], beta, 'found', len(found), flush=True)
json.dump(found, open('C60_hypercharge_E15_ext.json', 'w'), indent=1, default=float)
json.dump(SAVE[:300], open('C60_Ypass_sets_q.json','w')); print(CNT); print(sorted(WHY.items(), key=lambda t: -t[1])[:6]); print('models:', len(found))
for f in sorted(found, key=lambda r: r['cost'])[:6]: print({k: v for k, v in f.items() if k != 'F'})
