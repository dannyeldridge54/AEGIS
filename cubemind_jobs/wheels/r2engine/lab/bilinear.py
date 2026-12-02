"""C406 E1: twisted Riemann bilinear relation on block lattices. A_{KK'} = sum_ij P_K(e_i) M_ij P*_K'(e_j) must be proportional to the residue
matrix Res_{KK'} (socle coefficient of x^{K+K'}). P = e^{-W} periods over the Varolin basis e_i = phi^i v; P* = e^{+W} periods over the rotated
basis (x -> e^{i pi q} x maps e^{+W} to e^{-W}: P*_K = e^{i pi deg(K+1)} x [same character structure]). Scan pairing M and phase conventions."""
import os, sys, itertools; os.environ['SYMPY_GROUND_TYPES'] = 'python'
sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from mpmath import mp, gamma, mpf, exp, pi
mp.dps = 90
EPS = mpf('1e-45')   # C406: regulator x^K -> x^K y^EPS; a valid thimble phase cancels the Gamma pole, giving a finite limit
from lattice import Block
from r2sys import algebra as AL
def e(x): return exp(2j * pi * x)
def orthant(exps, K):
    if len(exps) == 1: return gamma(mpf(K[0] + 1) / exps[0]) / exps[0]
    a, b = exps; A, B = K
    return gamma(mpf(A + 1) / a) / a * gamma((mpf(B + 1) + EPS - mpf(A + 1) / a) / b) / b
def eta(K, exps):
    a, b = exps; return (mpf(K[1] + 1) + EPS - mpf(K[0] + 1) / a) / b
def setup(exps, q):
    blk = Block(exps, q); blk.set_phi(blk.phi_varolin())
    x = sp.symbols('x1:%d' % (len(exps) + 1))
    W = x[0] ** exps[0] * (x[1] if len(exps) == 2 else 1) + (x[1] ** exps[1] if len(exps) == 2 else 0)
    B = AL.block(W, tuple(x), tuple(1 for _ in exps)); basis = B.basis
    Res = np.array([[float(B.residue(tuple(a + b for a, b in zip(K, K2)))) for K2 in basis] for K in basis])
    S = sp.Matrix(blk.S.tolist())
    return blk, basis, Res, {'S^-1': np.array(S.inv().tolist(), dtype=object), 'S^-T': np.array(S.inv().T.tolist(), dtype=object),
                             'S^-1 - (-1)^n S^-T': np.array((S.inv() - (-1) ** len(exps) * S.inv().T).tolist(), dtype=object)}
def score(A, Res):
    nz = [(i, j) for i in range(Res.shape[0]) for j in range(Res.shape[1]) if abs(Res[i, j]) > 1e-12]
    r = [complex(A[i, j]) / Res[i, j] for i, j in nz]; s = max(abs(x) for x in r)
    if s < 1e-30: return 9.0, 9.0
    spread = max(abs(x - r[0]) for x in r) / s
    off = max([abs(complex(A[i, j])) for i in range(Res.shape[0]) for j in range(Res.shape[1]) if abs(Res[i, j]) <= 1e-12] + [0.0]) / s
    return float(spread), float(off)
def run(exps, q, fcands):
    blk, basis, Res, Ms = setup(exps, q); mu = blk.mu; res = []
    deg = lambda K: sum(Fr(k + 1) * qq for k, qq in zip(K, q))
    for fname, f in fcands.items():
        P = np.array([[e(sum(Fr(k + 1) * g for k, g in zip(K, blk.phi)) % 1) ** i * f(K, exps) * orthant(exps, K) for i in range(mu)] for K in basis], dtype=object)
        for sgn in (+1, -1, 0):
            Pd = np.array([[P[a, i] * (e(sgn * deg(K) / 2) if sgn else 1) for i in range(mu)] for a, K in enumerate(basis)], dtype=object)
            for mname, M in Ms.items():
                sp_, off = score(P.dot(M).dot(Pd.T), Res); res.append((sp_, off, fname, sgn, mname))
    res.sort(); return res[:4]
def w(K, exps):   # per-variable degree pieces of K+1 for x^a y + y^b (q_x = (b-1)/(ab), q_y = 1/b) or Fermat
    if len(exps) == 1: return [Fr(K[0] + 1, exps[0])]
    a, b = exps; return [Fr(K[0] + 1) * Fr(b - 1, a * b), Fr(K[1] + 1, b)]
F1 = {'1-e[l/d]': lambda K, ex: 1 - e(w(K, ex)[0]), '1-e[-l/d]': lambda K, ex: 1 - e(-w(K, ex)[0]), 'none': lambda K, ex: 1}
print('Fermat x^5:', run((5,), (Fr(1, 5),), F1))
print('Fermat x^7:', run((7,), (Fr(1, 7),), F1))
F2 = {'none': lambda K, ex: 1, '1-e[+w2]': lambda K, ex: 1 - e(w(K, ex)[1]), '1-e[-w2]': lambda K, ex: 1 - e(-w(K, ex)[1]),
      '1-e[+w1]': lambda K, ex: 1 - e(w(K, ex)[0]), '1-e[-w1]': lambda K, ex: 1 - e(-w(K, ex)[0]),
      '(1-e[+w1])(1-e[+w2])': lambda K, ex: (1 - e(w(K, ex)[0])) * (1 - e(w(K, ex)[1])),
      '1-e[eta]': lambda K, ex: 1 - e(eta(K, ex)), '(1-e[eta])(1-e[(A+1)/a])': lambda K, ex: (1 - e(eta(K, ex))) * (1 - e(mpf(K[0] + 1) / ex[0])),
      '(1-e[eta])(1-e[-(A+1)/a])': lambda K, ex: (1 - e(eta(K, ex))) * (1 - e(-mpf(K[0] + 1) / ex[0])),
      '1-e[+(K1x)/a]': lambda K, ex: 1 - e(Fr(K[0] + 1, ex[0])), '1-e[-(K1x)/a]': lambda K, ex: 1 - e(-Fr(K[0] + 1, ex[0]))}
print('chain x^2 y + y^3:', run((2, 3), (Fr(1, 3), Fr(1, 3)), F2))
print('chain x^3 y + y^4:', run((3, 4), (Fr(1, 4), Fr(1, 4)), F2))
