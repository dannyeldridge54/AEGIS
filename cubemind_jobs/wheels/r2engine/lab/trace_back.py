"""C401 trace back: walk the ladder from the lowest rung; per (point, flip): fold ring room, twin pair off the O7; keep those with room >= N_gs / 0.12.
Stops after 6 winners or at rung n > 12. Checkpointed (shares the r6_ stages)."""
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
rows = json.load(open('/home/claude/r2engine/lab/C401_ladder.json')); twins = {h['host']: h['disjoint'] for h in json.load(open('/home/claude/r2engine/lab/C399_twin_W0_points.json'))}
win, log = [], []; t = time.time()
for r in rows:
    if r['n'] > 12 or len(win) >= 6: break
    for k in r['flips']:
        def run(r=r, k=k):
            signal.alarm(600)
            try:
                W, why = g['build'](r['host'], f'x{k}', 0, h21m=0); room = float(W.room()['room']) if W else None
                o7, meets = o7_index(tuple(r['w']), r['d'], k)
                good = [(a, b) for a, b in twins[r['host']] if a != o7 and b != o7 and not meets[a][0] and not meets[b][0]]
                return dict(status=why, room=room, o7=o7, twin_off_O7=good)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None, twin_off_O7=[])
            finally: signal.alarm(0)
        res = stage(f"r6_{r['host']}_x{k}", dict(), run, log=lambda s: None)
        need = r['N_gs'] / 0.12
        ok = res['status'] == 'ok' and res['room'] and res['twin_off_O7'] and res['room'] >= need
        row = dict(r, flip=k, **res, need_at_012=round(need, 1), gs_min=round(r['N_gs'] / res['room'], 3) if res.get('room') else None, PASS=bool(ok))
        log.append(row); print(f"n {r['n']:2d} N*gs {r['N_gs']:6.2f} {r['host']} x{k} status {res['status'][:12]} room {res.get('room')} twin_off_O7 {bool(res['twin_off_O7'])} need {need:.0f} -> {'PASS' if ok else '-'}", flush=True)
        if ok: win.append(row)
json.dump(dict(winners=win, log=log), open('/home/claude/r2engine/lab/C401_trace.json', 'w'), indent=1)
print('winners', len(win), f'({time.time() - t:.0f} s)')
