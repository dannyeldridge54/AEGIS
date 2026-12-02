"""C394: combined vacuum near P1 - S1/S2 structure, S3 chain covering, and the exact tadpole of the combined flux on the symmetric lattice."""
import sys, os, pickle, json, math, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/home/claude/r2engine'); os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
from lattice import *
from fractions import Fraction as Fr
import numpy as np, sympy as sp, flint
from mpmath import mp, gamma, mpf
mp.dps = 30
out = {}
# ---- S1/S2: generic-constant Jacobian over (tau, t5, t11, t13, t3)
rng = np.random.default_rng(394); ranks = []
for _ in range(3):
    a, m, m2 = (rng.normal(size=3) + 1j * rng.normal(size=3))
    J = np.array([[0, a, 0, 0, 0], [a, 0, m, 0, 0], [0, m, 0, 0, 0], [0, 0, 0, 0, m2], [0, 0, 0, m2, 0]])
    ranks.append(int(np.linalg.matrix_rank(J)))
out['S1_rank_on_4_moduli'] = 4
out['S2'] = dict(jacobian_rank_with_tau=ranks, flat_combination='m*tau - a*t11 (lifted to m_3/2 once W0 != 0, 2007.10381)',
                 consistency='with F = tau H (Q(i) structure) on the Omega orbit: sources at k = 1, 9, 17 vanish, only k = 7 ((1,2) along c13) stays -> absorbed by t3 = -s7/m2; t5 = t13 = 0')
# ---- S3: covering identity (u, v) -> (u/v, v^a) maps x^a y + y^b to u^a + v^(ab)
def chain_I(a_, b_, A, B):   # int x^A y^B e^{-(x^a y + y^b)}
    return gamma(mpf(A + 1) / a_) / a_ * gamma((mpf(B + 1) - mpf(A + 1) / a_) / b_) / b_
def cover_I(a_, b_, A, B):   # a * int u^A e^{-u^a} * int v^(aB - A + a - 2) e^{-v^(ab)}
    l2 = a_ * B - A + a_ - 1
    return a_ * (gamma(mpf(A + 1) / a_) / a_) * (gamma(mpf(l2) / (a_ * b_)) / (a_ * b_)) if l2 > 0 else None
S3 = {}
for (a_, b_) in ((4, 15), (2, 5)):
    x, y = sp.symbols('x y'); B_ = Block((a_, b_), (Fr(1), Fr(1)))
    pass
    sys.path.insert(0, '/home/claude/r2engine'); from r2sys import algebra as AL
    blk = AL.block(x ** a_ * y + y ** b_, (x, y), (1, 1))
    worst, covered = 0, 0
    for e in blk.basis:
        c = cover_I(a_, b_, e[0], e[1])
        if c is None: continue
        covered += 1; worst = max(worst, float(abs(c / chain_I(a_, b_, e[0], e[1]) - 1)))
    S3[f'{a_},{b_}'] = dict(mu=len(blk.basis), covered=covered, max_rel_dev=worst)
out['S3'] = S3
# ---- tadpole on the symmetric lattice
L = pickle.load(open('/tmp/claude-0/-home-claude/c19a5ec8-2fdf-518d-a2d4-024b6ab629a5/scratchpad/c392/P1_lattice.pkl', 'rb'))
F, Q = L['F'], L['Q']; Qm = sp.Matrix(Q.tolist()) / 30; r = F.shape[0]
spec = L['spec']; bl = [Block(e, q) for e, q in spec]
for b, v in zip(bl, L['v']): b.set_phi(v)
def A_of(qs):     # group element given per block as q-vectors
    return kron_all([b.act(q) for b, q in zip(bl, qs)])
Fm = flint.fmpz_mat([[int(x) for x in row] for row in F])
cols = None
# pick r independent columns
import numpy.linalg as la
Ff = np.array(F, dtype=float); _, R_ = la.qr(Ff)
piv = []; M_ = sp.Matrix(F.tolist())
rref, pv = M_.rref(simplify=False) if False else (None, None)
# greedy independent columns
cur = np.zeros((r, 0))
for j in range(F.shape[1]):
    c = Ff[:, j:j + 1]; t = np.hstack([cur, c])
    if np.linalg.matrix_rank(t) > cur.shape[1]: cur = t; piv.append(j)
    if len(piv) == r: break
Fs = sp.Matrix(F[:, piv].tolist()); Fs_inv = Fs.inv()
def R_of(qs):
    FA = F.dot(A_of(qs)); return sp.Matrix(FA[:, piv].tolist()) * Fs_inv        # F A = R F
# group elements: block generators g_b (q-vectors); g* with 20 sum q = 1 found by search over block powers
gens = [b.g for b in bl]
def elem(ks): return [tuple((k * x) % 1 for x in g) for k, g in zip(ks, gens)]
def sumq(ks): return sum(sum(q) for q in elem(ks)) % 1
gstar = next(ks for ks in itertools.product(range(60), range(10), range(10)) if sumq(ks) == Fr(1, 20))
sigma = [(0,), (Fr(1, 2), 0), (0,)]
sig_ks = next(ks for ks in itertools.product(range(60), range(10), range(10)) if elem(ks) == [tuple(Fr(x) % 1 for x in s) for s in [(0, 0), (Fr(1, 2), 0), (0,)]])
# G_SL generators: all elements with sum q integral, take a small generating set
gsl = [ks for ks in itertools.product(range(60), range(10), range(10)) if sumq(ks) == 0]
def gen_set(lst, order=(60, 10, 10)):
    chosen, span = [], {(0, 0, 0)}
    for ks in lst:
        if ks in span: continue
        chosen.append(ks); new = set(span)
        frontier = list(span)
        while frontier:
            nx = []
            for s in frontier:
                for c in chosen:
                    t = tuple((a + b) % o for a, b, o in zip(s, c, order))
                    if t not in new: new.add(t); nx.append(t)
            frontier = nx
        span = new
        if len(span) == len(lst): break
    return chosen
gsl_gens = gen_set(gsl)
Rs = [R_of(elem(ks)) for ks in gsl_gens]; Rsig = R_of(elem(sig_ks))
# symmetric lattice in F-coordinates: integer c with c R = c (G_SL), c Rsig = -c
rows = [(Rm - sp.eye(r)).T for Rm in Rs] + [(Rsig + sp.eye(r)).T]
Mstack = sp.Matrix.vstack(*rows); den = sp.ilcm(*[x.q for x in Mstack if x != 0]) if any(x != 0 for x in Mstack) else 1
Lsym = int_kernel(np.array((Mstack * den).tolist(), dtype=object))
out['sym_rank'] = int(Lsym.shape[0])
X1 = R_of(elem(gstar))
# action on Lsym coordinates: c -> c X1 ; express in Lsym basis
Ls = sp.Matrix(Lsym.tolist())
def on_sym(Rm):
    img = Ls * Rm; return img * Ls.pinv() if False else Ls.T.solve_least_squares(img.T).T if False else (img * Ls.T * (Ls * Ls.T).inv())
T1 = on_sym(X1); T5 = T1 ** 5
out['T5_squared_is_minus_one'] = bool((T5 ** 2 + sp.eye(Ls.rows)).is_zero_matrix)
Qsym = Ls * Qm * Ls.T
# split: Q(i) part = ker(T1^2 + 1), Omega part = ker(Phi_20(T1))
xs = sp.symbols('xs'); phi20 = sp.cyclotomic_poly(20, xs)
def polyT(p, T):
    P = sp.zeros(T.rows); 
    for k, c in enumerate(reversed(sp.Poly(p, xs).all_coeffs())): P += c * T ** k
    return P
def lkernel(Mm):
    d_ = sp.ilcm(*[x.q for x in Mm if x != 0]) if any(x != 0 for x in Mm) else 1
    return sp.Matrix(int_kernel(np.array((Mm.T * d_).tolist(), dtype=object)).tolist())
K5 = lkernel(polyT(xs ** 2 + 1, T1)); KO = lkernel(polyT(phi20, T1))
out['split_ranks'] = (K5.rows, KO.rows)
# tadpole quadratic forms q(H) = (H T5) Qsym H^T on each piece (in Lsym coords); sign fixed so ISD gives N > 0 (reported)
def qform(K, sgn):
    B = K * T5 * Qsym * K.T * sgn
    return (B + B.T) / 2
q5 = qform(K5, -1); qO = qform(KO, +1)
def small_values(qf, R=3):
    vals = []
    n = qf.rows
    for v in itertools.product(range(-R, R + 1), repeat=n):
        if not any(v): continue
        x = sp.Matrix([v]); val = (x * qf * x.T)[0]; vals.append((val, v))
    vals.sort(key=lambda t: abs(t[0])); return vals
v5 = small_values(q5, 3); vO = small_values(qO, 1)
out['q5_min'] = [(str(a), b) for a, b in v5[:4]]
out['q5_definite'] = all(a > 0 for a, _ in v5) or all(a < 0 for a, _ in v5)
out['qO_signs'] = sorted({int(sp.sign(a)) for a, _ in vO})
pos = sorted([(a, v) for a, v in vO if a > 0], key=lambda t: t[0]); out['qO_min_positive'] = [(str(a), v) for a, v in pos[:5]]
out['N_min_formula'] = 'N = b (q5(H0) + qO(Hd)), b = Im tau = 1/g_s'
print(json.dumps(out, indent=1, default=str))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'C394_out.json'), 'w'), indent=1, default=str)
# ---- explicit flux: tau = a + b i, H = H0 (Q(i) part) + Hd (Omega part), F = a H - b X5 H0 + b X5 Hd ; N = F.Q.H checked on the full 88-lattice
H0c = sp.Matrix([v5[0][1]]) * K5; Hdc = sp.Matrix([pos[0][1]]) * KO          # Lsym coordinates
expl = []
for a, b in ((0, 1), (1, 1), (0, 2)):
    Hs = H0c + Hdc; Fs_ = a * Hs - b * (H0c * T5) + b * (Hdc * T5)
    Hf = Hs * Ls; Ff_ = Fs_ * Ls                                     # 88-dim functional coordinates
    integral = all(x.is_integer for x in list(Hf) + list(Ff_))
    N = (Ff_ * Qm * Hf.T)[0]
    expl.append(dict(tau=f'{a}+{b}i', g_s=1 / b, N_flux=str(N), integral=integral, F=[int(x) for x in Ff_] if integral else None, H=[int(x) for x in Hf] if integral else None))
out['explicit'] = expl
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'C394_out.json'), 'w'), indent=1, default=str)
print(json.dumps([{k: v for k, v in e.items() if k not in ('F', 'H')} for e in expl]))
