"""D2602 part C: D2418 hand-over at k = 10 with K = sigma K0 (code reused unchanged)."""
import json, sys
src = open('tools/bridge/two_object_handover.py').read().split("out={'path'")[0]
ns = {}; exec(src, ns)
out = {}
for sg in (1e-2, 1e-3):
    r = ns['run'](0.1, 10, K=ns['K0']*sg); out[f'sigma={sg:g}'] = r; print(r, flush=True)
    json.dump(out, open('field_tests/results/d2602_joint_handover.json', 'w'), indent=1, default=float)
