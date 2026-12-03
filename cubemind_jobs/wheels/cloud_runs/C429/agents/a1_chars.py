"""A1 selection-rule analysis on the 2-dim flat plane: characters of the flat null vectors under G_SL (read-only import)"""
import os, sys, json, itertools
from fractions import Fraction as Fr
os.environ['R2_CHECKPOINTS'] = '/tmp/claude-0/agentA/ckpt'
LAB = '/home/claude/wheels_repo/cubemind_jobs/wheels/r2engine/lab'; sys.path[:0] = [LAB, os.path.dirname(LAB)]
import numpy as np, e2_vacuum as EV
sol = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/vacuum_reach.json'))['a723d5aa1c7b:x2']['vac_solved']
r = EV.higher_order_test(sol, order=14, max_order=4, return_store=True)
P = EV.periods_cached(14); S = P.S; inv = set(P.defs); non = [K for K in EV.all_deformations(S) if K not in inv]
keys = [EV.char_key(K, S) for K in non]
print('G_SL generators:', len(S['gsl']))
null = np.array(r['_null'])
for vi, v in enumerate(null):
    cls = {}
    for i in range(len(non)):
        if abs(v[i]) > 1e-8: cls.setdefault(keys[i], []).append((non[i], round(abs(v[i]), 4)))
    print('null', vi, {str(tuple(map(str, k))): c for k, c in cls.items()})
# character classes present in the flat plane
sup = sorted({i for v in null for i in range(len(non)) if abs(v[i]) > 1e-8})
cl = sorted({keys[i] for i in sup}); print('distinct characters on the flat support:', [tuple(map(str, c)) for c in cl])
# rotate to character eigen-basis: project null space onto each class
for c in cl:
    idx = [i for i in sup if keys[i] == c]; Pm = null[:, idx]
    print('class', tuple(map(str, c)), 'rank of null restricted:', np.linalg.matrix_rank(Pm, 1e-8))
# monomial selection: which X^i Y^j (X, Y = the character classes) are invariant, i+j = k
if len(cl) == 2:
    a, b = cl
    for k in range(2, 13):
        ok = [(i, k - i) for i in range(k + 1) if all((i * x + (k - i) * y) % 1 == 0 for x, y in zip(a, b))]
        print('order', k, 'invariant X^i Y^j:', ok)
