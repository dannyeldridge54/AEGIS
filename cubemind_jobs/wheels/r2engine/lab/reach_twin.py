"""C399 reach (twin first): hosts in the catalogue whose geometry carries the board's visible/dark twin: >= 2 mutually disjoint dP3 toric divisors.
Per host: CY from the weights (one triangulation), dP3 list, disjoint dP3 pairs; checkpointed."""
import os, sys, json, itertools, time
sys.path[:0] = ['/home/claude/r2engine']; os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs')
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
from r2sys.checkpoint import stage
import numpy as np
def twin(w, d):
    mons = [m for m in itertools.product(*[range(d // wi + 1) for wi in w]) if sum(a * b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    coords = [[int(x) for x in (Kb.T * Kb).inv() * Kb.T * sp.Matrix(p)] for p in P]
    cy = Polytope(coords).dual().triangulate().get_cy()
    I = cy.intersection_numbers(in_basis=False, format='dense'); c2 = cy.second_chern_class(in_basis=False); n = len(c2)
    dp3 = [i for i in range(1, n) if 2 * round(I[i, i, i]) + round(c2[i]) == 12 and round(I[i, i, i]) == 6]
    disj = [(a, b) for a, b in itertools.combinations(dp3, 2) if not any(abs(I[a, b, k]) > 1e-9 for k in range(1, n))]
    return dict(h11=int(cy.h11()), h21=int(cy.h21()), dp3=dp3, disjoint=disj)
I_ = json.load(open('c90_index.json')); out = []; t = time.time(); err = 0
for h, e in I_.items():
    try: r = stage(f"twin_{h}", dict(w=e['weights'], d=e['d']), lambda e=e: twin(tuple(e['weights']), e['d']), log=lambda s: None)
    except Exception as ex: err += 1; continue
    if r['disjoint']: out.append(dict(host=h, w=e['weights'], d=e['d'], **r))
json.dump(out, open('/home/claude/r2engine/lab/C399_twin_hosts.json', 'w'), indent=1)
print('catalogue', len(I_), '-> twin hosts (2 disjoint dP3)', len(out), f'({time.time() - t:.0f} s, {err} errors)')
for o in sorted(out, key=lambda o: -o['h21'])[:40]: print(o['host'], o['w'], o['d'], (o['h11'], o['h21']), 'dP3', o['dp3'], 'disjoint', o['disjoint'][:3])
