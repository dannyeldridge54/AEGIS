"""C66b stage 2 on the screen survivors: U(4)@A x Sp(1)_L@B x Sp(1)_R@C (B, C spin) with a breaking curve A-C (>= 2 P1 or genus >= 2),
flux F = D_A/2 + sum n_j D_j (|n| <= 2) with I_S = 0, F^2 < 0, n_L = +-3, n_R = -+3; D-term of A solved in the curve cone (toric ring:
J.(D_i.D_j) >= eps for every pair of meeting toric divisors); budget 4(-F^2/2) <= room = (6 c2.D_O7 + 180 D_O7^3)/24 (bulk flux not subtracted:
h21_- not yet known per fold). Screen level: toric classes only (non-toric classes flagged)."""
import json, sys, glob, itertools, signal, numpy as np
from scipy.optimize import linprog
exec(open('c66_screen.py').read().split('out = []')[0].replace("part = int(sys.argv[1]); NP = int(sys.argv[2])", "part, NP = 0, 1"))
part = int(sys.argv[1]); NP = int(sys.argv[2])
R = [r for f in sorted(glob.glob('C66_screen_[0-9].json')) for r in json.load(open(f))]
P = sorted([r for r in R if r.get('PASS')], key=lambda r: (r['hash'], r['O7']))[part::NP]; res = []
for rec in P:
    signal.alarm(300)
    try:
        cy, pts, ray_of = build(rec['weights'], rec['d']); D = cy.polytope(); o7 = ray_of[int(rec['O7'][1:])]
        K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); n = K.shape[0]; I = np.eye(n)
        e = I[o7]; room = (6*float(c2 @ e) + 180*float(np.einsum('ijk,i,j,k', K, e, e, e)))/24
        basis = list(cy.divisor_basis()); GJ = I[basis]
        curves = [(i, j) for i, j in itertools.combinations(range(1, n), 2) if np.any(np.abs(K[i, j]) > 1e-9)]
        CR = np.array([GJ @ K[i, j] for i, j in curves])
        def jointJ(A, F):
            lp = linprog(np.zeros(len(basis)), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=(GJ @ (F @ K[A]))[None, :], b_eq=[0], bounds=[(None, None)]*len(basis), method='highs')
            return lp.status == 0
        pl = [i for i in range(1, n) if i != o7]; spin = rec['spin']; best = None; nmod = 0
        for A in pl:
            for C in spin:
                if C == A or not np.any(np.abs(K[A, C]) > 1e-9): continue
                kind, l = curve_kind(D, pts, A, C)
                if not ((kind == 'P1s' and l >= 2) or (kind == 'irr' and l >= 2)): continue
                sel, Rr = [], []
                for j in range(1, n):
                    rr = K[A, j]
                    if np.linalg.matrix_rank(np.array(Rr + [rr]), 1e-8) > len(Rr): Rr.append(rr); sel.append(I[j])
                G = np.array(sel[:8]); Cf = np.array(list(itertools.product(range(-2, 3), repeat=len(G))), float)
                F = Cf @ G + 0.5*I[A]; MF = F @ K[A]; F2 = np.einsum('ij,ij->i', MF, F)
                IS = -0.5*(2*(MF @ I[A]) + MF @ e); nR = MF @ I[C]
                ok = (np.abs(IS) < 1e-9) & (F2 < -1e-9) & (np.abs(np.abs(nR) - 3) < 1e-9) & (4*(-0.5*F2) <= room)
                for B in spin:
                    if B in (A, C) or not np.any(np.abs(K[A, B]) > 1e-9): continue
                    idx = np.where(ok & (np.abs(MF @ I[B] + nR) < 1e-9))[0]
                    for h in idx[np.argsort(-F2[idx])][:15]:
                        if jointJ(A, F[h]):
                            nmod += 1; bud = float(4*(-0.5*F2[h]))
                            if best is None or bud < best['budget']: best = dict(U4=A, SpL=B, SpR=C, curve=(kind, l), budget=bud)
                            break
        rec2 = dict(hash=rec['hash'], O7=rec['O7'], weights=rec['weights'], hodge=rec['hodge'], nontoric=rec.get('nontoric'), room=room, n_models=nmod, best=best,
                    headroom=(room - best['budget']) if best else None, PASS2=bool(best))
    except TO: rec2 = dict(hash=rec['hash'], O7=rec['O7'], error='timeout')
    except Exception as ex: rec2 = dict(hash=rec['hash'], O7=rec['O7'], error=repr(ex)[:120])
    signal.alarm(0); res.append(rec2); print(rec2['hash'], rec2['O7'], 'PASS2', rec2.get('PASS2'), 'room', rec2.get('room'), 'best', rec2.get('best'), rec2.get('error', ''), flush=True)
json.dump(res, open(f'C66b_stage2_{part}.json', 'w'), indent=1, default=str)
