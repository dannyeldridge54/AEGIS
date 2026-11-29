"""D2615 (PREREG_D2615_TILT_UPLIFTED)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'rings')
src = open(os.path.join(R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(R, 'four_engine_d2576.py')}; exec(src, E)
from aegis_engine import store
ns = E['ns']; K = E['K']; d3 = 1/E['AS0'] - 1/E['DIALS']['alpha_s']
def V(chi, vol, dN):
    p = ns['pulls'](ns['ev'](d3, dN, dict(E['Hx'].ADOPTED, C=chi/(K*vol)))); E2 = ns['ev'](d3, dN, dict(E['Hx'].ADOPTED, C=chi/(K*vol)))
    t = {x['id']: x for x in E2['terms']}; return dict(n_s=t['n_s']['ours'], running=t['running']['ours'], pull_ns=p.get('n_s'), unmet=ns['unmet'](p))
VOLS = dict(ads=1.111e4, up43=1.400e4, up2=1.920e4); out = dict(rows={}, windows={}, M_s={})
ref = V(12, VOLS['ads'], 0.134)['n_s']
for vn, vol in VOLS.items():
    out['M_s'][vn] = E['GS']**0.25*E['MP']/math.sqrt(4*math.pi*vol)
    for dN in (0.134, 0.166):
        win = []
        for chi in range(4, 31, 2):
            r = V(chi, vol, dN); out['rows'][f'{vn},chi={chi},dN={dN}'] = r
            if not r['unmet']: win.append(chi)
            store.put('tilt', 'v1', dict(vol=vol, chi=chi, dN=dN), r, category='inflation/tilt', lock='PREREG_D2615')
        cn = min(range(4, 31, 2), key=lambda c: abs(V(c, vol, dN)['n_s'] - ref))
        out['windows'][f'{vn},dN={dN}'] = dict(window=win, chi12_passes=12 in win, chi_centring=cn)
comp = {}
for vn, vol in VOLS.items():
    need = 12*vol/VOLS['ads']; ch = int(round(need/2)*2); v1 = out['windows'][f'{vn},dN=0.134']['chi_centring']
    comp[vn] = dict(V1_engine_chi=v1, V2_analytic_chi=need, V3_engine_at_V2=V(ch, vol, 0.134)['n_s'], ref_n_s=ref, agree=abs(v1 - need) <= 2)
out['compass'] = comp
for vn in VOLS:
    w = out['windows'][f'{vn},dN=0.134']; out['windows'][f'{vn},dN=0.134']['verdict'] = 'CHI12-PASSES' if w['chi12_passes'] else (f"CHI-MOVES-TO {w['window']}" if w['window'] else 'NO-WINDOW')
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', '..', 'field_tests', 'results', 'd2615_tilt_uplifted.json'), 'w'), indent=1, default=float)
for k, v in out['windows'].items(): print(k, v)
print('M_s', {k: f'{v:.3g}' for k, v in out['M_s'].items()}); print('compass', comp)
