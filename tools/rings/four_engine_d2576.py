"""D2576 (PREREG_D2576_FOUR_ENGINE): negative space (N), dark photon (D), visible (V), positive space (P) — forward and backward, then reversed."""
import json, math, os
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
Hx = ns['H']; K = 4*(2*math.pi)**3; AS0 = 0.11446; XI = 12*8.89274510040/(4*(2*math.pi)**3); MP = 2.435e18; GS = 1/math.sin(math.pi/3); ALPHA = 1/137.036
DIALS = dict(chi=12.0, c=1.62, alpha_s=0.1175, g_dec=228.75, aD=0.01, delta=1e-4, aN=1e-3)
def dN_of(g_dec, gp=7/8*2): gD = 3 + gp + 7/8*4; return 4/7*gp*(gD/gp)**(4/3)*(10.75/g_dec)**(4/3)
def N(s): s['dN'] = dN_of(s['g_dec']); return s
def D(s):
    gD = math.sqrt(4*math.pi*s['aD']); s['eps'] = 0.36*gD*s['delta']/(16*math.pi**2)
    s['f_e'] = ALPHA*s['eps']**2/(ALPHA*s['eps']**2 + s['aN']); s['p_ann'] = 3.8197e-26*s['f_e']/0.5; s['cmb_ok'] = s['p_ann'] <= 3.2e-28; return s
def P(s): s['Vol'] = (40*s['c']/(27*XI))**3; return s
def V(s):
    E = ns['ev'](1/AS0 - 1/s['alpha_s'], s['dN'], dict(Hx.ADOPTED, C=s['chi']/(K*s['Vol']))); p = ns['pulls'](E); t = {x['id']: x for x in E['terms']}
    s.update(n_s=t['n_s']['ours'], alpha_s_out=t['alpha_s']['ours'], running=t['running']['ours'], pull_DH=p['pull_DH'], pull_Yp=p['pull_Yp'], pull_Neff=p['dNeff'], unmet=ns['unmet'](p),
             M_s=GS**0.25*MP/math.sqrt(4*math.pi*s['Vol'])); return s
KEYS = ['dN', 'eps', 'f_e', 'p_ann', 'Vol', 'n_s', 'alpha_s_out', 'running', 'pull_DH', 'pull_Yp', 'M_s']
def run(order, guess):
    s = dict(DIALS, **guess); last = None
    for it in range(1, 30):
        for e in order: s = e(s)
        cur = [s[k] for k in KEYS]
        if last and all(abs(a/b - 1) < 1e-9 if b else abs(a) < 1e-12 for a, b in zip(cur, last)): return s, it
        last = cur
    return s, None
F, itF = run([N, D, V, P], dict(Vol=1e4)); B, itB = run([P, V, D, N], dict(dN=0.12))
same = all(abs(F[k]/B[k] - 1) < 1e-6 if B[k] else abs(F[k]) < 1e-12 for k in KEYS)
def reverse(s, order):
    rec = {}
    def chi_(): rec['chi'] = brentq(lambda x: V(dict(s, chi=x))['n_s'] - s['n_s'], 2, 30, xtol=1e-9)
    def g_(): rec['g_dec'] = brentq(lambda g: dN_of(g) - brentq(lambda d: V(dict(s, dN=d))['pull_DH'] - s['pull_DH'], 0, 0.6, xtol=1e-10), 50, 1000, xtol=1e-9)
    def c_(): rec['c'] = (s['Vol']**(1/3))*27*XI/40
    def a_(): rec['alpha_s'] = brentq(lambda a: V(dict(s, alpha_s=a))['alpha_s_out'] - s['alpha_s_out'], 0.110, 0.125, xtol=1e-12)
    for f in order: f()
    return rec, [chi_, g_, c_, a_]
rF, _ = reverse(F, []); rF = {}
fs = None
def do(s, seq):
    rec = {}
    names = {'chi': lambda: brentq(lambda x: V(dict(s, chi=x))['n_s'] - s['n_s'], 2, 30, xtol=1e-9),
             'g_dec': lambda: brentq(lambda g: dN_of(g) - brentq(lambda d: V(dict(s, dN=d))['pull_DH'] - s['pull_DH'], 0, 0.6, xtol=1e-11), 50, 1000, xtol=1e-9),
             'c': lambda: (s['Vol']**(1/3))*27*XI/40,
             'alpha_s': lambda: brentq(lambda a: V(dict(s, alpha_s=a))['alpha_s_out'] - s['alpha_s_out'], 0.110, 0.125, xtol=1e-12)}
    for k in seq: rec[k] = names[k]()
    return rec
recF = do(F, ['chi', 'g_dec', 'c', 'alpha_s']); recB = do(B, ['alpha_s', 'c', 'g_dec', 'chi'])
agree = all(abs(recF[k]/recB[k] - 1) < 1e-4 and abs(recF[k]/DIALS[k] - 1) < 1e-4 for k in recF)
out = dict(forward=dict(iterations=itF, fixed_point={k: F[k] for k in KEYS}), backward=dict(iterations=itB, fixed_point={k: B[k] for k in KEYS}), req1_same_fixed_point=same,
           reverse_forward_order=recF, reverse_backward_order=recB, req2_dials_agree=agree,
           goals=dict(engine_unmet=F['unmet'], cmb_ok=F['cmb_ok'], Vol=F['Vol'], hold_window=5e3 <= F['Vol'] <= 5e4),
           verdict='SAME-RESULTS' if same and agree else 'DIFFERENT')
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2576_four_engine.json'), 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
