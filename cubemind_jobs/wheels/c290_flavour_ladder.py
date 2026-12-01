"""C290 (PREREG_C290_FLAVOUR_LADDER): flavour ratios as powers of Vol on the matter-generation ladder (step 1/4 or 1/6)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, 'data_registry.json'))); g = lambda k: R[k][0]
X = dict(u_t=g('y_u')/g('y_t'), c_t=g('y_c')/g('y_t'), d_b=g('y_d')/g('y_b'), s_b=g('y_s')/g('y_b'), e_tau=g('y_e')/g('y_tau'), mu_tau=g('y_mu')/g('y_tau'),
         th12=g('ckm_th12'), th23=g('ckm_th23'), th13=g('ckm_th13'))
VOL = 41491.40973884925; LATT = {'1/4': 0.25, '1/6': 1/6}

def hits(lnx, lnV, s, tol):   # lnx: (..., 9); lnV: scalar or (m,) -> hit counts
    lnV = np.asarray(lnV, float)[..., None] if np.ndim(lnV) else lnV
    p = -lnx/lnV; return (np.abs(p - s*np.round(p/s))*lnV <= tol).sum(-1)

def run(tol=0.15, nmc1=20000, nmc2=2000, seed=290):
    rng = np.random.default_rng(seed); lx = np.log(np.array(list(X.values()))); lV = math.log(VOL)
    grid = np.linspace(math.log(1e3), math.log(1e6), 4000); out = {}
    R1 = rng.uniform(math.log(1e-6), 0, (nmc1, 9)); R2 = rng.uniform(math.log(1e-6), 0, (nmc2, 9))
    for name, s in LATT.items():
        h1 = int(hits(lx, lV, s, tol)); mc1 = hits(R1, lV, s, tol); p1 = float((mc1 >= h1).mean())
        hg = hits(lx[None, :], grid, s, tol); h2 = int(hg.max()); best = float(np.exp(grid[hg.argmax()]))
        mc2 = np.array([hits(r[None, :], grid, s, tol).max() for r in R2]); p2 = float((mc2 >= h2).mean())
        p = {k: round(-v/lV, 4) for k, v in zip(X, lx)}
        out[name] = dict(H1=dict(hits=h1, p_raw=p1, p_corr=min(1, 2*p1), exponents=p, which=[k for k, v in zip(X, lx) if hits(v, lV, s, tol)]),
                         H2=dict(hits=h2, best_Vol=best, p_raw=p2, p_corr=min(1, 2*p2), mc_mean=float(mc2.mean())))
    out['PASS'] = any((o['H1']['hits'] >= 7 and o['H1']['p_corr'] < 0.01) or (o['H2']['hits'] >= 7 and o['H2']['p_corr'] < 0.01) for o in out.values())
    return out

def exploratory():
    k = {s: math.log(a)/math.log(b) for s, (a, b) in dict(up=(g('y_u')/g('y_c'), g('y_c')/g('y_t')), down=(g('y_d')/g('y_s'), g('y_s')/g('y_b')), lepton=(g('y_e')/g('y_mu'), g('y_mu')/g('y_tau'))).items()}
    st = json.load(open(os.path.join(HERE, 'cloud_runs', 'C191_fitall_quiver_onehost_lbu.json')))['state']; m32 = 40720540123653.29
    return dict(k_generation_step=k, MN3_power=-math.log(st['knob_MN3']/m32)/math.log(VOL), MN2_power=-math.log(st['knob_MN2']/m32)/math.log(VOL))

if __name__ == '__main__':
    res = dict(tol_015=run(0.15), tol_030=run(0.30), exploratory=exploratory())
    res['verdict'] = 'HIT' if res['tol_015']['PASS'] and any(o['H1']['hits'] >= 7 and o['H1']['p_corr'] < 0.01 for k, o in res['tol_015'].items() if k != 'PASS') else ('LEAD' if res['tol_015']['PASS'] else 'MISS')
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C290_flavour_ladder.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
