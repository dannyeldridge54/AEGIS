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
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'densify':   # C247 D1: log-midpoints between neighbouring rows with mu < 0.1, same dmax loop
    T = json.load(open('/home/claude/wheels/cloud_runs/C247_u6_table.json')); rows = T['rows']; mids = []
    for a_, b_ in zip(rows, rows[1:]):
        if b_['mu'] < 0.1: mu = math.sqrt(a_['mu']*b_['mu']); mids.append(dict(mu=mu, delta_max=dmax(mu))); print(mids[-1], flush=True)
    T['rows'] = sorted(rows + mids, key=lambda r: r['mu']); T['densified_D1'] = len(mids)
    json.dump(T, open('/home/claude/wheels/cloud_runs/C247_u6_table.json', 'w'), indent=1); print('densified', len(mids)); sys.exit(0)
if __name__ == '__main__':
    mus = [float(x) for x in np.logspace(-3, 0, 20)]; rows = []
    for mu in mus: rows.append(dict(mu=mu, delta_max=dmax(mu))); print(rows[-1], flush=True)
    old = {}
    for m32 in (1e13, 1e14): mu = K.M_VOL_COEFF*m32/math.sqrt(1.92e4)/K.H_INF; old[f'{m32:.3g}'] = dict(mu=mu, delta_max=dmax(mu))
    json.dump(dict(rows=rows, control_old_point=old, S1_mu_range=[min(cur), max(cur)]), open('/home/claude/wheels/cloud_runs/C247_u6_table.json', 'w'), indent=1)
    print('control', old)
