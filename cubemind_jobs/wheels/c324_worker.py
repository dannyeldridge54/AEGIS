"""C324 second worker (other core, different seed): same search, merged with the first run's file."""
import numpy as np, json, time, sys, fluxvac as FV
seed, secs = int(sys.argv[1]), float(sys.argv[2])
R = json.load(open('cloud_runs/C324_mirror_ray.json')); m = FV.Model(R['kappa_eff'], R['c2v'], -72)
rng = np.random.default_rng(seed); t = time.time(); vac = []; tried = 0
starts = [(x + 1j*y, u + 1j*v) for x in (-0.3, 0.2) for y in (0.6, 1.5) for u in (0.0, 0.5) for v in (4, 8)]
while time.time() - t < secs:
    f = rng.integers(-40, 41, 4).astype(float); h = rng.integers(-40, 41, 4).astype(float); tp = FV.tadpole(f, h)
    if not 0 < tp <= 88: continue
    tried += 1
    for s in m.solve(f, h, starts):
        if s['z'].imag >= 0.5: vac.append(dict(f=f.tolist(), h=h.tolist(), N=tp, z=[s['z'].real, s['z'].imag], tau=[s['tau'].real, s['tau'].imag], W0=float(s['W0']), gs=float(s['gs']))); break
json.dump(dict(seed=seed, tried=tried, vacua=vac), open(f'cloud_runs/C324_flux_vacua_w{seed}.json', 'w'), indent=1)
print('worker', seed, 'tried', tried, 'vacua', len(vac))
