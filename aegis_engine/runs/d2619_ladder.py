"""D2619 (PREREG_D2619_ZOOM_LADDER)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from aegis_engine import constants as K
from aegis_engine.fields import release, decays
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
exec(open(os.path.join(os.path.dirname(__file__), 'd2618_triple.py')).read().split('rows = []')[0].split('from aegis_engine.fields import release, volume as Vm')[1])
out = {}
# Z-in
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']
rz = {}
for mu in (0.0566, 0.3, 0.94):
    r = release.run(mu, 0.1, probes='raw'); R = r['probes']['raw']; N = R['N']
    X1 = first_cross(N, env(N, R['fb']), env(N, R['fh'])); X2 = first_cross(N, R['curv_bond'], R['curv_hold'])
    rz[mu] = dict(r=r['r_osc'], gap=(X2 - X1) if (X1 is not None and X2 is not None) else None, X1=X1, X2=X2)
ratios = {mu: rz[mu]['r']/rz[0.0566]['r'] - 1 for mu in rz}
gaps = [rz[m]['gap'] for m in (0.0566, 0.3, 0.94)]; rs = [ratios[m] for m in (0.0566, 0.3, 0.94)]
mono = all(g is not None for g in gaps) and (np.all(np.diff(gaps) < 0) and np.all(np.diff(rs) > 0) or np.all(np.diff(gaps) > 0) and np.all(np.diff(rs) < 0))
out['Z_in'] = dict(rows={str(k): v for k, v in rz.items()}, ratio_change=ratios, monotone_with_gap=bool(mono), exceeds_noise=bool(max(abs(x) for x in rs) > 0.03),
                   verdict='CONNECTED' if mono and max(abs(x) for x in rs) > 0.03 else 'NOT-CONNECTED')
# Z-mid
cur = {}
for x in S1: cur.setdefault(x['mu'], []).append((x['delta'], x['r_osc']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(a) for a, b in sorted(cur[m])], [math.log(b) for a, b in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
zm = []
for m32 in (2.72e12, 1e13, 1e14, 9.93e14):
    mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(0.01, mu); H0 = mu/release.MH_STOP
    o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
    Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi)
    # gap in ln a from H0 to H = Gphi: matter era until T_rh (Gamma_inf), radiation after
    if Gphi > decays.GINF: g = (2/3)*math.log(H0/Gphi)
    else: g = (2/3)*math.log(H0/decays.GINF) + 0.5*math.log(decays.GINF/Gphi)
    zm.append(dict(m32=m32, r=r, gap=g, dN_mod=o['dN'] - 0.134*o['D']**(-4/3), D=o['D'], ratio=(o['dN'] - 0.134*o['D']**(-4/3))/(r*math.exp(g))))
rv = [x['ratio'] for x in zm]; const = (max(rv) - min(rv))/np.mean(rv) < 0.1
out['Z_mid'] = dict(rows=zm, spread=(max(rv) - min(rv))/np.mean(rv), verdict='CONNECTED' if const else 'NOT-CONNECTED')
# Z-out
exec(open(os.path.join(ROOT, 'tools/serapis_calc/nstar.py')).read(), globals())
zo = {f'V*/Vend={vr}': {f'T_rh={t:.2g}': Nstar(4e-4, vr, t) for t in (3.7e8, 5e8, 8.9e8)} for vr in (1.0, 2.0, 5.0)}
Nreh = (2/3)*math.log(1/decays.GINF)
out['Z_out'] = dict(N_star=zo, N_reh=Nreh, dNstar_dlnTR=1/3, band_shift=(1/3)*math.log(8.9/3.7), v6_N_star=50.3, verdict='CONNECTED (by construction: N* contains 1/12 ln(rho_th/rho_end), record tools/serapis_calc/nstar.py)')
stop = next((k for k in ('Z_in', 'Z_mid') if out[k]['verdict'] == 'NOT-CONNECTED'), None); out['ladder_ends_at'] = stop
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2619_zoom_ladder.json'), 'w'), indent=1, default=float)
print('Z_in', {k: (round(v['r'], 7), v['gap'] and round(v['gap'], 3)) for k, v in out['Z_in']['rows'].items()}, out['Z_in']['ratio_change'], out['Z_in']['verdict'])
print('Z_mid', [(f"{x['m32']:.2g}", round(x['gap'], 2), f"{x['ratio']:.3g}") for x in zm], round(out['Z_mid']['spread'], 3), out['Z_mid']['verdict'])
print('Z_out', zo, 'N_reh', round(Nreh, 2), out['Z_out']['verdict']); print('ladder ends at', stop)
