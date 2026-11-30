"""C62 zoom-out wheel: the whole board at its rest point, four views in one pass.
(1) valley map (Hessian over every continuous dial); (2) discrete-switch sweep (each fold/geometry switch flipped, lights that move);
(3) assumption register: every dial whose note says assumed / estimate / conditional; (4) data freshness (registry older than 1 yr)."""
import contextlib, io, json, math, os, sys, numpy as np, datetime
HERE = '/home/claude/wheels'; sys.path.insert(0, HERE)
os.environ['LB_MEM'] = '/tmp/claude-0/-home-claude/9a136476-2aef-52b8-a03c-c23a98d3f716/scratchpad/lbZ.sqlite'
ex = {}; src = open(os.path.join(HERE, 'cloud_runs/c60_compass.py')).read().split("v = dict(base); best_chi")[0]
src = src.replace("ORDER = sys.argv[1]; sys.argv = [sys.argv[0]]", "ORDER = 'Z'").replace("LOG = open(f'{HERE}/cloud_runs/c60_{ORDER}_log.txt', 'w')", "LOG = open(os.devnull, 'w')")
exec(src, ex); ev, to_u, from_u, base, g = ex['evaluate'], ex['to_u'], ex['from_u'], ex['base'], ex['g']
import wheel_protocol as WP
dials = ['Vol', 'm32', 'phi_dil', 'omega_p', 'mu_ratio', 'delta', 'T_rh', 'eps_centre']
x0 = np.array([to_u(d, base[d]) for d in dials])
def loss(u): return ev(dict(base, **{d: from_u(d, float(ui)) for d, ui in zip(dials, u)}))[0]
R = WP.valleys(loss, x0, h=0.04)
L0, S0, l0 = ev(base); out = dict(loss=L0, counts={k: sum(x == k for x in l0.values()) for k in ('IN', 'EDGE', 'OUT')})
out['valleys'] = dict(eig=R['eig'], flat=[{d: round(c, 2) for d, c in zip(dials, vec) if abs(c) > 0.2} for lam, vec in R['flat']])
out['stiff'] = [{d: round(c, 2) for d, c in zip(dials, vec) if abs(c) > 0.3} for lam, vec in zip(R['eig'], R['vecs']) if lam > 0.05*max(R['eig'])]
# (2) discrete switches
DIALS = g['DIALS']; sw = {}
for k, (v, note) in DIALS.items():
    if isinstance(v, (int, float)) and v in (0.0, 1.0) and k not in dials:
        L1, S1, l1 = ev(dict(base, **{k: 1.0 - v}))
        moved = {n: (l0[n], l1[n]) for n in l0 if l1.get(n) != l0[n]}
        if moved: sw[k] = dict(at=v, flipped_loss=round(L1, 3), moved=moved)
out['switches'] = sw
# (3) assumptions
keys = ('assum', 'estimate', 'conditional', 'unknown', 'approx', 'natural')
out['assumptions'] = {k: note for k, (v, note) in DIALS.items() if any(w in str(note).lower() for w in keys)}
# (4) data freshness
try:
    reg = json.load(open(os.path.join(HERE, 'data_registry.json')))
    out['stale'] = WP.stale({k: tuple(v) if isinstance(v, list) else (v['value'], v.get('sigma'), v.get('source'), v.get('date')) for k, v in reg.items()}, today=datetime.date(2026, 11, 29))
except Exception as e: out['stale'] = f'registry read failed: {e}'
out['not_IN'] = {k: v for k, v in l0.items() if v != 'IN'}
json.dump(out, open(os.path.join(HERE, 'cloud_runs/C62_zoom.json'), 'w'), indent=1, default=float)
print('loss', round(L0, 4), out['counts']); print('eig', [round(x, 3) for x in R['eig']]); print('FLAT', out['valleys']['flat']); print('STIFF', out['stiff'])
print('SWITCHES that move lights:'); [print('  ', k, v['at'], '->', v['moved']) for k, v in sw.items()]
print('ASSUMPTIONS', len(out['assumptions'])); [print('  ', k, ':', n[:110]) for k, n in out['assumptions'].items()]
print('STALE', out['stale']); print('NOT IN', out['not_IN'])
