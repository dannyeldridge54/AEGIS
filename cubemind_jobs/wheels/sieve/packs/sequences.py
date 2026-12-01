"""Demo pack with known answers (SIEVE_MASTER_PLAN test T8): integer sequences made by hidden rules. The sieve must categorize them,
find each rule, and keep the SIMPLEST rule that reproduces every shown term and predicts the 4 hidden ones."""
import random, math
from fractions import Fraction
N_SHOW, N_HIDE = 12, 4
FAMILIES = ['constant', 'arithmetic', 'geometric', 'poly2', 'poly3', 'rec2', 'rec3', 'periodic']
CPLX = dict(constant=1, arithmetic=2, geometric=2, poly2=3, poly3=4, rec2=4, rec3=6)
_TRUTH = {}

def _gen(fam, rng):
    n = N_SHOW + N_HIDE
    if fam == 'constant': c = rng.choice([v for v in range(-9, 10) if v]); return [c]*n, CPLX[fam]
    if fam == 'arithmetic': a, d = rng.randint(-20, 20), rng.choice([v for v in range(-7, 8) if v]); return [a + d*i for i in range(n)], CPLX[fam]
    if fam == 'geometric': a, r = rng.choice([1, 2, 3, -1, -2]), rng.choice([2, 3, -2, -3]); return [a*r**i for i in range(n)], CPLX[fam]
    if fam == 'poly2': a, b, c = rng.choice([1, 2, -1, 3]), rng.randint(-5, 5), rng.randint(-9, 9); return [a*i*i + b*i + c for i in range(n)], CPLX[fam]
    if fam == 'poly3': a, b, c, d = rng.choice([1, -1, 2]), rng.randint(-3, 3), rng.randint(-5, 5), rng.randint(-9, 9); return [a*i**3 + b*i*i + c*i + d for i in range(n)], CPLX[fam]
    if fam == 'rec2':
        p, q = rng.choice([(1, 1), (2, 1), (1, 2), (3, -1), (2, -1)]); x = [rng.randint(1, 5), rng.randint(1, 7)]
        if (p, q) == (2, -1): x = [rng.randint(1, 5), rng.randint(6, 12)]
        while len(x) < n: x.append(p*x[-1] + q*x[-2])
        return x, CPLX[fam]
    if fam == 'rec3':
        p, q, r = rng.choice([(1, 1, 1), (0, 1, 1), (1, 0, 1)]); x = [rng.randint(1, 3), rng.randint(1, 4), rng.randint(2, 6)]
        while len(x) < n: x.append(p*x[-1] + q*x[-2] + r*x[-3])
        return x, CPLX[fam]
    per = rng.randint(2, 5); base = [rng.randint(-9, 9) for _ in range(per)]
    while len(set(base)) < 2: base = [rng.randint(-9, 9) for _ in range(per)]
    return [base[i % per] for i in range(n)], per

def items(opts):
    rng = random.Random(opts.get('seed', 5)); m = opts.get('n', 800)
    for k in range(m):
        fam = FAMILIES[k % len(FAMILIES)]; seq, cx = _gen(fam, rng); iid = f's{k:05d}'
        _TRUTH[iid] = dict(family=fam, complexity=cx, hidden=seq[N_SHOW:]); yield iid, seq[:N_SHOW]

def features(s):
    d1 = [b - a for a, b in zip(s, s[1:])]; d2 = [b - a for a, b in zip(d1, d1[1:])]
    ratios = [Fraction(b, a) for a, b in zip(s, s[1:]) if a != 0]
    return dict(const_diff='yes' if len(set(d1)) == 1 else 'no', const_ratio='yes' if ratios and len(set(ratios)) == 1 and len(ratios) == len(s) - 1 else 'no',
                const_d2='yes' if len(set(d2)) == 1 else 'no', growth=math.log10(1 + max(abs(v) for v in s)), sign_changes=float(sum(1 for a, b in zip(s, s[1:]) if a*b < 0)),
                distinct=float(len(set(s))))

def _fit_rec(s, order):
    """integer linear recurrence of the given order solved exactly from the first terms (Fractions), checked on all"""
    import itertools
    if len(s) < 2*order + 1: return None
    A = [[Fraction(s[i + j]) for j in range(order)][::-1] for i in range(order)]; b = [Fraction(s[i + order]) for i in range(order)]
    n = order; M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None: return None
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0: f = M[r][c]/M[c][c]; M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    co = [M[i][n]/M[i][i] for i in range(n)]
    if any(c.denominator != 1 for c in co): return None
    co = [int(c) for c in co]
    for i in range(order, len(s)):
        if sum(co[j]*s[i - 1 - j] for j in range(order)) != s[i]: return None
    return co

def _constant(s): return dict(rule='constant', params=[s[0]]) if len(set(s)) == 1 else None
def _arith(s):
    d = s[1] - s[0]; return dict(rule='arithmetic', params=[s[0], d]) if all(s[i] == s[0] + d*i for i in range(len(s))) else None
def _geom(s):
    if s[0] == 0 or s[1] % s[0]: return None
    r = s[1]//s[0]; return dict(rule='geometric', params=[s[0], r]) if r not in (0, 1) and all(s[i] == s[0]*r**i for i in range(len(s))) else None
def _poly(deg):
    def f(s):
        import numpy as np
        c = np.polyfit(range(len(s)), s, deg); cr = [round(x) for x in c]
        if any(abs(x - y) > 1e-6 for x, y in zip(c, cr)) or cr[0] == 0: return None
        return dict(rule=f'poly{deg}', params=cr) if all(sum(cr[k]*i**(deg - k) for k in range(deg + 1)) == s[i] for i in range(len(s))) else None
    return f
def _rec(order):
    def f(s):
        co = _fit_rec(s, order); return dict(rule=f'rec{order}', params=co, seeds=s[:order]) if co is not None else None
    return f
def _periodic(s):
    for p in range(2, 7):
        if all(s[i] == s[i % p] for i in range(len(s))): return dict(rule='periodic', params=s[:p])
    return None
SOLVERS = [('constant', 1, _constant), ('arithmetic', 1, _arith), ('geometric', 1, _geom), ('poly2', 2, _poly(2)), ('poly3', 3, _poly(3)),
           ('rec2', 4, _rec(2)), ('periodic', 2, _periodic), ('rec3', 5, _rec(3))]

def predict(sol, s, k):
    r, p = sol['rule'], sol['params']; n0 = len(s); out = []
    for i in range(n0, n0 + k):
        if r == 'constant': out.append(p[0])
        elif r == 'arithmetic': out.append(p[0] + p[1]*i)
        elif r == 'geometric': out.append(p[0]*p[1]**i)
        elif r.startswith('poly'): d = len(p) - 1; out.append(sum(p[j]*i**(d - j) for j in range(d + 1)))
        elif r.startswith('rec'):
            seq = list(s) + out; out.append(sum(p[j]*seq[-1 - j] for j in range(len(p))))
        elif r == 'periodic': out.append(p[i % len(p)])
    return out
def valid(s, sol): return sol is not None
def score(s, sol): return 0.0
def complexity(sol):
    r = sol['rule']
    if r == 'periodic': return float(len(sol['params']))
    if r.startswith('rec'): return float(2*len(sol['params']))
    return float(len(sol['params']))
def truth(iid, s, sol):
    T = _TRUTH[iid]; return predict(sol, s, N_HIDE) == T['hidden'] and complexity(sol) <= T['complexity']
