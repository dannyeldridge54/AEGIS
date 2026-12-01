"""C300 (PREREG_C300_THREAD_DE): knob_w0/wa off, (w0, wa) from the thread; refit all free dials of the lead."""
import os, json
os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO, fit as FT
C = CO.Core(); cand = 'quiver_onehost_lbu'; st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
def prob(s):
    P = FT.Problem(C, cand, s); P.keys = [k for k in P.keys if s.get(k) is not None]; P.fixed = {k: v for k, v in s.items() if k not in P.keys}
    P.box = {k: P.box[k] for k in P.keys}; P.lin = {k: P.lin[k] for k in P.keys}; return P
P0 = prob(st); e0 = P0.eval(P0.to_u(st))
s1 = dict(st, knob_w0=None, knob_wa=None); P1 = prob(s1); u1 = P1.to_u(s1); e1 = P1.eval(u1)
u, e, J, hist = FT.lm(P1, u1, log=lambda *a: None)
if not (FT.phi(e) < FT.phi(e1) and e['score'] <= e1['score']): u, e = u1, e1
vals = C.evaluate(cand, P1.to_state(u))['values']; ds = e['score'] - e0['score']; dphi = FT.phi(e) - FT.phi(e0)
out = dict(record=dict(score=e0['score'], phi=FT.phi(e0)), start=dict(score=e1['score'], phi=FT.phi(e1)), refit=dict(score=e['score'], phi=FT.phi(e)),
           thread=dict(amp=P1.to_state(u).get('thread_amp'), w0=vals.get('w0_thread'), wa=vals.get('wa_thread')),
           flipped=sorted(k for k, v in e['lights'].items() if v != 'IN' and e0['lights'].get(k) == 'IN'),
           verdict='ADOPT' if ds == 0 and dphi <= 2 else ('PARTIAL' if ds <= 2 else 'REJECT'))
json.dump(out, open('cloud_runs/C300_thread.json', 'w'), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
