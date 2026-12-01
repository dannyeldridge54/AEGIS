"""C295 (PREREG_C295_LEPTON_CIRCULANT): rail on, lepton knobs off, refit the rest with sieve.fit; control = rail off reproduces the record."""
import os, json, time
os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO, fit as FT
C = CO.Core(); cand = 'quiver_onehost_lbu'; st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
def prob(s):
    P = FT.Problem(C, cand, s); P.keys = [k for k in P.keys if s.get(k) is not None]; P.fixed = {k: v for k, v in s.items() if k not in P.keys}
    P.box = {k: P.box[k] for k in P.keys}; P.lin = {k: P.lin[k] for k in P.keys}; return P
P0 = prob(st); e0 = P0.eval(P0.to_u(st)); phi0 = FT.phi(e0)
s1 = dict(st, knob_eps_lepton=None, knob_q_lepton=None, lepton_circulant=1.0)
P1 = prob(s1); u1 = P1.to_u(s1); e1 = P1.eval(u1); phi1_start = FT.phi(e1)
u, e, J, hist = FT.lm(P1, u1, log=lambda *a: None); phi1 = FT.phi(e) if FT.phi(e) < phi1_start and e['score'] <= e1['score'] else phi1_start
if phi1 == phi1_start: e = e1; u = u1
out = dict(control=dict(score=e0['score'], phi=phi0), rail_on_start=dict(score=e1['score'], phi=phi1_start), rail_on_refit=dict(score=e['score'], phi=phi1),
           lepton_light=e['lights'].get('U42:lepton_masses'), not_in=sorted(k for k, v in e['lights'].items() if v != 'IN'),
           PASS=bool(e['lights'].get('U42:lepton_masses') == 'IN' and e['score'] == e0['score'] and phi1 <= phi0 + 2), state=P1.to_state(u))
json.dump(out, open('cloud_runs/C295_lepton_circulant.json', 'w'), indent=1, default=float); print(json.dumps({k: v for k, v in out.items() if k != 'state'}, indent=1, default=float))
