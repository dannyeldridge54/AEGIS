"""D2564 (PREREG_D2564_NEGATIVE_SPACE_ENGINE)."""
import json, math
import numpy as np
src = open('tools/rings/dark_engine_d2563.py').read().split("m32 = 2.6e5")[0]; g = {}; exec(src, g)
rows = [r for r in g['rows'] if r['D1'] and r['D2'] and r['D3']]; ALPHA = g['ALPHA']
ok = []
for r in rows:
    pref = r['p_ann']/0.5
    for aN in np.logspace(-6, -1, 11):
        fe = 0.5*ALPHA*r['eps']**2/(ALPHA*r['eps']**2 + aN); p = fe*pref
        if p <= 3.2e-28: ok.append(dict(r, alpha_N=aN, f_e=fe, p_new=p))
dn = {}
for nW in (2, 4):
    gp = 7/8*nW; gD = 3 + gp + 7/8*4
    for gv in (106.75, 228.75): dn[f'g_psi={gp:.3g},g_vis_dec={gv}'] = 4/7*gp*(gD/gp)**(4/3)*(10.75/gv)**(4/3)
inwin = {k: v for k, v in dn.items() if 0.04 <= v <= 0.29}
out = dict(n_D1D3=len(rows), n_pass_D4=len(ok), alpha_N_range=(min(x['alpha_N'] for x in ok), max(x['alpha_N'] for x in ok)) if ok else None,
           dNeff=dn, dNeff_in_window=inwin, verdict='NEGATIVE-SPACE-FIT' if ok and inwin else 'NONE')
json.dump(out, open('field_tests/results/d2564_negative_space.json', 'w'), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
