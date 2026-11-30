"""C70: four wheels, one per axis, each swept along the overall volume Vol (and the fold Euler number chi), then intersected.
 GEOMETRY wheel : M_s = M_P/sqrt(Vol), M_KK = M_P/Vol^(2/3); hidden EFT needs Vol > V_clean (U22).
 SCALAR wheel   : C = chi/(4 (2 pi)^3 Vol) -> n_s, r (U4 engine) -> H_inf = pi M_P sqrt(A_s r / 2)  (v6 formula, now with the predicted r).
 QUANTUM wheel  : M_PS from g_L = g_R at M_s(Vol) (C69 one-loop) ; alpha_G^-1(M_s) ; monopoles need M_PS > 3 H_inf (IN), > H_inf (EDGE).
 NEGATIVE-SPACE wheel : BBN / N_eff pulls from the same engine at C (Y_p, D/H, dN_eff), dark-radiation off (psi massive).
Output: per (chi, Vol) the lights of every axis; the window where all four are IN; log-log slopes of every scale vs Vol (the scaling pattern)."""
import contextlib, io, os, sys, math, json, numpy as np
HERE = '/home/claude/wheels'; os.environ['LB_MEM'] = '/tmp/claude-0/-home-claude/9a136476-2aef-52b8-a03c-c23a98d3f716/scratchpad/lb70.sqlite'
os.chdir('/home/claude/dannyeldridge54/aegis')
g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py')).read(), g)
EN, d3, gl, dh = g['EN'], g['d3'], g['gl'], g['dh_light']
ax = {}; exec(open(os.path.join(HERE, 'cloud_runs/c69_ps_axes.py')).read().split("f = lambda lm")[0], ax)
from scipy.optimize import brentq
MP, As = 2.435e18, 2.10e-9
def M_PS_of(Ms):
    ax['M_s'] = Ms
    f = lambda lm: ax['at_Ms'](10**lm)['aL'] - ax['at_Ms'](10**lm)['aR']
    xs = np.linspace(3, math.log10(Ms) - 0.01, 200); v = [f(x) for x in xs]
    r = [brentq(f, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if v[i]*v[i + 1] < 0]
    return (10**r[0], ax['at_Ms'](10**r[0])) if r else (None, None)
rows = []
for chi in (12, 16, 20, 24):
    for lv in np.linspace(3.5, 6.5, 31):
        Vol = 10**lv; C = 12/(4*(2*math.pi)**3*Vol)*chi/12
        try:
            ev = EN['ns']['ev'](d3, 0.0, dict(EN['Hx'].ADOPTED, C=C)); p = EN['ns']['pulls'](ev); t = {x['id']: x['ours'] for x in ev['terms']}
        except Exception:
            rows.append(dict(chi=chi, Vol=Vol, C=C, scalar_engine='out of model range', lights={'scalar:engine': 2.0}, all_IN=False, all_but_hidden=False, M_PS=None)); continue
        ns_l = {x['id']: gl(p[x['id']]) for x in ev['terms'] if x['kind'] == 'gauss' and x['id'] in ('n_s', 'r', 'running') and isinstance(p.get(x['id']), (int, float))}
        r = t.get('r'); H = math.pi*MP*math.sqrt(As*r/2) if r and r > 0 else float('nan')
        Ms = MP/math.sqrt(Vol); Mkk = MP/Vol**(2/3); MPS, cp = M_PS_of(Ms)
        ratio = MPS/H if MPS else 0.0
        L = {'geom:hidden_EFT': 0.0 if Vol > 8.25e5 else 1.0,
             'scalar:n_s': ns_l.get('n_s', 2.0), 'scalar:r': ns_l.get('r', 0.0),
             'quantum:PS_scale': 0.0 if (MPS and 2e6 < MPS < Ms) else 2.0, 'quantum:monopoles': 0.0 if ratio > 3 else (1.0 if ratio > 1 else 2.0),
             'neg:Yp': gl(p['pull_Yp']), 'neg:DH': dh(p['pull_DH'])}
        rows.append(dict(chi=chi, Vol=Vol, C=C, n_s=t.get('n_s'), r=r, H_inf=H, M_s=Ms, M_KK=Mkk, M_PS=MPS, ratio=ratio, aG_inv=(cp or {}).get('aL'), lights=L,
                         all_IN=all(v == 0.0 for v in L.values()), all_but_hidden=all(v == 0.0 for k, v in L.items() if k != 'geom:hidden_EFT')))
# scaling pattern: log-log slopes vs Vol (chi = 24 column)
col = [r_ for r_ in rows if r_['chi'] == 24 and r_.get('M_PS') and r_.get('r')]
lV = np.log10([r_['Vol'] for r_ in col]); slope = {}
for k in ('M_s', 'M_KK', 'H_inf', 'M_PS', 'r'):
    y = np.log10([r_[k] for r_ in col]); slope[k] = float(np.polyfit(lV, y, 1)[0])
win = [(r_['chi'], round(math.log10(r_['Vol']), 2)) for r_ in rows if r_['all_IN']]
win2 = [(r_['chi'], round(math.log10(r_['Vol']), 2), round(r_['ratio'], 2), round(r_['n_s'], 4)) for r_ in rows if r_['all_but_hidden']]
print('SCALING PATTERN (d log X / d log Vol, chi 24):', {k: round(v, 3) for k, v in slope.items()})
print('window ALL four axes IN:', win); print('window all but hidden-EFT (chi, log Vol, M_PS/H, n_s):', win2[:20])
for chi in (12, 24):
    for r_ in rows:
        if r_['chi'] == chi and 'n_s' in r_ and abs(math.log10(r_['Vol']) - round(math.log10(r_['Vol']))) < 0.05:
            print(chi, '%.0e' % r_['Vol'], 'n_s %.4f r %.2e H %.2e M_PS %s ratio %.2f' % (r_['n_s'], r_['r'], r_['H_inf'], ('%.2e' % r_['M_PS']) if r_['M_PS'] else None, r_['ratio']), {k: int(v) for k, v in r_['lights'].items()})
json.dump(dict(rows=rows, slope=slope, window=win, window_but_hidden=win2), open('/home/claude/wheels/cloud_runs/C70_four_axes.json', 'w'), indent=1, default=float)
