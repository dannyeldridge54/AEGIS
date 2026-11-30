"""C85 design wheel: make a fold that fits, then test it. Moves on Delta* (reflexive, so every candidate is a genuine CY): add p_a + p_b (toric blow-up
of the stratum where D_a, D_b meet) or drop a vertex; keep reflexive, h11 <= 45. Score = compass loss on the needs ladder (C83/C84), toric ring:
 L0 involution proxy (x_k -> -x_k: for every other ray j an even-in-x_k monomial avoids x_j)  L1 room > 0  L2 triangle (A, spin B, spin C; A-C breaking; B meets A, C; tadpole)
 L3 flux (corrected index, O7C = 1): F = D_A/2 + L, |n| <= 2 on <= 8 generators, I_S = 0, F^2 < 0, n_R = -+3 on C and n_L = +-3 on B, 4(-F^2/2) + 5 <= room.
Beam search (width W, depth Dp) from seeds; best designs go to the refined stage-3/4 battery (PREREG C81)."""
import json, sys, itertools, signal, numpy as np, os
from scipy.optimize import linprog
src = open('c66_screen.py').read(); exec(src[src.index('import json'):src.index('out = []')].replace("part = int(sys.argv[1]); NP = int(sys.argv[2])", "part, NP = 0, 1"))
sys.path.insert(0, '/home/claude/wheels'); import fold_wheel as fw; assert fw.positive_control()['PASS']
def tadpole(K, prim, R, W):
    A = np.hstack([np.eye(K.shape[0])[:, prim], -R.T])
    return linprog(np.zeros(A.shape[1]), A_eq=A, b_eq=W, bounds=[(0, None)]*len(prim) + [(None, None)]*R.shape[0], method='highs').status == 0
def evaluate(vstar, tmax=240):
    signal.alarm(tmax)
    try:
        P = Polytope(vstar)
        if not P.is_reflexive(): return dict(loss=99, why='not reflexive')
        cy = P.triangulate().get_cy(); h11, h21 = cy.h11(), cy.h21()
        if h11 > 45: return dict(loss=98, why='h11 > 45', hodge=[h11, h21])
        pts = np.array(cy.triangulation().points()); D = P; n = len(pts)
        K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); I = np.eye(n)
        R = (pts[1:].T @ I[1:]).astype(float); prim = list(range(1, n))
        mons = np.array(P.dual().points()); ex = mons @ pts[1:].T + 1      # exponent of x_j in each monomial (Batyrev)
        cl = set()
        for f in D.faces(2):
            if len(f.dual_face().interior_points()) >= 1:
                for p in f.interior_points():
                    hit = np.where((pts == np.array(p)).all(1))[0]
                    if len(hit): cl.add(int(hit[0]))
        best = dict(loss=50, hodge=[h11, h21], why='no involution')
        for k in range(1, n):
            ev = ex[ex[:, k - 1] % 2 == 0]
            if not all((ev[:, j] == 0).any() for j in range(n - 1) if j != k - 1): continue   # L0 proxy (base locus contains no divisor)
            eO = I[k]; room = (6*float(c2 @ eO) + 180*float(np.einsum('ijk,i,j,k', K, eO, eO, eO)))/24
            rec = dict(hodge=[h11, h21], O7=k, room=room, loss=40 - min(room, 0)/10)
            if room > 0:
                rec['loss'] = 30 - min(room, 100)/20
                pl = [i for i in range(1, n) if i != k and i not in cl]; spin = [i for i in pl if np.allclose(np.mod(K[i, i, 1:], 2), 0)]
                tri = []
                for A in pl:
                    if not tadpole(K, prim, R, 8*eO - 8*I[A]): continue
                    for C in spin:
                        if C == A or not np.any(np.abs(K[A, C]) > 1e-9): continue
                        kind, l = curve_kind(D, pts, A, C)
                        if not ((kind == 'P1s' and l >= 2) or (kind == 'irr' and l >= 2)): continue
                        for B in spin:
                            if B in (A, C) or not np.any(np.abs(K[A, B]) > 1e-9) or not np.any(np.abs(K[B, C]) > 1e-9): continue
                            if tadpole(K, prim, R, 8*eO - 8*I[A] - 2*I[B] - 2*I[C]): tri.append((A, B, C, kind, l))
                rec['n_tri'] = len(tri)
                if tri:
                    rec['loss'] = 20 - min(len(tri), 10)/5 - min(room, 100)/50; flux = []
                    for A, B, C, kind, l in tri[:12]:
                        sel, Rr = [], []
                        for j in range(1, n):
                            rr = K[A, j]
                            if np.linalg.matrix_rank(np.array(Rr + [rr]), 1e-8) > len(Rr): Rr.append(rr); sel.append(I[j])
                        G = np.array(sel[:8]); Cf = np.array(list(itertools.product(range(-2, 3), repeat=len(G))), float)
                        F = Cf @ G + 0.5*I[A]; MF = F @ K[A]; F2 = np.einsum('ij,ij->i', MF, F)
                        IS, _ = fw.sa_index(K, I[A], eO, F, -F)
                        nR, nL = MF @ I[C], MF @ I[B]
                        ok = (np.abs(IS) < 1e-9) & (F2 < -1e-9) & (np.abs(np.abs(nR) - 3) < 1e-9) & (np.abs(nL + nR) < 1e-9) & (4*(-0.5*F2) + 5 <= room)
                        rec.setdefault('gate', {}); g = rec['gate']
                        g['IS0'] = g.get('IS0', 0) + int((np.abs(IS) < 1e-9).sum()); g['nR3'] = g.get('nR3', 0) + int(((np.abs(IS) < 1e-9) & (np.abs(np.abs(nR) - 3) < 1e-9)).sum())
                        if ok.any(): flux.append(dict(A=int(A), B=int(B), C=int(C), curve=[kind, int(l)], budget=float((4*(-0.5*F2[ok]) + 5).min())))
                    rec['flux'] = flux[:5]
                    if flux: rec['loss'] = 5 - min(room - min(x['budget'] for x in flux), 50)/50
                    else: rec['loss'] = 15 - min(rec.get('gate', {}).get('nR3', 0), 100)/100 - min(rec.get('gate', {}).get('IS0', 0), 1000)/1000
            if rec['loss'] < best['loss']: best = rec
        return best
    except TO: return dict(loss=97, why='timeout')
    except Exception as ex: return dict(loss=96, why=repr(ex)[:100])
    finally: signal.alarm(0)
def moves(vstar):
    V = [tuple(v) for v in np.array(Polytope(vstar).vertices())]; out = []
    for a, b in itertools.combinations(range(len(V)), 2):
        q = tuple(np.array(V[a]) + np.array(V[b]))
        if any(q == v for v in V): continue
        out.append(('add', V + [q]))
    for a in range(len(V)): out.append(('drop', V[:a] + V[a + 1:]))
    return out
if __name__ == '__main__':
    W, Dp = int(os.environ.get('W', 3)), int(os.environ.get('DEPTH', 3)); seeds = json.load(open(sys.argv[1])); log = open('C85_design_log.jsonl', 'a')
    beam = []
    for s in seeds:
        cy, pts, ray_of = build(s['weights'], s['d']); vs = [tuple(map(int, v)) for v in np.array(cy.polytope().vertices())]
        r = evaluate(vs); r.update(seed=s['hash'], path=[]); beam.append((r['loss'], vs, r)); print('seed', s['hash'], {k: r.get(k) for k in ('loss', 'hodge', 'room', 'n_tri', 'flux', 'gate')}, flush=True)
    seen = set(); best_all = sorted(beam, key=lambda t: t[0])[0]
    for depth in range(Dp):
        cand = []
        for loss, vs, r in sorted(beam, key=lambda t: t[0])[:W]:
            for mv, nv in moves(vs):
                key = tuple(sorted(nv))
                if key in seen: continue
                seen.add(key); rr = evaluate(nv); rr.update(seed=r['seed'], path=r['path'] + [mv]); cand.append((rr['loss'], nv, rr))
                log.write(json.dumps(dict(depth=depth + 1, loss=rr['loss'], vstar=[list(map(int, v)) for v in nv], **{k: rr.get(k) for k in ('seed', 'path', 'hodge', 'O7', 'room', 'n_tri', 'gate', 'flux', 'why')}), default=str) + '\n'); log.flush()
        beam = sorted(cand, key=lambda t: t[0])[:W] or beam
        if beam[0][0] < best_all[0]: best_all = beam[0]
        print('depth', depth + 1, 'evaluated', len(cand), 'best', [(round(t[0], 3), t[2].get('hodge'), t[2].get('room'), t[2].get('n_tri'), bool(t[2].get('flux'))) for t in beam], flush=True)
        if best_all[0] < 5: break
    json.dump(dict(loss=best_all[0], vstar=[list(map(int, v)) for v in best_all[1]], **{k: v for k, v in best_all[2].items()}), open('C85_best.json', 'w'), indent=1, default=str)
    print('BEST', best_all[0], {k: best_all[2].get(k) for k in ('seed', 'path', 'hodge', 'O7', 'room', 'n_tri', 'flux', 'gate')})
