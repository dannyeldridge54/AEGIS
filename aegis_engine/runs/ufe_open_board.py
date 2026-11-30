import json, math, os, sys
import numpy as np
from scipy.optimize import brentq, minimize_scalar
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'cubemind_jobs/wheels'))
import wheel_engine as W
from aegis_engine import constants as K
from aegis_engine.fields import release, decays
from tools.janus_astro import bbn
R = 'tools/rings'; src = open(os.path.join(ROOT, R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
FE = {'__name__': 'm', '__file__': os.path.join(ROOT, R, 'four_engine_d2576.py')}; exec(src, FE)
def med_vote(vals, tol, names):
    m = float(np.median(vals)); sp = max(abs(v - m) for v in vals)/abs(m) if m else 0
    out = dict(zip(names, vals)); out.update(median=m, spread=sp, verdict='TRIANGULATED' if sp <= tol else 'SPLIT')
    if sp > tol: out['outlier'] = names[int(np.argmax([abs(v - m) for v in vals]))]
    return out
def light(v, c, s): z = (v - c)/s; return 'IN' if abs(z) <= 1 else ('EDGE' if abs(z) <= 2 else 'OUT')
res = {}
# ---- U8 g_s / U9 W0
gs = med_vote([K.G_S, FE['GS'], 0.23], 0.01, ['V1_constants', 'V2_four_engine', 'V3_wheels_board'])
res['U8_g_s'] = gs
B = W.Board({}); B.add('U8 coupling', 'C_K = sqrt(g_s/(8*π))', 'OPEN', 'g_s by median vote'); B.add('U9 gravitino', 'W0 = Vol*m32/(C_K*M_P)', 'CONDITIONAL', 'window D2616')
# ---- U10 three ways, U19 three ways, per grid point
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']; cur = {}
for x in S1: cur.setdefault(x['mu'], []).append((x['delta'], x['r_osc']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(a) for a, b in sorted(cur[m])], [math.log(b) for a, b in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
SM = 0.5*1.2533141373155003*0.9391993506466255
def f_closed(s):
    Rr = brentq(lambda R_: 4*math.log(R_) - 4*math.log(s) - math.log1p(R_), s*0.5, 10*s**(4/3) + 10); y = SM*Rr; return 2.858*y/(1 + y)
OMB = 0.02237; grid = []
for m32 in (2.72e12, 1e13, 1e14, 9.93e14):
    B.set(g_s=gs['median'], Vol=1.92e4, m32=m32, M_P=K.MP); w0 = B.spin()['outputs']['U9 gravitino']['W0']
    for d in (0.01, 0.02, 0.05):
        mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(d, mu); H0 = mu/release.MH_STOP
        o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
        Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); s = r*math.sqrt(decays.GINF/Gphi)
        dn_eng = o['dN'] - 0.134*o['D']**(-4/3); u10 = med_vote([f_closed(s), dn_eng, 1.65*s], 0.05, ['V1_closed_D2626', 'V2_engine', 'V3_linear_D2621'])
        dNt = 0.134*o['D']**(-4/3) + u10['V2_engine']
        yp = [bbn.Yp_mass(OMB, dNt, 'primat'), bbn.Yp_mass(OMB, dNt, 'parthenope')]; dh = [bbn.DH(OMB, dNt, 'primat'), bbn.DH(OMB, dNt, 'parthenope')]
        ev = FE['ns']['ev'](1/FE['AS0'] - 1/0.1175, dNt, dict(FE['Hx'].ADOPTED, C=12/(FE['K']*1.92e4))); pl = FE['ns']['pulls'](ev)
        sYp, sDH = bbn.sigma(OMB, dNt, 'primat')
        lights = dict(Yp_primat=light(yp[0], 0.245, math.hypot(0.003, sYp)), Yp_parth=light(yp[1], 0.245, math.hypot(0.003, sYp)), Yp_four_engine=('IN' if abs(pl['pull_Yp']) <= 1 else 'EDGE' if abs(pl['pull_Yp']) <= 2 else 'OUT'),
                      DH_primat=light(dh[0], 2.547e-5, math.hypot(0.025e-5, sDH)), DH_parth=light(dh[1], 2.547e-5, math.hypot(0.025e-5, sDH)), DH_four_engine=('IN' if abs(pl['pull_DH']) <= 1 else 'EDGE' if abs(pl['pull_DH']) <= 2 else 'OUT'))
        u19 = dict(Yp=dict(primat=yp[0], parthenope=yp[1], spread=abs(yp[0] - yp[1])/yp[0], verdict='TRIANGULATED' if abs(yp[0] - yp[1])/yp[0] <= 0.005 and lights['Yp_primat'] == lights['Yp_parth'] == lights['Yp_four_engine'] else 'SPLIT'),
                   DH=dict(primat=dh[0], parthenope=dh[1], spread=abs(dh[0] - dh[1])/dh[0], verdict='TRIANGULATED' if abs(dh[0] - dh[1])/dh[0] <= 0.03 and lights['DH_primat'] == lights['DH_parth'] == lights['DH_four_engine'] else 'SPLIT'),
                   lights=lights, four_engine_pulls=dict(Yp=pl['pull_Yp'], DH=pl['pull_DH']))
        grid.append(dict(m32=m32, delta=d, W0=w0, s=s, U10=u10, dNeff_total=dNt, dNeff_light='IN' if dNt <= 0.30 else 'OUT', U19=u19))
        print(f"{m32:.2e} d={d} W0={w0:.3g} s={s:.3g} dN_mod={u10['median']:.4g} [{u10['verdict']}] dNt={dNt:.3f} Yp {yp[0]:.4f}/{yp[1]:.4f} {u19['Yp']['verdict']} DH {dh[0]:.3e}/{dh[1]:.3e} {u19['DH']['verdict']} {lights}", flush=True)
res['grid'] = grid
# ---- U11 three ways
T11 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2616_batch.json')))['U11']
pts = sorted((float(k.split('=')[1]), v['Br_min_best']['Br_min']) for k, v in T11.items())
m3, v, minf = 0.050e-9, 174.0, 4.40e12
def br(M1, Trh): return K.YB_TARGET/((28/79)*3*M1*m3/(16*math.pi*v*v)*1.5*Trh/minf)
u11 = {}
for Trh in (3.7e8, 5e8, 8.9e8):
    v1 = br(minf/2, Trh); v2 = math.exp(float(np.interp(math.log(Trh), [math.log(a) for a, _ in pts], [math.log(b) for _, b in pts])))
    v3 = minimize_scalar(lambda lM: br(math.exp(lM), Trh) if math.exp(lM) <= minf/2 else 1e9, bounds=(math.log(1e9), math.log(minf/2)), method='bounded'); v3 = float(v3.fun)
    u11[f'T_rh={Trh:.2g}'] = dict(med_vote([v1, v2, v3], 0.02, ['V1_closed_M1=m_inf/2', 'V2_D2616_table', 'V3_min_over_M1']), feasible=bool(np.median([v1, v2, v3]) <= 1))
res['U11_Br_min'] = u11
res['U14_alpha_s'] = dict(med_vote([0.1177, 0.1185, 0.1175], 0.01, ['V1_one_pair', 'V2_three_pairs', 'V3_D2339_fit']), light_vs_PDG=light(np.median([0.1177, 0.1185, 0.1175]), 0.1180, 0.0009), note='record lookups, not recomputed')
res['U13_m_h'] = dict(status='OPEN', needs='matching formula at the SUSY scale (1706.00013 / 1307.3536 fits) + tan beta + stop mixing')
res['U21_one_fold'] = dict(status='OPEN', needs='an explicit CY/F-theory geometry with the v6 properties (U21a counter blocks chi 18 + P^2)')
B.save(os.path.join(ROOT, 'field_tests/results/d2636_board.json'))
json.dump(res, open(os.path.join(ROOT, 'field_tests/results/d2636_ufe_open_board.json'), 'w'), indent=1, default=str)
print('U8', gs); print('U11', {k: (round(v['median'], 5), v['verdict'], v['feasible']) for k, v in u11.items()}); print('U14', res['U14_alpha_s'])
