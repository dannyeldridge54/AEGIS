"""D2448: a kappa = 3 and 4 in both locked models, unchanged otherwise (same loader as D2443)."""
import json, time
def load(path, cut):
    src = open(path).read().split(cut)[0]; ns = {'__name__': 'm'}; exec(src, ns); return ns
A = load('tools/bridge/coupled_ramp.py', "\nout = {'y_end': YE}")
B = load('tools/bridge/two_field_ns_r.py', "\nres = {}")
out = {}
o = B['run'](False, False); out['nsr_control'] = o; print('control', o, flush=True)
for ak in (3.0, 4.0):
    t0 = time.time(); out[f'handover_ak{ak:g}'] = A['run'](0.1, ak); out[f'handover_ak{ak:g}']['seconds'] = time.time() - t0; print(ak, out[f'handover_ak{ak:g}'], flush=True)
    json.dump(out, open('field_tests/results/d2448_ak34.json', 'w'), indent=1, default=float)
    o = B['run'](True, True, ak=ak); out[f'nsr_ak{ak:g}'] = o; print(ak, o, flush=True)
    json.dump(out, open('field_tests/results/d2448_ak34.json', 'w'), indent=1, default=float)
