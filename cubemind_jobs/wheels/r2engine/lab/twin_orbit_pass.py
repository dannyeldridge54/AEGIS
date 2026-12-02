"""C399: per-point Omega-orbit test on the 662 twin hosts (flip-free; checkpointed per point). Prints every host with a W0-direct point."""
import os, sys, json, time; os.environ['SYMPY_GROUND_TYPES'] = 'python'
sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from r2sys.checkpoint import stage
import host_scan2 as HS
T = json.load(open('C399_twin_hosts.json')); hits = []; t = time.time()
for k, h in enumerate(T):
    w, d = tuple(h['w']), h['d']; AL.W_, AL.D = w, d
    try: pts = AL.enumerate_points()
    except Exception: continue
    good = []
    for i, p in enumerate(pts):
        try: r = stage(f"orb_{h['host']}_P{i + 1}", dict(terms=p), lambda p=p: HS.scan_point(p, w, d, -1), log=lambda s: None)
        except Exception: continue
        if r.get('W0_direct'): good.append(dict(point=f'P{i + 1}', terms=p, omega_order=r['omega_order']))
    if good: hits.append(dict(h, W0_points=good)); print('HIT', h['host'], w, d, (h['h11'], h['h21']), [g['point'] for g in good], flush=True)
    if k % 50 == 0: print('progress', k, len(T), round(time.time() - t), 's', flush=True)
json.dump(hits, open('C399_twin_W0_points.json', 'w'), indent=1); print('done: twin hosts with a W0-direct symmetric point:', len(hits))
