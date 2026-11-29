"""D2549 (PREREG_D2549_GEOMETRY_GROWER): grow CY threefolds as invertible (Berglund-Huebsch) LG models; Vafa chi; mirror check; chi filter.
Vafa's formula, summed in closed form: chi = d * sum_{U subset} prod_{i in U}(-1/q_i) / lcm(den_i, i in U)^2 (expansion of prod(1 - 1/q_i) over (l, r))."""
import itertools, json, math, os
from fractions import Fraction as F
E = 9; N = 5
def lcm(a, b): return a*b//math.gcd(a, b)
def solve(A):
    M = [[F(x) for x in row] + [F(1)] for row in A]; n = len(M)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]/M[c][c]; M[r] = [a - f*b for a, b in zip(M[r], M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
def chi(q):
    den = [x.denominator for x in q]; d = 1
    for x in den: d = lcm(d, x)
    tot = F(0)
    for k in range(N + 1):
        for U in itertools.combinations(range(N), k):
            L = 1; pr = F(1)
            for i in U: L = lcm(L, den[i]); pr *= -1/q[i]
            tot += pr/(L*L)
    return d*tot, d
# validation
def fermat(ws, dd): return [F(w, dd) for w in ws]
val = {'quintic': chi(fermat((1,1,1,1,1), 5))[0], 'P11112[6]': chi(fermat((1,1,1,1,2), 6))[0], 'P11222[8]': chi(fermat((1,1,2,2,2), 8))[0]}
ok = val['quintic'] == -200 and val['P11112[6]'] == -204 and val['P11222[8]'] == -168
print('validation', {k: str(v) for k, v in val.items()}, 'OK' if ok else 'STOP')
if not ok: raise SystemExit
def blocks_matrix(struct, exps):
    A = [[0]*N for _ in range(N)]; pos = 0; it = iter(exps)
    for typ, k in struct:
        idx = list(range(pos, pos + k)); pos += k
        for j, i in enumerate(idx):
            A[i][i] = next(it)
            if typ == 'chain' and j < k - 1: A[i][idx[j+1]] = 1
            if typ == 'loop': A[i][idx[(j+1) % k]] = 1
    return A
def structs(n):
    if n == 0: yield []; return
    for k in range(1, n + 1):
        for typ in (['fermat'] if k == 1 else ['chain', 'loop']):
            for rest in structs(n - k):
                yield [(typ, k)] + rest
seen, found, models, mirror_ok, mirror_n = set(), [], 0, 0, 0
S = {tuple(sorted(s)) for s in structs(N)}
for st in S:
    st = list(st)
    for exps in itertools.product(range(2, E + 1), repeat=N):
        A = blocks_matrix(st, exps); q = solve(A)
        if q is None or any(x <= 0 for x in q) or sum(q) != 1: continue
        c, d = chi(q); models += 1
        key = (tuple(sorted(q)), c)
        if key in seen: continue
        seen.add(key)
        qT = solve([list(r) for r in zip(*A)])
        if qT is not None and all(x > 0 for x in qT) and sum(qT) == 1:
            cT, _ = chi(qT); mirror_n += 1; mirror_ok += (cT == -c)
        if 4 <= c <= 14 and c.denominator == 1:
            found.append(dict(struct=st, exps=exps, weights=[int(x*d) for x in q], d=d, chi=int(c)))
chis = sorted({int(k[1]) for k in seen if k[1].denominator == 1})
out = dict(validation={k: str(v) for k, v in val.items()}, exponent_cap=E, models_solved=models, distinct=len(seen), mirror_checked=mirror_n, mirror_pass=mirror_ok,
           n_found=len(found), found=found[:200], chi_values_present_in_window=sorted({f['chi'] for f in found}), verdict='FOUND' if found else 'NONE')
json.dump(out, open('field_tests/results/d2549_cy_grower.json', 'w'), indent=1, default=str)
print({k: v for k, v in out.items() if k != 'found'})
for f in found[:15]: print(f)
