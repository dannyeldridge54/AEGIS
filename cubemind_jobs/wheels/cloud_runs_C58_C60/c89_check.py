"""C89: the design evaluator (toric) finds a Higgs-capable triangle + flux on 90221 x2 (A=pt4, B=pt2, C=pt9) that the refined wheel closed. Check it gate by gate in the refined ring."""
import json, sys, itertools, numpy as np; sys.path.insert(0, '/home/claude/wheels')
exec(open('c85_design.py').read().split("if __name__")[0])
from fold_wheel import FoldWheel
exec(open('c67_inputs.py').read().split("if __name__")[0])
s = json.load(open('c89_seed_9022.json'))[0]; cy, pts, ray_of = build(s['weights'], s['d'])
rec = json.load(open('C87_r0_90221f256e1c_x2.json'))[0]
inp = inputs(s['weights'], s['d'], 2, jac=False)
pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}
W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=rec['h21_minus']); W.guardrails()
cpts = np.array(W.cy.triangulation().points()) if hasattr(W, 'cy') else None
print('o7_ray (refined)', W.o7, 'clusters', inp['clusters'])
def lab_of(p):   # map toric point (from build) to refined label via coordinates
    hit = np.where((cpts == pts[p]).all(1))[0]; r = int(hit[0]) if len(hit) else None
    return r, (W.lab.index((r, -1)) if r is not None and (r, -1) in W.lab else None)
for nm, p in (('A', 4), ('B', 2), ('C', 9), ('O7', 1)): print(nm, 'toric pt', p, '-> refined ray/label', lab_of(p))
A, B, C = lab_of(4)[1], lab_of(2)[1], lab_of(9)[1]; Ke = W.Ke
if None in (A, B, C): sys.exit('a stack sits on a split cluster ray in the refined ring')
spin = lambda x: bool(np.allclose(np.mod(Ke[x, x], 2), 0))
print('spin B, C:', spin(B), spin(C), ' tadpoles A / AC / ABC:', W.d7_tadpole([(A, 4)]), W.d7_tadpole([(A, 4), (C, 1)]), W.d7_tadpole([(A, 4), (B, 1), (C, 1)]))
print('2g-2: A-C', W.genus_term(A, C), ' B-C', W.genus_term(B, C), ' A-B meet', bool(np.any(np.abs(Ke[A, B]) > 1e-9)))
room = W.room()['room']; tot = dict(solvable=0, quad_window=0); n = 0
for bits in itertools.product((0, 1), repeat=len(W.odd_half)):
    Bv = W.Bfield(list(bits))
    if not (np.allclose(Ke[C] @ Bv, 0) and np.allclose(Ke[B] @ Bv, 0)): continue
    sg, so = W.solve_flux(A, C, [B], Bv, room, kbox=2, kdim=9); n += 1
    for k in tot: tot[k] += sg[k]
print('B-field classes ok', n, 'flux', tot)
odd = [(W.lab[j], Ke[C, C, j]) for j in range(W.m) if abs(np.mod(Ke[C, C, j], 2)) > 1e-9]
print('D9 non-spin because D9.D9.X odd for X =', odd)
print('copies meeting D9:', [(W.lab[j], Ke[C, C, j], Ke[C, A, j], Ke[C, B, j]) for j in range(W.m) if W.lab[j][1] >= 0 and np.any(np.abs(Ke[C, j]) > 1e-9)])
print('--- weave: Sp(1)_R on a recombined divisor D9 + sum of copies (class must be spin, sigma-invariant, effective) ---')
cops = [j for j in range(W.m) if W.lab[j][0] in (13, 16) and W.lab[j][1] >= 0]
t3 = lambda x, y, z: float(np.einsum('ijk,i,j,k', Ke, x, y, z))
from scipy.optimize import linprog
for bits in itertools.product((0, 1), repeat=len(cops)):
    Cv = W.I[C] + sum(b*W.I[j] for b, j in zip(bits, cops))
    sp_ = all(abs(np.mod(t3(Cv, Cv, W.I[x]), 2)) < 1e-9 for x in range(W.m))
    inv = np.allclose(W.S @ Cv, Cv) or np.allclose(Cv @ W.S.T, Cv)
    Wt = 8*W.I[W.O] - 4*(W.I[A] + W.I[W.sig[A]]) - (W.I[B] + W.I[W.sig[B]]) - (Cv + W.S @ Cv)
    if not hasattr(W, '_R'): W.guardrails()
    Aeq = np.hstack([W.I[:, W.prime], -W._R.T]); tad = linprog(np.zeros(Aeq.shape[1]), A_eq=Aeq, b_eq=Wt, bounds=[(0, None)]*len(W.prime) + [(None, None)]*W._R.shape[0], method='highs').status == 0
    g_BC = t3(W.I[B], Cv, W.I[B] + Cv); g_AC = t3(W.I[A], Cv, W.I[A] + Cv)
    print(bits, 'spin', sp_, 'sigma-inv', inv, 'tadpole', tad, '2g-2 B-C', g_BC, 'A-C', g_AC, 'n.B.C meet', bool(abs(t3(W.I[B], Cv, W.I[A] + W.I[B])) > 1e-9 or np.any(np.abs(np.einsum('ijk,i,j->k', Ke, W.I[B], Cv)) > 1e-9)))
