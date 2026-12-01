"""C324 host flux-vacuum search with the fast vectorised solver, both cores (multiprocessing)."""
import numpy as np, json, time, warnings, fluxvac as FV
from multiprocessing import Pool
warnings.filterwarnings('ignore')
R = json.load(open('cloud_runs/C324_mirror_ray.json'))
def chunk(seed, n=200000):
    m = FV.Model(R['kappa_eff'], R['c2v'], -72); rng = np.random.default_rng(seed)
    f = rng.integers(-40, 41, (n, 4)).astype(float); h = rng.integers(-40, 41, (n, 4)).astype(float)
    tp = np.einsum('ij,ij->i', h, f @ FV.S.T); k = (tp > 0) & (tp <= 88); f, h, tp = f[k], h[k], tp[k]; out = []
    for z0 in (0.2 + 0.8j, -0.3 + 1.6j):
        z, tau, W0, res, ok = FV.solve_batch(m, f, h, np.full(len(f), z0)); ok &= z.imag >= 0.5
        for i in np.nonzero(ok)[0]: out.append(dict(f=f[i].tolist(), h=h[i].tolist(), N=float(tp[i]), z=[z[i].real, z[i].imag], tau=[tau[i].real, tau[i].imag], W0=float(W0[i]), gs=float(1/tau[i].imag)))
    return len(f), out
if __name__ == '__main__':
    t = time.time(); tried = 0; vac = []
    with Pool(2) as P:
        for n, o in P.imap_unordered(chunk, range(324, 324 + 24)): tried += n; vac += o
    seen = set(); uniq = []
    for v in vac:
        key = (tuple(v['f']), tuple(v['h']), round(v['z'][0], 6), round(v['z'][1], 6))
        if key not in seen: seen.add(key); uniq.append(v)
    weak = [v for v in uniq if v['gs'] <= 0.3]; band = [v for v in uniq if 0.10 <= v['gs'] <= 0.14 and 10 <= v['W0'] <= 11.4]
    W = np.array([v['W0'] for v in uniq]); G = np.array([v['gs'] for v in uniq])
    verdict = 'PASS' if band else ('PARTIAL' if weak else 'MISS')
    out = dict(tried=tried, vacua=len(uniq), weak=len(weak), band=band[:50], n_band=len(band), verdict=verdict, seconds=round(time.time() - t),
               W0_pct=np.percentile(W, [5, 50, 95]).tolist() if len(W) else None, gs_pct=np.percentile(G, [5, 50, 95]).tolist() if len(G) else None,
               weak_sample=sorted(weak, key=lambda v: abs(v['gs'] - 0.12))[:20])
    json.dump(out, open('cloud_runs/C324_flux_vacua.json', 'w'), indent=1)
    print({k: v for k, v in out.items() if k not in ('band', 'weak_sample')}); print('closest weak-coupling vacua:', [(round(v['gs'], 3), round(v['W0'], 3), v['N']) for v in out['weak_sample'][:6]])
