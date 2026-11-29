"""Fixes for the misses found on review (29 Nov 14:55). Run from the AEGIS repo root.
1. Volume is a switch: AdS reference 1.111e4 or the uplifted 1.92e4 the repo's U9/U10 work uses.
2. m3/2 is the dial; U9 runs backwards to give W0 (W0 was set by hand before).
3. U10's inputs come from wheels: mu <- m3/2, Gamma_phi <- mu, r <- the stored release runs (D2614 S1), not typed-in dials.
4. U11 reads the locked D2616 table (T_rh -> minimum Br_N) as a lookup wheel.
Check: U10 must reproduce the repo's stored D2621 predictions."""
import contextlib, io, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel_engine as W
g = {'__file__': os.path.join(HERE, 'board_run.py'), '__name__': 'b'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'board_run.py')).read(), g)
from aegis_engine import constants as K
from aegis_engine.fields import decays
rz = {'__file__': os.path.abspath('aegis_engine/runs/d2621_zmid.py')}; exec(open('aegis_engine/runs/d2621_zmid.py').read().split('rows = []')[0], rz)   # the repo's own r_of (stored release runs)
B = g['B']; U4 = W.memoize(g['U4']); out = {}

# ---- 2. U9 backwards: m3/2 in, W0 out
u9 = B.wheels['U9 gravitino']; out['U9_backwards'] = W.solve_for(u9, 'W0')
B.swap('U9 gravitino', 'W0 = m32·Vol/(C_K·M_P)')
# ---- 3. U10 as a chain
B.add('U10a modulus mass ratio', 'mu = 0.348·m32/√(Vol)/H_INF', 'CONDITIONAL', 'D2621 line 14', index=B.order.index('U10 ΔN_eff (modulus)'))
B.add('U10b modulus decay rate', 'Gphi = 2·mu³·(H_INF/M_P)²/(48π)', 'CONDITIONAL', 'D2621 line 16', index=B.order.index('U10 ΔN_eff (modulus)'))
RW = W.EngineWheel('U10c release residual', ['delta', 'mu'], ['r_mod'], lambda delta, mu: dict(r_mod=rz['r_of'](delta, mu)))
B.add('U10c release residual', engine=W.memoize(RW), status='CONDITIONAL', note='stored release runs (D2614 S1), interpolated', index=B.order.index('U10 ΔN_eff (modulus)'))
# ---- 4. U11 lookup wheel from the locked D2616 table
T11 = json.load(open('field_tests/results/d2616_batch.json'))['U11']
pts = sorted((float(k.split('=')[1]), v['Br_min_best']['Br_min']) for k, v in T11.items())
def br_min(T_rh):
    x = [math.log(a) for a, _ in pts]; y = [math.log(b) for _, b in pts]
    if not x[0] <= math.log(T_rh) <= x[-1]: return dict(Br_min=float('nan'))
    return dict(Br_min=math.exp(float(np.interp(math.log(T_rh), x, y))))
B.wheels['U11 baryogenesis'] = W.EngineWheel('U11 baryogenesis', ['T_rh'], ['Br_min'], br_min)
B.notes['U11 baryogenesis'] = 'lookup of the locked D2616 table: minimum Br(inflaton -> N N) at M1 ~ 2.2e12'

B.set(H_INF=K.H_INF, Ginf=decays.GINF, m32=1e14, delta=0.02, T_rh=5e8)
for k in ('W0',): B.values.pop(k, None)
B.freeze('H_INF', 'Ginf')

# ---- check: U10 chain vs the repo's stored D2621 predictions (uplifted volume, as the repo ran it)
stored = json.load(open('field_tests/results/d2621_zmid_predictor.json'))['rows']; chk = []
for row in stored:
    B.set(Vol=1.920e4, m32=row['m32'], delta=row['delta']); o = B.spin()['outputs']
    mine = o['U10 ΔN_eff (modulus)']['dN_mod']; chk.append(dict(m32=row['m32'], delta=row['delta'], repo_pred=row['pred'], board=mine, rel=abs(mine/row['pred'] - 1)))
out['U10_vs_repo'] = chk; out['U10_max_rel'] = max(c['rel'] for c in chk)

# ---- 1. volume switch: spin the whole board at both volumes
B.set(m32=1e14, delta=0.02)
for name, vol in (('AdS reference', 1.111e4), ('uplifted (repo U9/U10)', 1.920e4)):
    B.set(Vol=vol); s = B.spin()
    out[name] = dict(spun=len(s['outputs']), unspun=s['unspun'],
                     n_s=s['outputs']['U4 n_s, r, running']['n_s'], W0=s['outputs']['U9 gravitino']['W0'],
                     m_vol=s['outputs']['U5 volume mode']['m_vol'], dN_mod=s['outputs']['U10 ΔN_eff (modulus)']['dN_mod'],
                     Br_min=s['outputs']['U11 baryogenesis']['Br_min'],
                     n_s_lights={'CMB+DESI': W.light(s['outputs']['U4 n_s, r, running']['n_s'], 0.9728, 0.0029)['light'],
                                 'P-ACT-LB': W.light(s['outputs']['U4 n_s, r, running']['n_s'], 0.9752, 0.0030)['light']})
out['links'] = [(l['src'].split()[0], l['dst'].split()[0], l['via']) for l in B.links() if l['kind'] != 'shared dial']
out['shadow'] = {k: v['stops'] for k, v in B.shadow_all().items() if v['stops']}
B.save(os.path.join(HERE, 'goalpost_board.json'))
json.dump(out, open(os.path.join(HERE, 'fix_run_results.json'), 'w'), indent=1, default=str)
print('U9 backwards', out['U9_backwards']); print('U10 vs repo max rel', out['U10_max_rel'])
for c in chk: print('  ', c['m32'], c['delta'], c['repo_pred'], c['board'])
for n in ('AdS reference', 'uplifted (repo U9/U10)'): print(n, out[n])
print('links', out['links']); print('load-bearing', out['shadow'])
