"""C64: fold_wheel.py must reproduce C58–C63 on 467f before it is used on any other fold (E7 validate-before-use, E8 seams)."""
import json, sys, time; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel, FOLD_467f
t = time.time(); W = FoldWheel(json.load(open('/home/claude/wheels/cloud_runs/C58_toric.json'))['coords'], **FOLD_467f); out = W.run(full=True)
expect = dict(ring_rank=29, odd_rank=10, room=13.0, chi_O7=23.0, families_budget=2.0 + 4.68, ps_n=66, ps_best=9.68, ps_breaking=0, spin=[])
got = dict(ring_rank=out['guardrails']['ring_rank'], odd_rank=out['guardrails']['odd_rank'], room=out['room']['room'], chi_O7=out['room']['chi_O7'],
           families_budget=out['families']['budget'], ps_n=out['pati_salam']['n'], ps_best=out['pati_salam']['best'][0], ps_breaking=out['pati_salam']['n_with_breaking_curve'], spin=out['spin'])
seam = {k: (expect[k], got[k], (abs(expect[k] - got[k]) < 1e-6) if isinstance(expect[k], float) else expect[k] == got[k]) for k in expect}
print('guardrails', out['guardrails']); print('SEAM', seam); print('all match:', all(v[2] for v in seam.values()), ' seconds %.0f' % (time.time() - t))
json.dump(dict(out=out, seam=seam), open('/home/claude/wheels/cloud_runs/C64_validate.json', 'w'), indent=1, default=str)
