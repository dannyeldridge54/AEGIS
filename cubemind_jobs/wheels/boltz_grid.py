"""C164 speed: the early-universe numbers the song takes from CAMB (z*, r_s*, r_drag) depend only on omega_b and omega_c (dark energy and H0 do not act before
recombination at any level the data can see). Computed once on a grid with CAMB, interpolated with bicubic splines, checked against direct CAMB at random points;
outside the grid the song falls back to direct CAMB. python boltz_grid.py -> cloud_runs/boltz_grid.npz + accuracy check"""
import os, sys, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FN = os.path.join(HERE, 'cloud_runs', 'boltz_grid.npz')
OB = np.linspace(0.0195, 0.0255, 25); OC = np.linspace(0.095, 0.145, 25)
_S = None
def build():
    import boltz as BZ
    Z = {k: np.zeros((len(OB), len(OC))) for k in ('zstar', 'rstar', 'rdrag')}
    for i, b in enumerate(OB):
        for j, c in enumerate(OC):
            d = BZ.derived(round(float(b), 6), round(float(c), 6), 67.5, -1.0, 0.0)
            for k in Z: Z[k][i, j] = d[k]
    np.savez(FN, OB=OB, OC=OC, **Z)
def splines():
    global _S
    if _S is None:
        if not os.path.exists(FN): build()
        from scipy.interpolate import RectBivariateSpline as RB
        g = np.load(FN); _S = {k: RB(g['OB'], g['OC'], g[k], kx=3, ky=3) for k in ('zstar', 'rstar', 'rdrag')}
    return _S
def derived(ombh2, omch2):
    if not (OB[0] <= ombh2 <= OB[-1] and OC[0] <= omch2 <= OC[-1]): return None   # outside: caller uses CAMB directly
    S = splines(); return {k: float(S[k](ombh2, omch2)[0, 0]) for k in S}
def check(n=12, seed=1):
    import boltz as BZ; rng = np.random.default_rng(seed); worst = {}
    for _ in range(n):
        b, c, H, w0, wa = rng.uniform(0.0205, 0.0245), rng.uniform(0.105, 0.135), rng.uniform(62, 76), rng.uniform(-1.2, -0.7), rng.uniform(-1.0, 0.5)
        t = BZ.derived(round(b, 6), round(c, 6), round(H, 4), round(w0, 4), round(wa, 4)); e = derived(b, c)
        for k in e: worst[k] = max(worst.get(k, 0), abs(e[k]/t[k] - 1))
    return worst
if __name__ == '__main__':
    t = time.time(); build(); print(f'grid built in {time.time() - t:.0f} s'); w = check(); print('worst relative error vs direct CAMB (random omega_b, omega_c, H0, w0, wa):', {k: f'{v:.1e}' for k, v in w.items()})
    json.dump(w, open(os.path.join(HERE, 'cloud_runs', 'boltz_grid_check.json'), 'w'))
