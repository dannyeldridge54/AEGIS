"""C84 triangle screen (needs wheel C83): flux-free placement gates over the full weighted-CY index (773), toric ring (screen level).
Need found by C83: on the two deepest pairs the only Sp(1)_L allowed by tadpole + Higgs never meets the U(4) -> n_L = 0 identically.
Per (fold, O7 flip x_k -> -x_k, quasi-smooth): T1 room = (6 c2.D_O7 + 180 D_O7^3)/24 > 0; T2 triangle: A, spin B, spin C, A-C breaking curve
(>= 2 P1 or genus >= 2, toric face rule), A.B != 0, B.C != 0; T3 D7 tadpole 8 D_O7 - 8A - 2B - 2C effective (toric prime cone mod relations)."""
import json, sys, os, itertools, signal, numpy as np
from scipy.optimize import linprog
src = open('c66_screen.py').read(); exec(src[src.index('import json'):src.index('out = []')].replace("part = int(sys.argv[1]); NP = int(sys.argv[2])", "part, NP = 0, 1"))
G = {}; exec(open('c14_orientifold.py').read().split("out = {'validation'")[0], G)
part, NP = int(sys.argv[1]), int(sys.argv[2])
L = json.load(open(os.path.join(os.environ.get('AEGIS_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))), 'geometry', 'cy_index_v2.json')))['by_hash']
if os.environ.get('SRC'): L = {h: e for h, e in json.load(open('c90_index.json')).items() if h.startswith('w')}   # C90 new folds
import os; ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None
items = [e for e in sorted(L.values(), key=lambda e: (e['hodge'][0] if e.get('hodge') else e['d'], e['hash'])) if ONLY is None or e['hash'] in ONLY][part::NP]
def tadpole(K, prim, R, W):
    A = np.hstack([np.eye(K.shape[0])[:, prim], -R.T])
    return linprog(np.zeros(A.shape[1]), A_eq=A, b_eq=W, bounds=[(0, None)]*len(prim) + [(None, None)]*R.shape[0], method='highs').status == 0
out = []
for e in items:
    w, d = e['weights'], e['d']
    if not os.environ.get('SRC') and (not e.get('hodge') or e['hodge'][0] > 45): continue
    mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
    flips = [k for k in range(5) if G['quasi_smooth']([m for m in mons if m[k] % 2 == 0])[0]]
    if not flips: continue
    signal.alarm(300)
    try:
        cy, pts, ray_of = build(w, d); D = cy.polytope(); e['hodge'] = [int(cy.h11()), int(cy.h21())]
        if e['hodge'][0] > 45: raise StopIteration
        K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); n = K.shape[0]; I = np.eye(n)
        R = (pts[1:].T @ I[1:]).astype(float); prim = list(range(1, n))
        cl = set()   # C84b: rays interior to a 2-face whose dual edge has interior points split into >= 2 disjoint copies (Batyrev): no single stack there
        for f in D.faces(2):
            if len(f.dual_face().interior_points()) >= 1:
                for p in f.interior_points():
                    hit = np.where((pts == np.array(p)).all(1))[0]
                    if len(hit): cl.add(int(hit[0]))
        for k in flips:
            o7 = ray_of[k]; eO = I[o7]; room = (6*float(c2 @ eO) + 180*float(np.einsum('ijk,i,j,k', K, eO, eO, eO)))/24
            rec = dict(hash=e['hash'], weights=w, d=d, hodge=e['hodge'], O7=f'x{k}', room=room, nontoric=int(cy.h11() - (n - 5)))
            if room <= 0: rec['stop'] = 'room'; out.append(rec); continue
            pl = [i for i in range(1, n) if i != o7 and i not in cl]; rec['clusters'] = sorted(cl); kcl = {}
            for f in D.faces(2):
                kk = len(f.dual_face().interior_points()) + 1
                if kk >= 2:
                    for p in f.interior_points():
                        hit = np.where((pts == np.array(p)).all(1))[0]
                        if len(hit): kcl[int(hit[0])] = kk
            spin = [i for i in pl if np.allclose(np.mod(K[i, i, 1:], 2), 0) and all(abs(np.mod(K[i, i, r]/kk, 2)) < 1e-9 for r, kk in kcl.items())]; rec['nspin'] = len(spin)   # C90: copy classes (C89 lesson)
            tri = []
            for A in pl:
                if not tadpole(K, prim, R, 8*eO - 8*I[A]): continue
                for C in spin:
                    if C == A or not np.any(np.abs(K[A, C]) > 1e-9): continue
                    kind, l = curve_kind(D, pts, A, C)
                    if not ((kind == 'P1s' and l >= 2) or (kind == 'irr' and l >= 2)): continue
                    for B in spin:
                        if B in (A, C) or not np.any(np.abs(K[A, B]) > 1e-9) or not np.any(np.abs(K[B, C]) > 1e-9): continue
                        kb, lb = curve_kind(D, pts, B, C)
                        if not (kb == 'irr' and lb >= 1): continue   # H1 Higgs curve genus >= 1
                        if tadpole(K, prim, R, 8*eO - 8*I[A] - 2*I[B] - 2*I[C]): tri.append((int(A), int(B), int(C), kind, int(l)))
            rec['triangles'] = tri[:10]; rec['n_tri'] = len(tri); rec['stop'] = 'PASS' if tri else 'triangle'
            out.append(rec)
    except StopIteration: pass
    except TO: out.append(dict(hash=e['hash'], error='timeout'))
    except Exception as ex: out.append(dict(hash=e['hash'], error=repr(ex)[:120]))
    signal.alarm(0)
    print(e['hash'], e['hodge'], [(r.get('O7'), r.get('stop'), r.get('n_tri')) for r in out if r.get('hash') == e['hash']], flush=True)
json.dump(out, open(f"{os.environ.get('OUTP', 'C84_triangle_')}{part}.json", 'w'), indent=1, default=str)
