"""C401 forward step: price every W0-direct point of the 112 twin hosts by the ladder rule (no lattices); sort by cost (lowest rung first)."""
import os, sys, json, time; os.environ['SYMPY_GROUND_TYPES'] = 'python'; sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from r2sys.checkpoint import stage
from price import N_gs
import host_scan2 as HS
H = json.load(open('C399_twin_W0_points.json')); rows = []; t = time.time()
for h in H:
    w, d = tuple(h['w']), h['d']; AL.W_, AL.D = w, d
    for gp in h['W0_points']:
        r = stage(f"orb_{h['host']}_{gp['point']}", dict(terms=gp['terms']), lambda gp=gp: HS.scan_point(gp['terms'], w, d, -1), log=lambda s: None)
        if not r.get('W0_direct'): continue
        flips = [k for k in range(5) if all(a % 2 == 0 for i, a, j in gp['terms'] if i == k) and all(j != k for _, _, j in gp['terms'])]
        rows.append(dict(host=h['host'], w=list(w), d=d, hodge=(h['h11'], h['h21']), point=gp['point'], terms=gp['terms'], n=r['omega_order'],
                         split=r['forbidden'], N_gs=round(N_gs(r['omega_order'], r['forbidden']), 3), flips=flips, twin=h['disjoint']))
rows.sort(key=lambda x: x['N_gs'])
json.dump(rows, open('C401_ladder.json', 'w'), indent=1)
from collections import Counter
print(len(rows), 'W0 points priced in', round(time.time() - t, 1), 's; rungs (n: count):', sorted(Counter(r['n'] for r in rows).items()))
for r in rows[:20]: print(f"n {r['n']:3d} split {str(r['split']):22s} N*gs {r['N_gs']:7.2f} | {r['host']} {r['w']} d{r['d']} h{tuple(r['hodge'])} {r['point']} flips {r['flips']}")
