"""C375 search (PREREG_C375_FLUX_WITH_INSTANTONS) - built from the C351 search: sparse integer fluxes, tadpole 1..88, batched Newton over all 43 toric moduli of the mirror, both cores, 20-minute budget."""
import json, time, warnings, os, sys, numpy as np
from multiprocessing import Pool
warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluxmm as FM
_D = np.load(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.npz') else 'cloud_runs/C375_mirror.npz')   # mirror kappa (43 toric), c2, Kahler-cone hyperplanes, stretched-cone tip
KAP, C2, H, TIP = _D['kap'], _D['c2'], _D['H'], _D['tip']
_G = json.load(open('cloud_runs/C375_gv.json')); GQ, GN = np.array(_G['Q'], float), np.array(_G['N'], float); CONE = 0.5
WIN = json.load(open('cloud_runs/C351_windows.json')); BUDGET = 20*60; B = 40   # C376: smaller batches keep both cores busy

def batch(seed):
    m = FM.MMI(KAP, C2, -72, GQ, GN); n = m.n; PCP = FM.cp_map_mm(m, im_base=TIP); rng = np.random.default_rng(seed); L = 2*n + 2
    f = np.zeros((4*B, L)); h = np.zeros((4*B, L))
    for M_ in (f, h):
        for i in range(len(M_)):
            k = rng.integers(3, 9); M_[i, rng.choice(L, k, replace=False)] = rng.integers(-4, 5, k)
    tp = np.einsum('ij,ij->i', h, f @ m.S.T); keep = np.nonzero((tp >= 1) & (tp <= 88))[0][:B]; f, h, tp = f[keep], h[keep], tp[keep]
    if not len(f): return dict(tried=0, conv=0, rej={}, vac=[])
    # C375 D3 (Danny 20:37): every flux choice is tried with ALL moduli turning together - one common phase Re z^a = theta for every a - stepped counterclockwise
    # theta = 0, 1/4, 1/2, 3/4 (one full turn of the axion circle; z -> z + 1 with the matching flux change is the same vacuum, so one turn covers everything)
    f = np.repeat(f, 4, 0); h = np.repeat(h, 4, 0); tp = np.repeat(tp, 4, 0); theta = np.tile([0.0, 0.25, 0.5, 0.75], len(f)//4)
    s = np.repeat(rng.uniform(0.3, 2.0, (len(f)//4, 1)), 4, 0); z0 = theta[:, None]*np.ones((1, n)) + 1j*TIP[None]*s
    z, tau, W0, res, em = FM.newton(m, f, h, z0, iters=100)
    conv = (res < 1e-8) & np.isfinite(res); out, rej = [], dict(not_converged=int((~conv).sum()), outside_cone=0, gs=0, metric=0)
    for i in np.nonzero(conv)[0]:
        if em[i] <= 0 or tau[i].imag <= 0: rej['metric'] += 1; continue
        cone = float((H @ z[i].imag).min())
        if cone < CONE: rej['outside_cone'] += 1; continue
        if m.inst_size(z[i:i+1])[0] > 0.1: rej['instantons_uncontrolled'] = rej.get('instantons_uncontrolled', 0) + 1; continue
        gs = 1/tau[i].imag
        if not (0 < gs < 1): rej['gs'] += 1; continue
        f2, h2, z2, t2 = FM.cp_partner_mm(m, PCP, f[i], h[i], z[i], tau[i]); Dt2 = m.eqs(z2[None], f2[None], h2[None])
        twin = bool(np.allclose(f2, np.round(f2)) and np.allclose(h2, np.round(h2)) and max(np.abs(Dt2[0]).max(), abs(Dt2[1][0])) < 1e-6)   # C376: the opposite-turn twin must also be a vacuum
        out.append(dict(N=float(tp[i]), W0=float(W0[i]), gs=float(gs), cone_min=cone, f=f[i].tolist(), h=h[i].tolist(), twin_ok=twin))
    return dict(tried=len(f), conv=int(conv.sum()), rej=rej, vac=out)

if __name__ == '__main__':
    t = time.time(); tot = dict(tried=0, conv=0); rej = {}; vac = []; seed = 375000
    with Pool(2) as P:
        while time.time() - t < BUDGET:
            for r in P.imap_unordered(batch, range(seed, seed + 8)):
                tot['tried'] += r['tried']; tot['conv'] += r['conv']; vac += r['vac']
                for k, v in r['rej'].items(): rej[k] = rej.get(k, 0) + v
            seed += 8; print(round(time.time() - t), tot, rej, 'accepted', len(vac), flush=True)
            json.dump(dict(seconds=round(time.time() - t), budget=BUDGET, **tot, rejected=rej, accepted=len(vac), best=sorted(vac, key=lambda v: abs(np.log(v['W0']/WIN['W0']['record'])))[:3]),
                      open('cloud_runs/C375_progress.json', 'w'), indent=1, default=float)   # live progress on disk (Danny 17:55), readable any time
    W, G = WIN['W0']['window'], WIN['g_s']['window']
    band = [v for v in vac if W[0] <= v['W0'] <= W[1] and G[0] <= v['gs'] <= G[1]]
    near = sorted(vac, key=lambda v: abs(np.log(v['W0']/WIN['W0']['record'])) + abs(np.log(v['gs']/WIN['g_s']['record'])))[:10]
    verdict = 'PASS' if band else ('PARTIAL' if vac else 'MISS')
    json.dump(dict(verdict=verdict, **tot, rejected=rej, accepted=len(vac), band=band[:20], nearest=near, windows=WIN, seconds=round(time.time() - t)), open('cloud_runs/C375_flux_vacua.json', 'w'), indent=1)
    print('VERDICT', verdict, tot, rej, 'accepted', len(vac), 'band', len(band))
