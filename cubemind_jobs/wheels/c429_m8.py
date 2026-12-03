import sys, json, numpy as np
sys.path.insert(0, '.'); import fermion as F
from scipy.optimize import least_squares
model = sys.argv[1]; n = F.NPAR[model]; seed = int(sys.argv[2]); ns = int(sys.argv[3])
def res(x):
    try: return np.array(list(F.pulls(F.observables(*F.build(model, x))).values()))
    except Exception: return np.full(15, 1e3)
rng = np.random.default_rng(seed); best = None
for i in range(ns):
    x0 = rng.normal(size=n) * rng.choice([0.1, 1, 3])
    if model == 'M8': x0[[24, 27, 28]] = rng.uniform(0.001, 0.1, 3)
    try: r = least_squares(res, x0, method='trf', max_nfev=2000)
    except Exception: continue
    c = float(np.sum(r.fun ** 2))
    if best is None or c < best[0]: best = (c, r.x)
P = F.pulls(F.observables(*F.build(model, best[1])))
out = dict(model=model, chi2=best[0], x=best[1].tolist(), pulls=P, lights={k: F.light(v) for k, v in P.items()})
if model == 'M8': out['r'] = dict(r_u=abs(best[1][24]), r_d=abs(best[1][27]), r_e=abs(best[1][28]))
json.dump(out, open(f'cloud_runs/C429/{model}_trf.json', 'w'), indent=1, default=float)
print(model, 'chi2 %.2f' % best[0], out.get('r', ''), 'OUT', [k for k, v in out['lights'].items() if v == 'OUT'])
