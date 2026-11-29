"""D2454: a kappa = pi and pi/2 (rank-3 hidden SO/Sp(6), dual Coxeter 4, S-coefficient 1 or 1/2) in both locked models, unchanged otherwise."""
import json, time, math
def load(path, cut):
    src = open(path).read().split(cut)[0]; ns = {'__name__': 'm'}; exec(src, ns); return ns
A = load('tools/bridge/coupled_ramp.py', "\nout = {'y_end': YE}")
B = load('tools/bridge/two_field_ns_r.py', "\nres = {}")
out = {}
o = B['run'](False, False); out['nsr_control'] = o; print('control', o, flush=True)
for name, ak in (('pi', math.pi), ('pi_over_2', math.pi / 2)):
    t0 = time.time(); out['handover_' + name] = A['run'](0.1, ak); out['handover_' + name]['seconds'] = time.time() - t0; print(name, out['handover_' + name], flush=True)
    json.dump(out, open('field_tests/results/d2454_akpi.json', 'w'), indent=1, default=float)
    o = B['run'](True, True, ak=ak); out['nsr_' + name] = o; print(name, o, flush=True)
    json.dump(out, open('field_tests/results/d2454_akpi.json', 'w'), indent=1, default=float)
