"""C403 pluck: every twin host at once by rules. Y_rule = max over dP3 divisors x of 4 - rank(I[a, b, x]) (trivial 2-cycles: hypercharge home);
route D cost = ladder rule (exact press where known); route C cost ~ 60 (one calibration: lead a723, C394); room = measured (r6 cache) else 2.4 h21 + 3.4;
margin = room - 48 - cost / 0.12. Checkpointed per host."""
import os, sys, json, time, itertools, glob, pickle
sys.path[:0] = ['/home/claude/r2engine']; os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs')
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
from r2sys.checkpoint import stage
import numpy as np
def yrule(w, d):
    mons = [m for m in itertools.product(*[range(d // wi + 1) for wi in w]) if sum(a * b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    coords = [[int(x) for x in (Kb.T * Kb).inv() * Kb.T * sp.Matrix(p)] for p in P]
    cy = Polytope(coords).dual().triangulate().get_cy()
    I = cy.intersection_numbers(in_basis=False, format='dense'); c2 = cy.second_chern_class(in_basis=False); n = len(c2)
    Y = {}
    for x in range(1, n):
        if 2 * round(I[x, x, x]) + round(c2[x]) == 12 and round(I[x, x, x]) == 6:
            Y[x] = 4 - int(np.linalg.matrix_rank(np.round(I[1:, 1:, x], 9)))
    return Y
T = json.load(open('/home/claude/r2engine/lab/C399_twin_hosts.json')); W0 = {h['host']: h for h in json.load(open('/home/claude/r2engine/lab/C401_ladder.json')) if True} if False else {}
lad = {}
for r in json.load(open('/home/claude/r2engine/lab/C401_ladder.json')):
    if r['flips'] and (r['host'] not in lad or r['N_gs'] < lad[r['host']]['N_gs']): lad[r['host']] = r
press = {'ead26cec502d': 1.414, '63d6637fe780': 2.309, 'efd774b3bbe3': 4.243}
rows = []; t0 = time.time()
for t in T:
    try: Y = stage(f"yrule_{t['host']}", dict(w=t['w'], d=t['d']), lambda t=t: yrule(tuple(t['w']), t['d']), log=lambda s: None)
    except Exception: continue
    Ymax = max(Y.values(), default=0)
    meas = [pickle.load(open(f, 'rb')) for f in glob.glob(f"/home/claude/r2engine/checkpoints/r6_{t['host']}_x*_*.pkl")]
    meas = [m for m in meas if m.get('status') == 'ok' and m.get('room')]
    room = max([m['room'] for m in meas], default=None); room_src = 'measured' if room is not None else 'rule'
    if room is None: room = 2.4 * t['h21'] + 3.4
    if t['host'] in lad: cost, route = press.get(t['host'], lad[t['host']]['N_gs']), 'D'
    else: cost, route = 60.0, 'C'
    rows.append(dict(host=t['host'], w=t['w'], d=t['d'], hodge=(t['h11'], t['h21']), Y=Ymax, route=route, cost=round(cost, 2), room=round(room), room_src=room_src,
                     margin=round(room - 48 - cost / 0.12, 1), gs_min=round(cost / max(room - 48, 1e-9), 3) if room > 48 else None))
json.dump(rows, open('/home/claude/r2engine/lab/C403_pluck.json', 'w'), indent=1)
P = sorted([r for r in rows if r['Y'] >= 1 and r['gs_min'] is not None], key=lambda r: r['gs_min'])
print(f"{len(rows)} twin hosts plucked in {time.time() - t0:.0f} s; with a hypercharge cycle (rule): {sum(r['Y'] >= 1 for r in rows)}; Y + room > 48: {len(P)}")
print('top by the smallest g_s that fits (route D = W0 at the point, C = combined off-point, cost 60 assumed):')
for r in P[:20]: print(r)
