"""C403 press walk: down the pluck ranking (Y rule + room > 48), per O7 flip at a point with a W0 route (direct or base orbit):
ring room, twin pair off THIS O7, O7-specific hypercharge (dpquiver ring). Stop at the first 3 full passes. Checkpointed."""
import os, sys, json, time, signal
os.environ['SYMPY_GROUND_TYPES'] = 'python'
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'; sys.path[:0] = ['/home/claude/r2engine', WH, '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from r2sys.checkpoint import stage
import host_scan2 as HS
P = sorted([r for r in json.load(open('C403_pluck.json')) if r['Y'] >= 1 and r['gs_min'] is not None], key=lambda r: r['gs_min'])
T = {t['host']: t for t in json.load(open('C399_twin_hosts.json'))}
os.chdir(os.path.join(WH, 'cloud_runs'))
g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0], 'br', 'exec'), g)
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
src = open('/home/claude/r2engine/lab/trace_back.py').read(); exec(src[src.index('def o7_index'):src.index('rows = json.load')])
import dpquiver as DQ
wins = []; t0 = time.time()
for r in P:
    if len(wins) >= 3: break
    w, d = tuple(r['w']), r['d']; AL.W_, AL.D = w, d; t = T[r['host']]
    try: pts = AL.enumerate_points()
    except Exception: continue
    flips = {}
    for i, p in enumerate(pts):
        for k in range(5):
            if not (all(a % 2 == 0 for i2, a, j in p if i2 == k) and all(j != k for _, _, j in p)): continue
            cb = stage(f"cb_{r['host']}_P{i + 1}_x{k}", dict(terms=p), lambda p=p, k=k: HS.scan_point(p, w, d, k), log=lambda s: None)
            if cb.get('W0_direct') or cb.get('induced_base_orbits'): flips.setdefault(k, []).append(f'P{i + 1}' + ('D' if cb.get('W0_direct') else 'C'))
    for k, pl in flips.items():
        def run(k=k):
            signal.alarm(600)
            try:
                W, why = g['build'](r['host'], f'x{k}', 0, h21m=0); room = float(W.room()['room']) if W else None
                o7, meets = o7_index(w, d, k)
                good = [(a, b) for a, b in t['disjoint'] if a != o7 and b != o7 and not meets[a][0] and not meets[b][0]]
                return dict(status=why, room=room, o7=o7, twin_off_O7=good)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None, twin_off_O7=[])
            finally: signal.alarm(0)
        res = stage(f"r6_{r['host']}_x{k}", dict(), run, log=lambda s: None)
        Y = 0
        if res['status'] == 'ok' and res['room'] and res['room'] >= 48 and res['twin_off_O7']:
            try: Y = max([x['trivial'] for x in DQ.trivial_cycles(f"{r['host']}:x{k}", 3)], default=0)
            except Exception: Y = -1
        ok = bool(res['status'] == 'ok' and res['room'] and res['room'] >= 48 and res['twin_off_O7'] and Y >= 1)
        print(('PASS ' if ok else '---- ') + f"{r['host']} h{tuple(r['hodge'])} x{k} points {pl} room {res.get('room')} twin_off_O7 {bool(res['twin_off_O7'])} Y {Y}", flush=True)
        if ok: wins.append(dict(r, flip=k, points=pl, room=res['room'], twin=res['twin_off_O7'][:2], Y=Y))
json.dump(wins, open('/home/claude/r2engine/lab/C403_press_walk.json', 'w'), indent=1); print('winners', len(wins), f'({time.time() - t0:.0f} s)')
