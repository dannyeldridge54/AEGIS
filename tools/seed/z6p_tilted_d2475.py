"""D2475: count pinned bulk cycles whose SUSY point is varrho = 1/4 or 3/4 at b = 1/2 (PREREG_D2475)."""
import json, itertools
from fractions import Fraction as F
def bulk(n1, m1, n2, m2, n3, m3):
    a = n1*n2 - m1*m2; c = n1*m2 + m1*n2 + m1*m2; return (a*n3, c*n3, a*m3, c*m3)
def susy_rho(c, b):
    P, Q, U, V = c
    if P == Q: return None
    rhs = U + V + b*(P + Q)
    if rhs == 0: return None
    r = F(P - Q, 1)/(2*rhs)
    if r <= 0: return None
    return r if (P + Q) - F(2, 3)*r*(V - U + b*(Q - P)) > 0 else None
R = range(-3, 4); found = {}
for w in itertools.product(R, repeat=6):
    if (w[0], w[1]) == (0, 0) or (w[2], w[3]) == (0, 0) or (w[4], w[5]) == (0, 0): continue
    c = bulk(*w)
    for b, tgt in ((F(1, 2), F(1, 4)), (F(1, 2), F(3, 4)), (F(0), F(1, 2))):
        if susy_rho(c, b) == tgt: found.setdefault(f'b={b},varrho={tgt}', set()).add(c)
out = {k: dict(n=len(v), examples=sorted(v)[:12]) for k, v in found.items()}
out['control_b0_has_3030'] = (3, 0, 3, 0) in found.get('b=0,varrho=1/2', set())
out['verdict'] = 'EXISTS' if found.get('b=1/2,varrho=1/4') else 'NONE'
print(json.dumps(out, default=list)); json.dump(out, open('field_tests/results/d2475_tilted.json', 'w'), indent=1, default=list)
