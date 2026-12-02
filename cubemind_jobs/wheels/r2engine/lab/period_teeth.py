"""C405 period constants per block: P_K(phi^k v) = chi_K(phi)^k f(K) I(K), I = positive-orthant Gamma integral.
Test (twisted Riemann bilinear): A = P S^{-1} P^T must be proportional to the residue matrix Res_{KK'} = socle coefficient of x^(K+K').
Candidates for f: Fermat (1 - e[+-w]), chain (1 - e[+-w1]) or (1 - e[+-w2]) or products; w_l = weighted degree pieces of K+1."""
import os, sys, itertools, cmath, math; os.environ['SYMPY_GROUND_TYPES'] = 'python'
sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from mpmath import mp, gamma, mpf, mpc, exp, pi
mp.dps = 30
from lattice import Block
from r2sys import algebra as AL
def e(x): return exp(2j * pi * x)
def orthant(exps, K):
    if len(exps) == 1:
        d = exps[0]; return gamma(mpf(K[0] + 1) / d) / d
    a, b = exps; A, B = K
    arg2 = (mpf(B + 1) - mpf(A + 1) / a) / b
    return gamma(mpf(A + 1) / a) / a * gamma(arg2) / b
def test(exps, q, cands):
    blk = Block(exps, q); blk.set_phi(blk.phi_varolin())
    x = sp.symbols('x1:%d' % (len(exps) + 1))
    W = x[0] ** exps[0] * (x[1] if len(exps) == 2 else 1) + (x[1] ** exps[1] if len(exps) == 2 else 0)
    B = AL.block(W, tuple(x), tuple(1 for _ in exps))
    basis = B.basis; mu = blk.mu; assert len(basis) == mu, (len(basis), mu)
    Sinv = np.array(sp.Matrix(blk.S.tolist()).inv().tolist(), dtype=object)
    Res = sp.zeros(mu, mu)
    for i, K in enumerate(basis):
        for j, K2 in enumerate(basis):
            Res[i, j] = B.residue(tuple(a + b for a, b in zip(K, K2)))
    out = {}
    for name, f in cands.items():
        P = []
        for K in basis:
            K1 = [k + 1 for k in K]; th = sum(Fr(a) * g for a, g in zip(K1, blk.phi)) % 1   # character value on phi
            if any(gq == 0 for gq in [orthant_check for orthant_check in [1]]): pass
            try: I = orthant(exps, K)
            except Exception: I = mpf('nan')
            fK = f(K1, exps)
            P.append([e(th) ** k * fK * I for k in range(mu)])
        P = np.array(P, dtype=object)
        A = P.dot(Sinv).dot(P.T)
        # proportionality to Res: ratio on nonzero residue entries constant, and A ~ 0 where Res = 0
        ratios = [complex(A[i, j]) / float(Res[i, j]) for i in range(mu) for j in range(mu) if Res[i, j] != 0]
        zeros = max([abs(complex(A[i, j])) for i in range(mu) for j in range(mu) if Res[i, j] == 0] + [0.0])
        scale = max(abs(r) for r in ratios)
        spread = max(abs(r - ratios[0]) for r in ratios) / scale
        out[name] = (round(spread, 9), round(zeros / scale, 9))
    return out
def w_of(K1, exps):   # weighted pieces: for x^a y + y^b with q_x = (b-1)/(ab), q_y = 1/b: w1 = K1_x q_x-ish (per-variable degrees)
    if len(exps) == 1: return [Fr(K1[0], exps[0])]
    a, b = exps; qx, qy = Fr(b - 1, a * b), Fr(1, b)
    return [Fr(K1[0]) * qx, Fr(K1[1]) * qy]
C = {'none': lambda K1, ex: 1,
     '1-e[+w1]': lambda K1, ex: 1 - e(w_of(K1, ex)[0]), '1-e[-w1]': lambda K1, ex: 1 - e(-w_of(K1, ex)[0]),
     '1-e[+w2]': lambda K1, ex: (1 - e(w_of(K1, ex)[1])) if len(ex) == 2 else 1, '1-e[-w2]': lambda K1, ex: (1 - e(-w_of(K1, ex)[1])) if len(ex) == 2 else 1,
     '1-e[+K1x/a]': lambda K1, ex: 1 - e(Fr(K1[0], ex[0])), '1-e[-K1x/a]': lambda K1, ex: 1 - e(-Fr(K1[0], ex[0]))}
print('Fermat x^5 (control: 1-e[+w1] must pass):', test((5,), (Fr(1, 5),), {k: C[k] for k in ('none', '1-e[+w1]', '1-e[-w1]')}))
print('chain x^2 y + y^3:', test((2, 3), (Fr(1, 3), Fr(1, 3)), C))
print('chain x^4 y + y^15:', test((4, 15), (Fr(7, 30), Fr(1, 15)), C))
