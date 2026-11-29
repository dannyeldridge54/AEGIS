"""D2602 parts A, B, D, E (analytic) + verdict once C is in."""
import json, math, os
import numpy as np
MP = 2.435e18; H = 4.96e12; VINF = 3*(H/MP)**2; K0 = 1.67e5; SS = 19.65/6; VOL = 1.11e4
KKa, KKb = 1.43e15, 4.89e15
def m_rt(sg): return MP*math.sqrt(VINF*SS**2*2*sg*K0/1.5)
def m_2t(m32): return 0.348*m32/math.sqrt(VOL)
d01 = json.load(open('field_tests/results/d2601_modulus_fraction.json'))['rows']
pts = sorted((float(k.split('log_m32=')[1]), v['survive']['log_rmax']) for k, v in d01.items() if k.startswith('Z=1.0,') and isinstance(v['survive'], dict))
def logrmax(lm): return float(np.interp(lm, [p[0] for p in pts], [p[1] for p in pts]))
A = {f'sigma={sg:g}': dict(m_rt=m_rt(sg), ok_KKa=m_rt(sg) < KKa, ok_KKb=m_rt(sg) < KKb) for sg in (1, 1e-1, 1e-2, 1e-3, 1e-4)}
sig_a = (KKa/m_rt(1))**2; sig_b = (KKb/m_rt(1))**2
C = json.load(open('field_tests/results/d2602_joint_handover.json')) if os.path.exists('field_tests/results/d2602_joint_handover.json') else {}
E = {}
for sg in (1e-2, 1e-3):
    key = f'sigma={sg:g}'
    if key not in C: E[key] = 'C pending'; continue
    L = C[key]['leftover_energy']; worst_delta = {}
    for lm in np.linspace(12.7, 15.15, 25):
        m32 = 10**lm; w = m_2t(m32)**2/(m_rt(sg)**2 + m_2t(m32)**2); lim = 10**logrmax(lm)
        reff = L*1.6e5
        # largest |delta| allowed: reff + (sqrt(1.5) d w)^2/6 <= lim
        room = lim - reff
        dmax = math.sqrt(6*room)/(math.sqrt(1.5)*w) if room > 0 else 0.0
        worst_delta[f'{lm:.2f}'] = dict(r_eff=reff, r_max=lim, delta_max=dmax, weight=w)
    allok = all(v['delta_max'] >= 3 for v in worst_delta.values()); anyok = all(v['delta_max'] > 0 for v in worst_delta.values())
    E[key] = dict(leftover=L, rows=worst_delta, min_delta_max=min(v['delta_max'] for v in worst_delta.values()), pass_all_delta=allok, pass_some=anyok,
                  in_EFT_a=m_rt(sg) < KKa, in_EFT_b=m_rt(sg) < KKb)
ok = [k for k, v in E.items() if isinstance(v, dict) and v['pass_all_delta'] and v['in_EFT_a']]
cond = [k for k, v in E.items() if isinstance(v, dict) and v['pass_some'] and v['in_EFT_a']]
verdict = 'DERIVED-PASS' if ok else ('DERIVED-CONDITIONAL' if cond else ('pending' if any(v == 'C pending' for v in E.values()) else 'DERIVED-FAIL'))
res = dict(V_inf=VINF, A=A, sigma_max_KKa=sig_a, sigma_max_KKb=sig_b, E=E, dictionary=dict(lambda_needed=VOL**(2/3)/SS, tau_b=VOL**(2/3)), verdict=verdict)
json.dump(res, open('field_tests/results/d2602_joint_potential.json', 'w'), indent=1, default=float)
print('V_inf', VINF, 'm_rt(sigma=1)', f'{m_rt(1):.3g}', 'sigma_max KK(a)', f'{sig_a:.3g}', 'KK(b)', f'{sig_b:.3g}', 'lambda', VOL**(2/3)/SS)
for k, v in E.items(): print(k, v if isinstance(v, str) else {kk: v[kk] for kk in ('leftover', 'min_delta_max', 'pass_all_delta', 'in_EFT_a', 'in_EFT_b')})
print(verdict)
