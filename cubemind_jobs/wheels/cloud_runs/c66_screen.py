"""C66: structural screen of the C52 fold library for an SM-reachable Pati-Salam (cross-fold finding of C65).
Per (fold, O7 flip): build CY; toric ring (screen level; non-toric classes flagged). Gates, cheapest first (E16):
 G1 spin divisors (Sp(1) stacks)        G2 U(4) divisor A meeting a spin C along a breaking curve: >= 2 disjoint P1 or genus >= 2 (toric face rule)
 G3 parity: a clean U(4) flux F = D_A/2 + sum n_j D_j (|n| <= 2; I_S = 0, F^2 < 0) with n_L = int D_A D_B F = +-3 (B spin) and n_R = int D_A D_C F = -+3."""
import json, sys, itertools, signal, numpy as np, sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp
from cytools import Polytope, config
config.enable_experimental_features()
part = int(sys.argv[1]); NP = int(sys.argv[2])
lib = {}
for f in ('C52_scan_0.json', 'C52_scan_1.json'):
    for e in json.load(open(f)): lib.setdefault(e['hash'], e)
items = sorted(lib.values(), key=lambda e: e['hash'])[part::NP]
class TO(Exception): pass
def h(s, f): raise TO()
signal.signal(signal.SIGALRM, h)
def build(w, d):
    mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    pinv = (Kb.T*Kb).inv()*Kb.T; coords = [[int(x) for x in pinv*sp.Matrix(p)] for p in P]
    cy = Polytope(coords).dual().triangulate().get_cy(); pts = np.array(cy.triangulation().points())
    ray_of = {i: int(np.where((pts == np.array([int(x) for x in np.array(Kb.tolist(), dtype=int)[i]])).all(1))[0][0]) for i in range(5)}
    return cy, pts, ray_of
def curve_kind(D, pts, a, b):
    for dim in (1, 2, 3):
        for f in D.faces(dim):
            fp = {tuple(p) for p in f.points()}
            if tuple(pts[a]) in fp and tuple(pts[b]) in fp:
                l = len(f.dual_face().interior_points())
                return ('irr', l) if dim == 1 else (('P1s', l + 1) if dim == 2 else ('empty', 0))
    return ('none', 0)
out = []
for e in items:
    for flip in e.get('flips', []):
        o7c = int(flip[1:]); rec = dict(hash=e['hash'], weights=e['weights'], d=e['d'], hodge=e['hodge'], O7=flip)
        signal.alarm(240)
        try:
            cy, pts, ray_of = build(e['weights'], e['d']); D = cy.polytope(); o7 = ray_of[o7c]
            K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); n = K.shape[0]; I = np.eye(n)
            rec['nontoric'] = int(cy.h11() - (n - 1 - 4)); rec['h11'] = int(cy.h11())
            pl = [i for i in range(1, n) if i != o7]
            spin = [i for i in pl if np.allclose(np.mod(K[i, i, 1:], 2), 0)]; rec['spin'] = spin
            cand = []
            for A in pl:
                for C in spin:
                    if C == A or not np.any(np.abs(K[A, C]) > 1e-9): continue
                    kind, l = curve_kind(D, pts, A, C)
                    if (kind == 'P1s' and l >= 2) or (kind == 'irr' and l >= 2): cand.append((A, C, kind, l))
            rec['G2'] = len(cand); hits = []
            for A, C, kind, l in cand:
                # flux lattice on A: toric classes with nonzero restriction, |n| <= 2 over a rank basis (cap 8)
                sel, R = [], []
                for j in range(1, n):
                    rr = K[A, j]
                    if np.linalg.matrix_rank(np.array(R + [rr]), 1e-8) > len(R): R.append(rr); sel.append(I[j])
                G = np.array(sel[:8]); Cf = np.array(list(itertools.product(range(-2, 3), repeat=len(G))), float)
                F = Cf @ G + 0.5*I[A]; MF = F @ K[A]; F2 = np.einsum('ij,ij->i', MF, F)
                IS = -0.5*(2*(MF @ I[A]) + MF @ I[o7]); nR = MF @ I[C]
                ok = (np.abs(IS) < 1e-9) & (F2 < -1e-9) & (np.abs(np.abs(nR) - 3) < 1e-9)
                if not ok.any(): continue
                for B in spin:
                    if B in (A, C) or not np.any(np.abs(K[A, B]) > 1e-9): continue
                    nL = MF[ok] @ I[B]; good = np.abs(nL + nR[ok]) < 1e-9
                    if good.any(): hits.append(dict(U4=A, SpL=B, SpR=C, curve=(kind, l), budget_U4=float(4*(-0.5*F2[ok][good].max())))); break
            rec['G3_hits'] = hits[:5]; rec['PASS'] = bool(hits)
        except TO: rec['error'] = 'timeout'
        except Exception as ex: rec['error'] = repr(ex)[:120]
        signal.alarm(0); out.append(rec); print(rec['hash'], flip, 'spin', len(rec.get('spin', [])), 'G2', rec.get('G2'), 'PASS', rec.get('PASS'), rec.get('error', ''), flush=True)
json.dump(out, open(f'C66_screen_{part}.json', 'w'), indent=1, default=str)
