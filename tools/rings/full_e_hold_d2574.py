"""D2574 (PREREG_D2574_FULL_E_HOLD)."""
import itertools, json, math
src = open('tools/rings/hold_engine_d2559.py').read().split("Vv, xi0")[0]; g = {}; exec(src, g)
Z3 = 1.2020569; target = 12*8.89274510040/(4*(2*math.pi)**3)
gs_eff = (target/(12*Z3/(2*(2*math.pi)**3)))**(-2/3)
out = dict(xi_abs=target, gs_eff=gs_eff, A={}, B={})
for chi in (-12, 12):
    for Ns, W0 in itertools.product((2, 3, 4, 6, 8), (1e-4, 1e-3, 1e-2, 0.1, 1, 10)):
        V, xi = g['make'](chi, gs_eff, W0, 1.0, 2*math.pi/Ns); m = [x for x in g['minima'](V) if x['Vol'] < 1e12]
        if m: out['A'][f'chi{chi},N{Ns},W0={W0:g}'] = m
    for Ns, W0, Nb in itertools.product((2, 4, 8), (1e-4, 1e-2, 1), (10, 30, 100, 300)):
        V, xi = g['make'](chi, gs_eff, W0, 1.0, 2*math.pi/Ns, 1.0, 2*math.pi/Nb); m = [x for x in g['minima'](V) if x['Vol'] < 1e12]
        if m: out['B'][f'chi{chi},N{Ns},W0={W0:g},Nb{Nb}'] = m
hits = {lab: {k: [x for x in v if 5e3 <= x['Vol'] <= 5e4] for k, v in out[lab].items()} for lab in ('A', 'B')}
hits = {lab: {k: v for k, v in d.items() if v} for lab, d in hits.items()}
out['hits'] = hits; out['verdict'] = 'FULL-E-HOLDS' if hits['A'] or hits['B'] else 'NONE'
json.dump(out, open('field_tests/results/d2574_full_e_hold.json', 'w'), indent=1, default=float)
print('xi', round(target, 4), 'gs_eff', round(gs_eff, 3), out['verdict'])
for lab in ('A', 'B'): print(lab, {k: [(f"{x['Vol']:.3g}", round(x['tau_s'], 2)) for x in v] for k, v in out[lab].items()})
print('hits', {lab: {k: [(f"{x['Vol']:.3g}", round(x['tau_s'], 2), [f'{e:.2g}' for e in x['hess']]) for x in v] for k, v in d.items()} for lab, d in hits.items()})
