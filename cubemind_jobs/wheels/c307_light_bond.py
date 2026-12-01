"""C307 (PREREG_C307_LIGHT_BOND): kinetic mixing from the wall separation (2311.10817 eq. 98) on the lead; board must keep every light."""
import os, json, math; os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO
C = CO.Core(); cand = 'quiver_onehost_lbu'; st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
gs, Vol = 0.121, 41491.40973884928
pref = 5*2**10/(math.factorial(4)*math.pi**9)
chi = lambda V: pref/gs/V**(4/3)
A, B = chi(Vol), chi(Vol*gs**-1.5); cen = math.sqrt(A*B); band = (B/100, A*100)
a = C.evaluate(cand, st); res = {}
for nm, e in (('central', cen), ('upper', band[1]), ('lower', band[0])):
    b = C.evaluate(cand, dict(st, eps_D=e))
    res[nm] = dict(eps=e, score=b['score'], changed={k: (a['lights'][k], b['lights'].get(k)) for k in a['lights'] if a['lights'][k] != b['lights'].get(k)},
                   eps_max=b['values'].get('eps_max'), portal_kinetic_ratio=b['values'].get('portal_kinetic_ratio'), dd_ratio=b['values'].get('dd_ratio'))
ok = not res['central']['changed'] and res['central']['score'] <= a['score'] and band[1] < (res['upper']['eps_max'] or 0)
out = dict(prefactor=pref, chi_A=A, chi_B=B, central=cen, band=band, record_eps=a['values'].get('eps_D'), runs=res, verdict='PASS' if ok else 'MISS')
json.dump(out, open('cloud_runs/C307_light_bond.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
