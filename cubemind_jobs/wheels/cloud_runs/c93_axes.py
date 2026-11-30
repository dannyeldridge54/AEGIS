import os
"""C93: per-candidate inputs for the new wheel axes (cached rings, no rebuild).
 U(1)_4 Stuckelberg: the U(1) of U(4)@A (invariant A, image on A) couples to sigma-even axions through int D_A ^ F_A ^ omega; massive iff that vector is nonzero.
 -> baryon number survives as a perturbative global symmetry (Ibanez-Uranga): dim-6 proton decay absent perturbatively.
 Higgs: B∩C genus g; with F = 0 on spin B, C the doublet count is h0(Sigma, K^1/2) for the induced theta characteristic: generically = its parity (0 or 1).
 Parity not yet derived -> recorded as unknown (-1)."""
import json, glob, pickle, sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fold_wheel import FoldWheel
S4 = {(r['hash'], r['O7']): r for r in json.load(open('C90_stage4.json')) if r['ALL']}
S3 = {(r['hash'], r['O7']): r for f in glob.glob('C90s3_*.json') for r in json.load(open(f)) if r.get('PASS3')}
SF = {(r['hash'], r['O7']): r for r in json.load(open('C92_scalar_fit.json'))}
out = []
for key in S4:
    c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
    f = S3[key]['found']; lab, Ke, I = W.lab, W.Ke, W.I
    A, B, C = (lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))); F = np.array(f['F'])
    v = (F @ Ke[A]) @ ((I + W.S)/2)          # couplings to sigma-even classes
    sf = SF.get(key, {})
    o = dict(hash=key[0], O7=key[1], u1B_massive=bool(np.any(np.abs(v) > 1e-9)), higgs_genus=float(W.genus_term(B, C))/2 + 1, higgs_parity=-1,
             hidden_clean=len(sf.get('hidden_clean', [])), kin_mix_tree_zero=bool(sf.get('hidden_clean')), M_PS_window=sf.get('M_PS_window'))
    out.append(o); print(o)
json.dump(out, open('C93_axes.json', 'w'), indent=1, default=float)
