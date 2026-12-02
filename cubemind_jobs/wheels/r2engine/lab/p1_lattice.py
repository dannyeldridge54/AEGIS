"""P1 cycle lattice through the checkpoint layer: computed once (~11 min), afterwards resumed in seconds after probes.
Probes: (1) shape 88 x 2484; (2) 4 random rows are J-invariant (f J = f, exact); (3) Q antisymmetric on a random 6x6 block;
(4) one entry of Q recomputed from scratch (f_i L^-T f_j)."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
from fractions import Fraction as Fr
import numpy as np, flint
from lattice import Block, kron_all, invariant_functionals
from r2sys.checkpoint import stage

SPEC = [((4, 15), (Fr(7, 30), Fr(2, 30))), ((2, 5), (Fr(12, 30), Fr(6, 30))), ((10,), (Fr(3, 30),))]


def blocks():
    bl = [Block(e, q) for e, q in SPEC]
    for b in bl: b.set_phi(b.phi_varolin())
    return bl


def Linv_T(bl):
    return kron_all([np.array(flint.fmpz_mat([[int(x) for x in row] for row in b.S]).inv().tolist(), dtype=object) for b in bl]).T


def compute():
    bl = blocks(); Jm = kron_all([b.act(b.J) for b in bl])
    F = invariant_functionals([Jm], [1]); Q = F.dot(Linv_T(bl)).dot(F.T)
    return dict(F=F, Q=Q, d=30, spec=SPEC, v=[b.v for b in bl])


import lattice as _lat
compute.deps = (_lat,)


def probes():
    """Freivalds-style whole-matrix probes: one random integer vector tests every entry at once (a wrong entry escapes with prob ~1e-9)."""
    bl = blocks(); Jm = kron_all([b.act(b.J) for b in bl]); LT = Linv_T(bl); rnd = random.Random()
    def p_shape(r): return r['F'].shape == (88, 2484), f"shape {r['F'].shape}"
    def p_inv(r):
        v = np.array([rnd.randrange(-10**9, 10**9) for _ in range(r['F'].shape[1])], dtype=object)
        return (r['F'].dot(Jm.dot(v)) == r['F'].dot(v)).all(), 'F J = F (random projection)'
    def p_anti(r): return (r['Q'] + r['Q'].T == 0).all(), 'Q antisymmetric (full)'
    def p_Q(r):
        w = np.array([rnd.randrange(-10**9, 10**9) for _ in range(r['Q'].shape[0])], dtype=object)
        return (r['Q'].dot(w) == r['F'].dot(LT.dot(r['F'].T.dot(w)))).all(), 'Q = F L^-T F^T (random projection)'
    return [p_shape, p_inv, p_anti, p_Q]


def get():
    return stage('P1_lattice', dict(spec=[(e, [str(x) for x in q]) for e, q in SPEC], phi='varolin'), compute, probes())


if __name__ == '__main__':
    r = get(); print('rank', r['F'].shape[0])
