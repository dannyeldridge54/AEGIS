"""D2443: a kappa = 2 in both locked models, unchanged otherwise: D2424's hand-over model (coupled_ramp.run) and D2437's two-field n_s/r model."""
import json, sys, io, contextlib, importlib.util, time
def load(path, cut):
    src = open(path).read().split(cut)[0]; ns = {'__name__': 'm'}; exec(src, ns); return ns
A = load('tools/bridge/coupled_ramp.py', "\nout = {'y_end': YE}")
B = load('tools/bridge/two_field_ns_r.py', "\nres = {}")
out = {}
t0 = time.time(); out['handover_ak2'] = A['run'](0.1, 2.0); out['handover_seconds'] = time.time() - t0; print(out['handover_ak2'], flush=True)
json.dump(out, open('field_tests/results/d2443_ak2.json', 'w'), indent=1, default=float)
for name, c, r in (('control', False, False), ('copy_plus_racetrack_ak2', True, True)):
    t0 = time.time(); o = B['run'](c, r, ak=2.0); o['seconds'] = time.time() - t0; out['nsr_' + name] = o; print(name, o, flush=True)
    json.dump(out, open('field_tests/results/d2443_ak2.json', 'w'), indent=1, default=float)
