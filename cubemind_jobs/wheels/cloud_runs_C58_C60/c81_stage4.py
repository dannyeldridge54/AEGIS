"""C72 stage 4 (C67 battery, per-cluster pairing): full-model checks on each stage-3 passer (same battery as the 467f Pati-Salam, C61f-k):
 (1) D7 tadpole: W = 8 D_O7 - 8 A - 2 B - 2 C (U(4) on invariant A = 4 branes + 4 images; Sp(1) = 2 branes) effective, and W.D_O7 curve even;
 (2) Whitney sector: chiral counts I_AW = int A W F_A (with F_W = 0), and whether a sigma-odd F_W (copy-difference classes, |c| <= 2, half-integers)
     cancels I_AW with int_W F_W^2 <= 0 and budget + cost <= room;  SU(4) anomaly: 2 n_L + 2 n_R + I_AW(F_W) = 0;
 (3) Higgs: B-C curve (Sp x Sp bidoublet needs a non-rational curve or a flux: with F = 0 on a P1, K^1/2 = O(-1) has no sections);
 (4) U(4) antisymmetric 6: I_A count (the 6 of SU(4) is real: harmless) and I_S = 0 (re-checked)."""
import json, sys, glob, numpy as np, itertools; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel
import fold_wheel as fw
assert fw.positive_control()['PASS'], 'E21: positive control failed -- no verdict'
exec(open('c67_inputs.py').read().split("if __name__")[0])
P = [r for f in sorted(glob.glob('C81_stage3_*.json')) for r in json.load(open(f)) if r.get('PASS3')]; out = []
for rec in P:
    d = [e for f in ('C52_scan_0.json', 'C52_scan_1.json') for e in json.load(open(f)) if e['hash'] == rec['hash']][0]['d']
    inp = inputs(rec['weights'], d, int(rec['O7'][1:]), jac=False)
    pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}   # C72 per-cluster
    W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=rec['h21_minus'])
    W.guardrails(); Ke, I, lab, m, S = W.Ke, W.I, W.lab, W.m, W.S; room = W.room()['room']
    f = rec['found']; A, B, C = (lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))); F = np.array(f['F'])
    Wv = 8*I[W.O] - 8*I[A] - 2*I[B] - 2*I[C]
    tad = W.d7_tadpole([(A, 4), (B, 1), (C, 1)])
    even_o7 = bool(np.allclose(np.mod(Ke[W.O] @ Wv, 2), 0))
    IAW0 = float(np.einsum('ijk,i,j,k', Ke, I[A], Wv, F)); nL = float(F @ Ke[A] @ I[B]); nR = float(F @ Ke[A] @ I[C])
    odd = [I[W.cop[(r, a)]] - I[W.cop[(r, b)]] for r in W.CL for a, b in W.pair_of[r]]
    Mrow = np.array([np.einsum('ijk,i,j,k', Ke, I[A], Wv, o) for o in odd]); cols = [j for j in range(len(odd)) if abs(Mrow[j]) > 1e-9][:6]
    best = None
    for step in (1.0, 0.5):
        for cv in itertools.product(np.arange(-2, 2.01, step), repeat=len(cols)):
            c = np.zeros(len(odd)); c[cols] = cv; Fw = c @ np.array(odd) if len(odd) else np.zeros(m)
            if abs(IAW0 - float(Mrow @ c)) > 1e-9: continue
            F2w = float(np.einsum('ijk,i,j,k', Ke, Wv, Fw, Fw)); cost = -0.5*F2w
            if F2w > 1e-9 or f['budget'] + cost > room + 1e-9: continue
            if best is None or cost < best[0]: best = (cost, step)
        if best: break
    bc_meet = bool(np.any(np.abs(Ke[B, C]) > 1e-9)); bc = W.genus_term(B, C) if bc_meet else None
    MF = F @ Ke[A]; Fp = -(F @ S.T); Iaap = ((F - Fp) @ Ke[A]) @ I[A]; IaO = MF @ I[W.O]
    o = dict(hash=rec['hash'], O7=rec['O7'], model=f"U4@D{f['U4']} x Sp(1)L@D{f['SpL']} x Sp(1)R@D{f['SpR']}", budget=f['budget'], room=room,
             d7_tadpole=tad, W_O7_even=even_o7, n_L=nL, n_R=nR, I_AW_F0=IAW0, whitney_flux=best, anomaly_free_with_FW=bool(best) and abs(2*nL + 2*nR) < 1e-9,
             BC_meet=bc_meet, BC_2g2=bc, I_S=float(W.index_SA(A, F)[0]), I_A_sixes=float(W.index_SA(A, F)[1]), degrees=f.get('degrees'))
    o['ALL'] = bool(tad and even_o7 and best and o['anomaly_free_with_FW'] and bc_meet and abs(o['I_S']) < 1e-9)
    out.append(o); print(json.dumps({k_: v for k_, v in o.items()}, default=float), flush=True)
json.dump(out, open('C81_stage4.json', 'w'), indent=1, default=float)
