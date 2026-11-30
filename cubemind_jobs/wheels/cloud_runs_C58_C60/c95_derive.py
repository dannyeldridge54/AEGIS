"""C95 derivations on the wheel's cached rings.
(1) Higgs doublet count, restriction-parity formula: for spin B, C and Sigma = B∩C, the theta characteristic theta = M|_Sigma with 2M = K_S + Sigma on S = B,
    M = (B + C)/2 restricted. From 0 -> K_S - M -> M -> theta -> 0 and Serre duality, h0(theta) = chi(S, M) mod 2 when the connecting form is skew (Mumford/Atiyah).
    chi(S, M) = chi(O_S) + 1/2 M.(M - K_S) = (2B^3 + c2.B)/12 + (B C^2 - B^3)/8. Self-check: the same parity from S = C. Generic count = parity (0 or 1).
(2) Hidden scale on fold 45: SU(N) on clean cycle H with alpha_h^-1(M_s) = tau_H = (vol H / vol B) tau_B, tau_B = alpha_L^-1(M_s) = 40.8 (C94);
    pure SYM: Lambda/M_s = exp(-2 pi tau_H / (3N)); lightest glueball ~ 7 Lambda.
(3) Thread coupling b for hidden-glueball DM, m_DM ~ Lambda: b = d ln m / d phi. Branch V (thread = volume modulus, tau_H fixed): m ~ M_s ~ Vol^-1/2,
    phi = sqrt(2/3) ln Vol -> b = -sqrt(3/8) = -0.612. Branch F (thread = a fibre modulus t1 with K3/T4 divisor D_f, D_f^2 = 0): b from d tau_H / d tau_f at the D-term point."""
import json, glob, pickle, sys, itertools, math, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog
from fold_wheel import FoldWheel
S4 = {(r['hash'], r['O7']): r for r in json.load(open('C90_stage4.json')) if r['ALL']}
S3 = {(r['hash'], r['O7']): r for f in glob.glob('C90s3_*.json') for r in json.load(open(f)) if r.get('PASS3')}
out = {}
t3 = lambda K, a, b, c: float(np.einsum('ijk,i,j,k', K, a, b, c))
for key in S4:
    c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
    f = S3[key]['found']; lab, Ke, I = W.lab, W.Ke, W.I; c2 = W.c2e
    Bv, Cv = I[lab.index((f['SpL'], -1))], I[lab.index((f['SpR'], -1))]
    def chiM(S, T): return (2*t3(Ke, S, S, S) + float(c2 @ S))/12 + (t3(Ke, S, T, T) - t3(Ke, S, S, S))/8
    xB, xC = chiM(Bv, Cv), chiM(Cv, Bv); g = t3(Ke, Bv, Cv, Bv + Cv)/2 + 1
    par = int(round(xB)) % 2 if abs(xB - round(xB)) < 1e-9 else None; parC = int(round(xC)) % 2 if abs(xC - round(xC)) < 1e-9 else None
    out[f'{key[0]}:{key[1]}'] = dict(genus=g, chiM_S=xB, chiM_SC=xC, parity=par, parity_check=parC, consistent=(par == parC), higgs_pairs_generic=par)
    print(key[0], key[1], 'genus', g, 'chi(S,M) from B', xB, 'from C', xC, '-> parity', par, '/', parC)
json.dump(out, open('C95_higgs_parity.json', 'w'), indent=1)
print('--- validity: theta = M|_Sigma with M = (B + C)/2 on S needs the OTHER divisor even on S (C.B.X even for all X when S = B) ---')
for key in S4:
    c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
    f = S3[key]['found']; lab, Ke = W.lab, W.Ke; b, cc = lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))
    evenC_on_B = bool(np.allclose(np.mod(Ke[b, cc], 2), 0)); r = out[f'{key[0]}:{key[1]}']
    r['valid_from_B'] = evenC_on_B; r['valid_from_C'] = evenC_on_B   # C|_B even <=> B|_C even: both are the class Ke[b, c, X] mod 2
    print(key[0], key[1], 'B.C.X all even:', evenC_on_B, '-> parity', r['parity'] if evenC_on_B else 'formula not applicable')
json.dump(out, open('C95_higgs_parity.json', 'w'), indent=1)
