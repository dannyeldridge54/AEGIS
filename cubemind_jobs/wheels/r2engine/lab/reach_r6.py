"""C399 R6: twin + W0 hosts -> O7 flips compatible with a W0 point -> ring (room) -> a disjoint dP3 pair both off the O7 divisor. Checkpointed."""
import os, sys, json, time, signal, itertools
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'; sys.path[:0] = ['/home/claude/r2engine', WH]
os.chdir(os.path.join(WH, 'cloud_runs'))
g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0], 'br', 'exec'), g)
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
from r2sys.checkpoint import stage
import numpy as np
def o7_index(w, d, k):
    mons = [m for m in itertools.product(*[range(d // wi + 1) for wi in w]) if sum(a * b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    coords = [[int(x) for x in (Kb.T * Kb).inv() * Kb.T * sp.Matrix(p)] for p in P]
    cy = Polytope(coords).dual().triangulate().get_cy(); pts = np.array(cy.triangulation().points()); Kn = np.array(Kb.tolist(), dtype=int)
    o7 = int(np.where((pts == Kn[k]).all(1))[0][0]); I = cy.intersection_numbers(in_basis=False, format='dense'); n = I.shape[0]
    return o7, [[bool(any(abs(I[a, o7, j]) > 1e-9 for j in range(1, n)))] for a in range(n)]
H = json.load(open('/home/claude/r2engine/lab/C399_twin_W0_points.json')); out = []; t = time.time()
for h in H:
    w, d = tuple(h['w']), h['d']
    flips = sorted({k for gp in h['W0_points'] for k in range(5) if all(a % 2 == 0 for i, a, j in gp['terms'] if i == k) and all(j != k for _, _, j in gp['terms'])})
    for k in flips:
        def run(h=h, k=k):
            signal.alarm(300)
            try:
                W, why = g['build'](h['host'], f'x{k}', 0, h21m=0); room = float(W.room()['room']) if W else None
                o7, meets = o7_index(w, d, k)
                good_pairs = [(a, b) for a, b in h['disjoint'] if a != o7 and b != o7 and not meets[a][0] and not meets[b][0]]
                return dict(status=why, room=room, o7=o7, twin_off_O7=good_pairs)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None, twin_off_O7=[])
            finally: signal.alarm(0)
        r = stage(f"r6_{h['host']}_x{k}", dict(), run, log=lambda s: None)
        pts = [gp['point'] for gp in h['W0_points'] if all(a % 2 == 0 for i, a, j in gp['terms'] if i == k) and all(j != k for _, _, j in gp['terms'])]
        out.append(dict(host=h['host'], w=h['w'], d=d, hodge=(h['h11'], h['h21']), flip=k, W0_points=pts, **r))
json.dump(out, open('/home/claude/r2engine/lab/C399_R6.json', 'w'), indent=1)
keep = sorted([o for o in out if o['status'] == 'ok' and o['room'] and o['room'] > 0 and o['twin_off_O7']], key=lambda o: -o['room'])
print('R6:', len(out), '(host, flip) pairs ->', len(keep), 'with room > 0 and a twin pair off the O7', f'({time.time() - t:.0f} s)')
for o in keep[:30]: print(o['host'], o['w'], o['d'], o['hodge'], 'x%d' % o['flip'], 'room', o['room'], 'twin', o['twin_off_O7'][:2], 'W0 pts', o['W0_points'])
