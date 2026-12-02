"""LG orbifold W/<J> chiral ring for weighted CY hypersurfaces: (c,c) states (q_L, q_R) per sector J^k.
Sector h = J^k: theta_i = {k q_i}; fixed fields F (theta = 0); ground state (q_L, q_R) = (sum_{i not in F} (theta_i - q_i), sum_{i not in F} (1 - theta_i - q_i));
states = ground (x) Milnor ring of W|_F (adds (sum a q, sum a q)); J-projection: keep integral (q_L, q_R) (convention to be calibrated by controls).
h21 = #(1,1), h11 = #(1,2)."""
import os
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
import sys, itertools
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import interior as R

def milnor_basis(Wf, vars_, weights_d):
    """monomial basis of the Milnor ring of Wf in vars_ (exponents), with q-degree (Fractions); Wf may split in blocks - use Groebner directly"""
    if not vars_: return [((), Fr(0))]
    J = [sp.diff(Wf, v) for v in vars_]
    G = sp.groebner(J, *vars_, order='grevlex')
    lead = [sp.Poly(g, *vars_).monoms(order='grevlex')[0] for g in G.exprs]
    bound = []
    for i in range(len(vars_)):
        pure = [l[i] for l in lead if all(l[k] == 0 for k in range(len(vars_)) if k != i)]
        bound.append(min(pure) if pure else 60)
    out = []
    for e in itertools.product(*[range(b) for b in bound]):
        if not any(all(e[i] >= l[i] for i in range(len(e))) for l in lead):
            out.append((e, sum(Fr(a) * q for a, q in zip(e, weights_d))))
    return out

def states(Wexpr, xs, w, d):
    q = [Fr(wi, d) for wi in w]; out = []
    for k in range(d):
        th = [(k * qi) % 1 for qi in q]; F = [i for i in range(len(xs)) if th[i] == 0]
        qL0 = sum(th[i] - q[i] for i in range(len(xs)) if i not in F); qR0 = sum(1 - th[i] - q[i] for i in range(len(xs)) if i not in F)
        Wf = Wexpr.subs({xs[i]: 0 for i in range(len(xs)) if i not in F})
        for e, dq in milnor_basis(Wf, [xs[i] for i in F], [q[i] for i in F]):
            out.append(dict(k=k, F=F, mono=e, qL=qL0 + dq, qR=qR0 + dq, th=th))
    return out

def hodge(Wexpr, xs, w, d, proj='integral'):
    S = states(Wexpr, xs, w, d)
    keep = [s for s in S if s['qL'].denominator == 1 and s['qR'].denominator == 1]
    h21 = [s for s in keep if (s['qL'], s['qR']) == (1, 1)]; h11 = [s for s in keep if (s['qL'], s['qR']) == (1, 2)]
    return len(h11), len(h21), h11, h21

if __name__ == '__main__':
    x = sp.symbols('x1:6'); tests = []
    tests.append(('quintic', sum(v**5 for v in x), (1,1,1,1,1), 5, (1, 101)))
    tests.append(('P11112[6]', x[0]**6+x[1]**6+x[2]**6+x[3]**6+x[4]**3, (1,1,1,1,2), 6, (1, 103)))
    tests.append(('P11114[8]', x[0]**8+x[1]**8+x[2]**8+x[3]**8+x[4]**2, (1,1,1,1,4), 8, (1, 149)))
    tests.append(('P11222[8]', x[0]**8+x[1]**8+x[2]**4+x[3]**4+x[4]**4, (1,1,2,2,2), 8, (2, 86)))
    tests.append(('P11226[12]', x[0]**12+x[1]**12+x[2]**6+x[3]**6+x[4]**2, (1,1,2,2,6), 12, (2, 128)))
    tests.append(('P11169[18]', x[0]**18+x[1]**18+x[2]**18+x[3]**3+x[4]**2, (1,1,1,6,9), 18, (2, 272)))
    tests.append(('lead host P1', x[0]**4*x[1]+x[1]**15+x[2]**2*x[3]+x[3]**5+x[4]**10, (7,2,12,6,3), 30, (13, 49)))
    for name, Wx, w, d, want in tests:
        h11, h21, _, _ = hodge(Wx, list(x), w, d); print(name, 'got', (h11, h21), 'want', want, 'OK' if (h11, h21) == want else 'MISMATCH', flush=True)
