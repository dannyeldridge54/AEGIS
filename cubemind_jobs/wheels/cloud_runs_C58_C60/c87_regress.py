"""C87 regression: the exact lattice solver must reproduce C72's (old-coefficient) stage-3 pass on 084c x2 and the C81 (corrected) no-pass."""
import json, sys, itertools, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel
exec(open('c67_inputs.py').read().split("if __name__")[0])
rec = json.load(open('C72_stage3_084cfcc067e4.json'))[0]
d = [e for f in ('C52_scan_0.json', 'C52_scan_1.json') for e in json.load(open(f)) if e['hash'] == rec['hash']][0]['d']
inp = inputs(rec['weights'], d, int(rec['O7'][1:]), jac=False)
pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}
W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=rec['h21_minus'])
W.guardrails(); Ke, lab = W.Ke, W.lab; room = W.room()['room']
A, C = lab.index((1, -1)), lab.index((7, -1)); spin = [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, W.o7) and np.allclose(np.mod(Ke[x, x], 2), 0)]
Bs = [b for b in spin if b not in (A, C)]
for cc in (0.5, 1.0):
    tot = dict(solvable=0, quad_window=0); hits = []
    for bits in itertools.product((0, 1), repeat=len(W.odd_half)):
        Bv = W.Bfield(list(bits))
        if not np.allclose(Ke[C] @ Bv, 0, atol=1e-9): continue
        Bok = [b for b in Bs if np.allclose(Ke[b] @ Bv, 0, atol=1e-9)]
        sg, so = W.solve_flux(A, C, Bok, Bv, room, c=cc)
        for k in tot: tot[k] += sg[k]
        hits += [(lab[x['b']][0], x['s'], round(x['budget'], 2)) for x in so if W.jointJ([(A, x['F'])])]
    print('O7C', cc, tot, 'D-term-ok solutions', len(hits), sorted(set(hits), key=lambda t: t[2])[:6])
