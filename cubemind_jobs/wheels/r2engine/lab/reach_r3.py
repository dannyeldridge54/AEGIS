"""C398 R3: h11 >= 2 and a toric del Pezzo divisor (rigid: chi(O_D) = (2 D^3 + c2.D)/12 = 1, D^3 in 1..9) for the 77 reach survivors; checkpointed per host."""
import os, sys, json, itertools, time
sys.path[:0] = ['/home/claude/r2engine', '/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs']
os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs')
src = open('c67_inputs.py').read().split("\nif __name__")[0]; exec(src)
from r2sys.checkpoint import stage
import numpy as np
def geo(w, d):
    mons = [m for m in itertools.product(*[range(d // wi + 1) for wi in w]) if sum(a * b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    pinv = (Kb.T * Kb).inv() * Kb.T; coords = [[int(x) for x in pinv * sp.Matrix(p)] for p in P]
    cy = Polytope(coords).dual().triangulate().get_cy()
    I = cy.intersection_numbers(in_basis=False, format='dense'); c2 = cy.second_chern_class(in_basis=False)
    n = len(c2); dps = []
    for i in range(1, n):
        D3, c2D = int(round(I[i, i, i])), int(round(c2[i]))
        if (2 * D3 + c2D) == 12 and 1 <= D3 <= 9: dps.append(dict(div=i, dP=9 - D3))
    return dict(h11=int(cy.h11()), h21=int(cy.h21()), dP_divisors=dps)
R = json.load(open('/home/claude/r2engine/lab/C398_reach_hosts.json')); out = []; t = time.time()
for r in R:
    if not r.get('o7_flips'): continue
    try: g = stage(f"geo_{r['host']}", dict(w=r['w'], d=r['d']), lambda r=r: geo(tuple(r['w']), r['d']), log=lambda s: None)
    except Exception as ex: g = dict(error=repr(ex)[:100])
    out.append(dict(r, **g))
json.dump(out, open('/home/claude/r2engine/lab/C398_R3.json', 'w'), indent=1)
keep = [o for o in out if o.get('h11', 0) >= 2 and o.get('dP_divisors')]
print('R3:', len(out), 'hosts ->', len(keep), 'with h11 >= 2 and a dP divisor', f'({time.time() - t:.0f} s); errors', sum(1 for o in out if 'error' in o))
for o in keep: print(o['host'], o['w'], o['d'], (o['h11'], o['h21']), o['field'], 'dP', [x['dP'] for x in o['dP_divisors']], 'flips', o['o7_flips'])
