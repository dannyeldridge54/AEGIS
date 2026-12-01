"""C247: delta_max(mu) table for U6 with the D2616 loop (S1 package response, decays.observables, dN_eff window, D <= 1e3). Writes cloud_runs/C247_u6_table.json."""
import json, math, os, sys
REPO = '/home/claude/dannyeldridge54/aegis'; sys.path.insert(0, REPO)
import numpy as np
from aegis_engine import constants as K
from aegis_engine.fields import decays, release
S1 = json.load(open(os.path.join(REPO, 'field_tests/results/d2614_package_response.json')))['S1']
cur = {}
for r in S1: cur.setdefault(r['mu'], []).append((r['delta'], r['r_osc'], r['held']))
def r_of(d, mu):   # verbatim D2616
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(x[0]) for x in sorted(cur[m])], [math.log(max(x[1], 1e-300)) for x in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
def dmax(mu):   # verbatim D2616 inner loop
    dm = 0.0
    for d in np.logspace(math.log10(0.005), math.log10(0.6), 120):
        r = r_of(d, mu); H = mu/release.MH_STOP; o = decays.observables(3*H*H*(1 - r), 3*H*H*r, mu)
        if K.WINDOWS_DNEFF[0] <= o['dN'] <= K.WINDOWS_DNEFF[1] and o['D'] <= 1e3: dm = float(d)
        else: break
    return dm
def dmax_refined(mu):   # C255: D2616's scan, then 12 bisection steps in log delta between the last pass and the first fail
    grid = np.logspace(math.log10(0.005), math.log10(0.6), 120)
    def ok(d):
        r = r_of(d, mu); H = mu/release.MH_STOP; o = decays.observables(3*H*H*(1 - r), 3*H*H*r, mu)
        return K.WINDOWS_DNEFF[0] <= o['dN'] <= K.WINDOWS_DNEFF[1] and o['D'] <= 1e3
    last = None
    for i, d in enumerate(grid):
        if ok(d): last = i
        else: break
    if last is None: return 0.0
    if last == len(grid) - 1: return 0.6
    lo, hi = math.log(grid[last]), math.log(grid[last + 1])
    for _ in range(12):
        m = 0.5*(lo + hi)
        if ok(math.exp(m)): lo = m
        else: hi = m
    return float(math.exp(lo))
if __name__ == '__main__':
    T = json.load(open('/home/claude/wheels/cloud_runs/C247_u6_table.json')); rows = []
    D = json.load(open(os.path.join(REPO, 'field_tests/results/d2616_batch.json')))['U9']['Vol_up_2']['rows']; ctrl = {}; q = (0.6/0.005)**(1/119)
    for m32 in (1e13, 1e14):   # control first: if it fails, stop
        mu = K.M_VOL_COEFF*m32/math.sqrt(1.92e4)/K.H_INF; dr = dmax_refined(mu); old = D[f'{m32:.0e}'.replace('e+', 'e+')]['delta_max'] if f'{m32:.0e}' in D else [v for k, v in D.items() if float(k) == m32][0]['delta_max']
        ctrl[f'{m32:.3g}'] = dict(mu=mu, refined=dr, old=old, inside=old - 1e-15 <= dr <= old*q + 1e-15); print(ctrl[f'{m32:.3g}'], flush=True)
    if not all(c['inside'] for c in ctrl.values()):
        json.dump(dict(control=ctrl, PASS=False), open('/home/claude/wheels/cloud_runs/C255_u6_refined.json', 'w'), indent=1); print('CONTROL FAIL'); sys.exit(1)
    for r in T['rows']: rows.append(dict(mu=r['mu'], delta_max=dmax_refined(r['mu']))); print(rows[-1], flush=True)
    json.dump(dict(rows=rows, control=ctrl, S1_mu_range=T['S1_mu_range'], method='C255 refined'), open('/home/claude/wheels/cloud_runs/C255_u6_refined.json', 'w'), indent=1); print('done')
