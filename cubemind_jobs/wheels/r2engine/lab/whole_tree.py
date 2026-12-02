"""C403 whole-tree pass: every twin host x every O7 flip x both vacuum routes, all gates at once, sharded over workers (argv: shard nshards).
Route D (direct): a symmetric point compatible with the flip whose Omega orbit is induced (W0 != 0 at the point), cost by the ladder rule.
Route C (combined): a compatible point with an induced W0 = 0 base orbit (off-point vacuum as C394). Gates: ring room, twin off the O7,
hypercharge cycle at a dP3. Every step checkpointed (shares orb_/cb_/r6_ stages)."""
import os, sys, json, time, signal
os.environ['SYMPY_GROUND_TYPES'] = 'python'
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'; sys.path[:0] = ['/home/claude/r2engine', WH, '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from r2sys.checkpoint import stage
import host_scan2 as HS
from price import N_gs
shard, nsh = int(sys.argv[1]), int(sys.argv[2])
T = json.load(open('/home/claude/r2engine/lab/C399_twin_hosts.json'))
T = [t for i, t in enumerate(sorted(T, key=lambda t: t['host'])) if i % nsh == shard]
os.chdir(os.path.join(WH, 'cloud_runs'))
g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0], 'br', 'exec'), g)
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
src = open('/home/claude/r2engine/lab/trace_back.py').read(); exec(src[src.index('def o7_index'):src.index('rows = json.load')])
import dpquiver as DQ
press = {'ead26cec502d': 1.414, '63d6637fe780': 2.309, 'efd774b3bbe3': 4.243, '76d81854c6a2': 30.98}
out = []; t0 = time.time()
for ti, t in enumerate(T):
    w, d = tuple(t['w']), t['d']; AL.W_, AL.D = w, d
    try: pts = AL.enumerate_points()
    except Exception: continue
    routes = {}
    for i, p in enumerate(pts):
        try: o = stage(f"orb_{t['host']}_P{i + 1}", dict(terms=p), lambda p=p: HS.scan_point(p, w, d, -1), log=lambda s: None)
        except Exception: continue
        for k in range(5):
            if not (all(a % 2 == 0 for i2, a, j in p if i2 == k) and all(j != k for _, _, j in p)): continue
            R = routes.setdefault(k, dict(D=None, C=[]))
            if o.get('W0_direct'):
                c = press.get(t['host'], N_gs(o['omega_order'], o['forbidden']))
                if R['D'] is None or c < R['D'][0]: R['D'] = (round(c, 3), f'P{i + 1}', o['omega_order'])
            else:
                try: cb = stage(f"cb_{t['host']}_P{i + 1}_x{k}", dict(terms=p), lambda p=p, k=k: HS.scan_point(p, w, d, k), log=lambda s: None)
                except Exception: continue
                if cb.get('induced_base_orbits'): R['C'].append(f'P{i + 1}')
    for k, R in routes.items():
        if R['D'] is None and not R['C']: continue
        def run(t=t, k=k):
            signal.alarm(600)
            try:
                W, why = g['build'](t['host'], f'x{k}', 0, h21m=0); room = float(W.room()['room']) if W else None
                o7, meets = o7_index(w, d, k)
                good = [(a, b) for a, b in t['disjoint'] if a != o7 and b != o7 and not meets[a][0] and not meets[b][0]]
                return dict(status=why, room=room, o7=o7, twin_off_O7=good)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None, twin_off_O7=[])
            finally: signal.alarm(0)
        res = stage(f"r6_{t['host']}_x{k}", dict(), run, log=lambda s: None)
        Y = None
        if res['status'] == 'ok' and res['room'] and res['room'] >= 48 and res['twin_off_O7']:
            try: Y = max([x['trivial'] for x in DQ.trivial_cycles(f"{t['host']}:x{k}", 3)], default=0)
            except Exception: Y = -1
        row = dict(host=t['host'], w=t['w'], d=d, hodge=(t['h11'], t['h21']), flip=k, route_D=R['D'], route_C=R['C'][:4], room=res.get('room'),
                   twin_off_O7=bool(res['twin_off_O7']), Y=Y)
        row['ALL4'] = bool(Y and Y >= 1 and ((R['D'] and res['room'] - 48 >= R['D'][0] / 0.12) or R['C']))
        out.append(row)
        if row['ALL4'] or (Y and Y >= 1): print('CAND' if row['ALL4'] else 'Y   ', row, flush=True)
    if ti % 25 == 0: print(f'shard {shard}: {ti}/{len(T)} hosts, {round(time.time() - t0)} s', flush=True)
json.dump(out, open(f'/home/claude/r2engine/lab/C403_whole_tree_{shard}.json', 'w'), indent=1)
print(f'shard {shard} done: {len(out)} (host, flip) routes; ALL4 {sum(o["ALL4"] for o in out)}', flush=True)
