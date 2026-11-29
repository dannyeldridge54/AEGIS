"""Compass = triple modular redundancy: three independent vectors computed in parallel, a voter (median) in the centre, rotation of the third vector through integrators until 7 null rounds.
Scales as a tree: each layer's centre is one input to the next layer's triad."""
import hashlib, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
CYCLE = [('BDF', 1e-9), ('LSODA', 1e-9), ('DOP853', 1e-9), ('Radau', 1e-10), ('BDF', 1e-10), ('LSODA', 1e-10), ('DOP853', 1e-10)]
def vote(v1, v2, v3, tol=0.10):
    vals = dict(V1=v1, V2=v2, V3=v3); c = float(np.median(list(vals.values())))
    spread = max(abs(v - c) for v in vals.values())/abs(c) if c else float('inf')
    arrows = {k: ('up' if vals[k] > v1 else ('down' if vals[k] < v1 else 'level')) for k in ('V2', 'V3')}
    out = None if spread <= tol else max(vals, key=lambda k: abs(vals[k] - c))
    return dict(**vals, centre=c, spread=spread, verdict='TRIANGULATED' if spread <= tol else 'SPLIT', outlier=out, arrows=arrows)
def triangulate(v1, v2, v3_fn, workers=2, tol=0.10):
    """v3_fn(method, rtol) -> value. The rotation runs in parallel; nulls counted in cycle order."""
    with ProcessPoolExecutor(workers) as ex: v3s = list(ex.map(_call, [(v3_fn, m, r) for m, r in CYCLE]))
    centre, nulls, rounds = None, 0, []
    for (m, r), v3 in zip(CYCLE, v3s):
        c = float(np.median([v1, v2, v3])); mv = abs(c - centre)/abs(centre) if centre else 1.0
        nulls = nulls + 1 if centre is not None and mv < 0.01 else 0; rounds.append(dict(method=m, rtol=r, V3=v3, centre=c, move=mv)); centre = c
    rec = vote(v1, v2, v3s[-1], tol); rec.update(rounds=rounds, rotation='7 null rounds' if nulls >= 7 else f'{nulls} trailing nulls')
    rec['hash'] = hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()[:12]
    return rec
def _call(a): fn, m, r = a; return fn(m, r)
def tree_vote(children):
    """children: list of compass records -> one parent record whose three vectors are the children's centres (first three)."""
    cs = [c['centre'] for c in children[:3]]
    return vote(*cs) if len(cs) == 3 else None
