"""C65c: fold f3bb510d7d6a through the fold wheel (guardrails first)."""
import json, sys, time; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel
T = json.load(open('C65_f3bb_toric.json')); t = time.time()
FOLD_f3bb = dict(o7_ray=T['ray_of']['4'], clusters={int(k): v for k, v in T['clusters'].items()}, pair=((0, 1),), h11_minus=5, h21_minus=14)
W = FoldWheel(T['coords'], **FOLD_f3bb); out = W.run(full=True)
for k, v in out.items(): print(k, ':', v if k != 'curves' else {kk: vv for kk, vv in v.items() if vv != -2})
print('seconds %.0f' % (time.time() - t)); json.dump(dict(fold=FOLD_f3bb, out=out), open('C65_f3bb_wheel.json', 'w'), indent=1, default=str)
