"""D2566 (PREREG_D2566_MIRROR_HOLD): D2559's engine on the chi = -12 side."""
import itertools, json, math
src = open('tools/rings/hold_engine_d2559.py').read().split("Vv, xi0")[0]; g = {}; exec(src, g)
out = {}
for gs in (1/math.sin(math.pi/3), 0.3, 0.1):
    for Ns, W0 in itertools.product((2, 3, 4, 6, 8), (1e-4, 1e-3, 1e-2, 0.1, 1, 10)):
        V, xi = g['make'](-12, gs, W0, 1.0, 2*math.pi/Ns); m = g['minima'](V)
        if m: out[f'gs={gs:.3g},N{Ns},W0={W0:g}'] = dict(xi=xi, minima=m)
hits = {k: [x for x in v['minima'] if 5e3 <= x['Vol'] <= 5e4] for k, v in out.items()}
hits = {k: v for k, v in hits.items() if v}
res = dict(any_minima={k: [(f"{x['Vol']:.3g}", round(x['tau_s'], 2)) for x in v['minima']] for k, v in out.items()}, hits=hits, verdict='MIRROR-HOLDS' if hits else 'NONE')
json.dump(res, open('field_tests/results/d2566_mirror_hold.json', 'w'), indent=1, default=float)
print(res['verdict']); print('minima found:', res['any_minima']); print('in window:', {k: [(f"{x['Vol']:.3g}", round(x['tau_s'], 2), [f'{e:.2g}' for e in x['hess']]) for x in v] for k, v in hits.items()})
