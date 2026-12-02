"""C398 reach step 2: for the induced hosts, the O7 flips (x_k -> -x_k) compatible with at least one invertible point (W even in x_k)."""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, time; sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from weight_screen import screen
I = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs/c90_index.json'))
out = []; t = time.time()
for h, e in I.items():
    w, d = tuple(e['weights']), e['d']; r = screen(w, d)
    if not r['induced']: continue
    AL.W_, AL.D = w, d
    try: pts = AL.enumerate_points()
    except Exception as ex: out.append(dict(host=h, error=repr(ex)[:80])); continue
    flips = {}
    for k in range(5):
        ok = [i for i, p in enumerate(pts) if all((a % 2 == 0) and (j != k) for i2, a, j in p if i2 == k) and all(j != k for _, _, j in p)]
        if ok: flips[k] = len(ok)
    out.append(dict(host=h, w=list(w), d=d, hodge=e.get('hodge'), field=r['field'], n_points=len(pts), o7_flips=flips))
json.dump(out, open('/home/claude/r2engine/lab/C398_reach_hosts.json', 'w'), indent=1)
keep = [o for o in out if o.get('o7_flips')]
print('induced hosts', len(out), '-> with an O7-compatible invertible point', len(keep), f'({time.time() - t:.1f} s)')
for o in keep[:60]: print(o['host'], o['w'], o['d'], o['hodge'], o['field'], 'flips', o['o7_flips'])
