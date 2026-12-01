"""C308 (measurement, not a prediction): reverse-engineer the three bonds from the observables. Each bond is scanned over a wide range
with everything else at the record; its window is where every light keeps its record state. Then the joint (Higgs x light) grid shows
whether the observables tie the bonds together (a diagonal edge) or constrain each alone (a box)."""
import os, json, numpy as np; os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO
C = CO.Core(); cand = 'quiver_onehost_lbu'; st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
base = C.evaluate(cand, st); L0 = base['lights']; v0 = base['values']
def ok(**kw):
    e = C.evaluate(cand, dict(st, **kw)); bad = [k for k in L0 if L0[k] != e['lights'].get(k)]; return not bad, bad
scan = dict(lamHD=np.logspace(-12, -1, 23), eps_D=np.logspace(-16, -6, 21), theta2_D=np.logspace(-32, -6, 27))
rec = dict(lamHD=v0['lamHD'], eps_D=v0['eps_D'], theta2_D=v0['theta2_D']); win = {}
for k, xs in scan.items():
    r = [(float(x),) + ok(**{k: float(x)}) for x in xs]; good = [x for x, g, _ in r if g]
    win[k] = dict(record=rec[k], lo=min(good) if good else None, hi=max(good) if good else None, binds_high=sorted({b for x, g, bb in r if not g and x > rec[k] for b in bb}),
                  binds_low=sorted({b for x, g, bb in r if not g and x < rec[k] for b in bb}))
    print(k, win[k], flush=True)
G = []
for a in np.logspace(-10, -2, 9):
    for b in np.logspace(-14, -8, 7): G.append((float(a), float(b), ok(lamHD=float(a), eps_D=float(b))[0]))
out = dict(windows=win, joint_lamHD_eps=G, note='measurement: windows are the observables inverted; a diagonal edge in the joint grid would mean the observables tie the bonds together')
json.dump(out, open('cloud_runs/C308_bond_windows.json', 'w'), indent=1); print('joint', [(round(np.log10(a),1), round(np.log10(b),1)) for a, b, g in G if not g][:40])
