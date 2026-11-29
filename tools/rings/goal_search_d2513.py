"""D2513: goal-locked search over the engine (PREREG_D2513)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hex as H
from scipy.optimize import differential_evolution
B = H.B; AS0 = 0.11446
def unmet(E):
    bad = []
    for t in E['terms']:
        x = t['ours']; k = t.get('kind')
        if k == 'gauss' and abs((x - t['mu'])/t['sigma']) > 2: bad.append(t['id'])
        elif k == 'upper' and not x <= t['bound']: bad.append(t['id'])
        elif k == 'lower' and not x >= t['bound']: bad.append(t['id'])
        elif k == 'band' and not (t.get('lo', -1e99) <= x <= t.get('hi', 1e99)): bad.append(t['id'])
    loc = E['local'].get('N1 nuclear', {})
    for key in ('pull_Yp', 'pull_DH'):
        v = loc.get(key)
        if isinstance(v, (int, float)) and abs(v) > 2: bad.append(key)
    return bad
def run(p, extra=0):
    lC, lT, ls, d3 = p
    H.AS_ENGINE = 1/(1/AS0 - d3)
    E = H.evaluate(dict(C=10**lC, T_R=10**lT, s_m32=10**ls))
    k_extra = (1 if abs(d3) > 1e-12 else 0)
    return E, E['target'] - 0.5*k_extra*math.log(E['N'])
best = {}
def obj(p):
    try:
        E, tg = run(p); u = unmet(E)
    except Exception: return 1e6
    val = -(tg - 100*len(u))
    if val < best.get('val', 1e99): best.update(val=val, p=list(map(float, p)), unmet=u, target=tg)
    return val
RESF = os.path.join(H.AEGIS, 'field_tests/results/d2513_goal_search_progress.json')
def cb(xk, convergence=None):
    json.dump(best, open(RESF, 'w'), indent=1, default=float); return bool(best.get('unmet') == [])
bounds = [(-8, -5), (8, math.log10(4e9)), (math.log10(0.3), math.log10(3)), (-1, 1)]
E0 = H.evaluate(dict(H.ADOPTED)); start = dict(unmet=unmet(E0), target=E0['target'], local=E0['local'].get('N1 nuclear'))
res = differential_evolution(obj, bounds, seed=2026, popsize=8, maxiter=8, callback=cb, polish=False, tol=1e-10)
p = best['p']; Eb, tgb = run(p)
need = {}
ad = [math.log10(H.ADOPTED['C']), math.log10(H.ADOPTED['T_R']), math.log10(H.ADOPTED['s_m32']), 0.0]
for i, nm in enumerate(('C', 'T_R', 's_m32', 'Delta3')):
    q = list(p); q[i] = ad[i]; Eq, _ = run(q); need[nm] = unmet(Eq)
out = dict(start=start, found=(best['unmet'] == []), best_knobs=dict(C=10**p[0], T_R=10**p[1], s_m32=10**p[2], Delta3=p[3], alpha_s=1/(1/AS0 - p[3])),
           best_unmet=best['unmet'], best_target=tgb, nfev=int(res.nfev), unmet_if_knob_reset=need,
           terms={t['id']: t['ours'] for t in Eb['terms']}, nuclear=Eb['local'].get('N1 nuclear'))
json.dump(out, open(os.path.join(H.AEGIS, 'field_tests/results/d2513_goal_search.json'), 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
