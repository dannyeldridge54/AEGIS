import json, math, time, numpy as np, sys
from multiprocessing import Pool
sys.path.insert(0, '/tmp/claude-0/agentCA'); import coupled_anchored as CA
def f(bl):
    try: return CA.ca(*bl)
    except Exception as e: return dict(beta=bl[0], lam=bl[1], ok=False, verdict='ERR ' + repr(e)[:80])
if __name__ == '__main__':
    t = time.time(); CA.test()
    B = np.round(np.linspace(-0.1, 0.1, 41), 4); Ls = sorted(set(np.round(np.linspace(0.3, 2.5, 23), 4).tolist() + [2/math.sqrt(3), 1/math.sqrt(3)]))
    pts = [(float(b), float(l)) for l in Ls for b in B]
    with Pool(2) as P: res = P.map(f, pts, chunksize=8)
    ok = [r for r in res if r.get('ok')]
    joint = [r for r in ok if r['verdict'].startswith('JOINT')]
    desi_beta = [r for r in ok if r['light_desi'] == 0 and r['light_beta'] == 0]
    best = min(desi_beta, key=lambda r: r['S8']) if desi_beta else None
    summ = dict(n=len(pts), n_ok=len(ok), n_joint=len(joint), n_desiIN_betaIN=len(desi_beta), S8_min_overall=min(r['S8'] for r in ok), S8_max_overall=max(r['S8'] for r in ok),
                best_S8_in_desi_beta_region=best, joint=joint, seconds=round(time.time() - t, 1),
                theta_ref=CA.THETA_REF, zstar=CA.ZSTAR, ref=CA._ref())
    json.dump(dict(summary=summ, points=res), open('/tmp/claude-0/agentCA/scan.json', 'w'), indent=1, default=float)
    print(json.dumps({k: v for k, v in summ.items() if k not in ('joint',)}, indent=1, default=float)[:3000])
