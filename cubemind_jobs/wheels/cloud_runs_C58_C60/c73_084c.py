"""C73: fold 084c stage-4 scan over every Sp(1)_L choice B for the stage-3 pair A=D1 (U4), C=D7 (Sp(1)_R, genus-2 A-C curve).
Tadpole and B-C meeting depend only on (A,B,C); then search F for n_L = -n_R = +-3 on that B with budget + Whitney cost <= room."""
import json, sys, itertools, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel
exec(open('c67_inputs.py').read().split("if __name__")[0])
rec = json.load(open('C72_stage3_084cfcc067e4.json'))[0]
d = [e for f in ('C52_scan_0.json', 'C52_scan_1.json') for e in json.load(open(f)) if e['hash'] == rec['hash']][0]['d']
inp = inputs(rec['weights'], d, int(rec['O7'][1:]), jac=False)
pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}
W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=rec['h21_minus'])
W.guardrails(); Ke, I, lab, m = W.Ke, W.I, W.lab, W.m; room = W.room()['room']
pl = [x for x, (r, kk) in enumerate(lab) if kk == -1 and r not in (0, W.o7)]
spin = [x for x in pl if np.allclose(np.mod(Ke[x, x], 2), 0)]
A, C = lab.index((1, -1)), lab.index((7, -1))
print('room', room, 'bulk', W.bulk, 'spin', [lab[x][0] for x in spin])
print('A,C alone tadpole:', W.d7_tadpole([(A, 4), (C, 1)]), ' A alone:', W.d7_tadpole([(A, 4)]))
for b in spin:
    if b in (A, C): continue
    t = W.d7_tadpole([(A, 4), (b, 1), (C, 1)]); meet = bool(np.any(np.abs(Ke[b, C]) > 1e-9))
    g = W.genus_term(b, C) if meet else None; ab = bool(np.any(np.abs(Ke[A, b]) > 1e-9))
    print(f"B=D{lab[b][0]}  tadpole {t}  B-C meet {meet} 2g-2 {g}  A-B meet {ab}")
