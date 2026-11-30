"""Multi-anchor triangulation (GPS fix) with internal triangulation - the helix made quantitative.
Every rung (a quantity the whole field must agree on) is measured at the same time from several ANCHORS (independent strands); each anchor brings a value
and a sigma, and the sigma comes from the wheel's own internal triangulation (breathing radius = how far that strand can move before its lights flip).
The fix is the weighted common value per rung; residuals say which anchor disagrees; a leave-one-out (centre flip) re-fix with each anchor removed names the
culprit: the anchor whose removal restores consistency carries the broken assumption. Candidates run in parallel.
Rungs and anchors (log-space where scale-free):
  ln Vol      : C-strand n_s (Vol_C = Vol_ref chi/chi_ref, sigma 0.20 from the breathing radius)  |  P-strand D-term slice reach at alpha_L (one-sided: Vol <= r tau_B^1.5)
  ln tau_B    : data alpha_L^-1(M_s) = 40.83 (sigma 0.02 from the running)  |  G-strand: tau_B the slice needs to reach Vol_C
  ln(tC/tB)   : data running aR/aL at M_PS (window 1.73-1.82)  |  G-strand geometry at the balance point
  g_s         : P-strand couplings (must sit in (0,1))."""
import json, glob, pickle, sys, os, math, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); CR = os.path.join(HERE, 'cloud_runs'); sys.path.insert(0, HERE)
VOL_REF, CHI_REF, TAU_B, S_VOL, S_TAU = 2.055e4, 24.0, 40.83, 0.20, 0.02
def hodge_of(h):
    for f in glob.glob(f'{CR}/C90tri_[01].json') + glob.glob(f'{CR}/C84_triangle_[01].json'):
        for r in json.load(open(f)):
            if r.get('hash') == h and r.get('hodge'): return r['hodge']
    I = json.load(open(f'{CR}/c90_index.json')).get(h, {}); return I.get('hodge')
def fix(row):
    import helix as HX
    key, A_, B_, C_, F, budget, bulk = row
    try:
        c, W = HX.load(key); lab = W.lab; A, B, C = (lab.index((x, -1)) for x in (A_, B_, C_)); F = np.array(F); cA = (budget - bulk)/4
        hod = hodge_of(c['hash']); chi = 2*(hod[1] - hod[0])
        P = HX.strand_P(W, A, B, C, F, cA, starts=6)
        if not P: return dict(key=key, error='no slice point')
        r = P['Vol_P']/TAU_B**1.5
        anchors = {
          'lnVol': [('C:n_s', math.log(VOL_REF*chi/CHI_REF), S_VOL), ('P:slice_reach<=', math.log(P['Vol_P']), None)],
          'lntauB': [('data:alpha_L', math.log(TAU_B), S_TAU), ('G:slice_needs', math.log((VOL_REF*chi/CHI_REF/r)**(2/3)), S_VOL*2/3)],
          'lnPS': [('data:running', math.log(1.775), 0.025), ('G:geometry', math.log(max(P['ps_ratio'], 1e-9)), 0.05)]}
        out = dict(key=key, chi=chi, rungs={}, culprit={})
        for rung, an in anchors.items():
            two = [a for a in an if a[2] is not None]; w = np.array([1/s**2 for _, _, s in two]); v = np.array([x for _, x, _ in two])
            fixv = float((w*v).sum()/w.sum()); chi2 = float((w*(v - fixv)**2).sum())
            one = [a for a in an if a[2] is None]
            if one and rung == 'lnVol': chi2 += max(0.0, (an[0][1] - one[0][1])/S_VOL)**2   # one-sided: the slice must reach the n_s volume
            out['rungs'][rung] = dict(fix=fixv, chi2=chi2, anchors={n: x for n, x, _ in an})
            if chi2 > 4: out['culprit'][rung] = max(two, key=lambda a: abs(a[1] - fixv)/a[2])[0] if len(two) > 1 else one[0][0]
        out['gs'] = P['gs']; out['T'] = sum(x['chi2'] for x in out['rungs'].values()) + (0 if (P['gs'] and 0 < P['gs'] < 1) else 25)
        return out
    except Exception as ex: return dict(key=key, error=repr(ex)[:80])
def joint(row, drop=None, starts=6):
    """Internal triangulation: ONE Kahler point J for every anchor at once (scale tau_B free in log space), total chi2 minimised;
    drop = an anchor name to leave out (the centre flip / leave-one-out)."""
    import helix as HX
    from scipy.optimize import linprog, minimize
    key, A_, B_, C_, F, budget, bulk = row
    c, W = HX.load(key); lab = W.lab; A, B, C = (lab.index((x, -1)) for x in (A_, B_, C_)); F = np.array(F); cA = (budget - bulk)/4
    hod = hodge_of(c['hash']); chi = 2*(hod[1] - hod[0]); lnVC = math.log(VOL_REF*chi/CHI_REF)
    nF = W.GJ @ (F @ W.Ke[A]); CRw = W.CURVE_ROWS; n = W.GJ.shape[0]; rng = np.random.default_rng(5)
    def terms(j):
        V, t = HX.parts(W, j)
        if min(V, t[A], t[B], t[C]) <= 0: return None
        s = TAU_B/t[B]                       # scale so that tau_B sits on the data anchor; the data anchor then carries the scale
        Vol = V*s**1.5; tauA = t[A]*s; gs_den = 49.3 - tauA
        T = {'n_s:Vol': ((math.log(Vol) - lnVC)/S_VOL)**2,
             'running:PS': ((math.log(t[C]/t[B]) - math.log(1.775))/0.025)**2,
             'couplings:g_s': (0.0 if (gs_den > 0 and cA/gs_den < 1) else (1 + max(0, -gs_den))**2*25)}
        return T
    def obj(j):
        T = terms(j); return 1e6 if T is None else sum(v for k, v in T.items() if k != drop)
    best = None
    for t in range(starts):
        lp = linprog(rng.normal(size=n), A_ub=-CRw, b_ub=-1e-2*np.ones(len(CRw)), A_eq=nF[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CRw @ j - 1e-4), dict(type='ineq', fun=lambda j: 300 - np.abs(j)), dict(type='eq', fun=lambda j: nF @ j)]
        try: r = minimize(obj, lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=400))
        except Exception: continue
        if np.min(CRw @ r.x) < -1e-6 or abs(nF @ r.x) > 1e-5: continue
        T = terms(r.x)
        if T and (best is None or obj(r.x) < best[0]): best = (obj(r.x), T)
    return best
def fix_joint(row):
    try:
        b = joint(row)
        if not b: return dict(key=row[0], error='no point')
        loo = {a: (joint(row, drop=a) or (1e9,))[0] for a in b[1]}
        cul = min(loo, key=loo.get)
        return dict(key=row[0], T=b[0], terms=b[1], loo=loo, culprit=cul, restores=(loo[cul] < 4*len(b[1])))
    except Exception as ex: return dict(key=row[0], error=repr(ex)[:80])

if __name__ == '__main__' and os.environ.get('JOINT'):
    rows = []
    for f in glob.glob(f'{CR}/C90s3_*.json') + glob.glob(f'{CR}/C86_stage3_*.json'):
        for r in json.load(open(f)):
            if r.get('PASS3') and r.get('found') and os.path.exists(f"{CR}/ring_cache/{r['hash']}_{r['O7']}.pkl"):
                fd = r['found']; rows.append((f"{r['hash']}:{r['O7']}", fd['U4'], fd['SpL'], fd['SpR'], fd['F'], fd['budget'], r['bulk']))
    with Pool(2) as p: res = p.map(fix_joint, rows)
    res.sort(key=lambda o: o.get('T', 1e9))
    for o in res:
        if 'error' in o: print(o['key'], 'ERROR', o['error']); continue
        print(f"T {o['T']:9.1f} {o['key']:22s} " + ' '.join(f"{k} {v:.1f}" for k, v in o['terms'].items()) + f" | leave-one-out {({k: round(v, 1) for k, v in o['loo'].items()})} -> culprit {o['culprit']} restores {o['restores']}")
    json.dump(res, open(f'{CR}/C104_gps_joint.json', 'w'), indent=1, default=float)
    raise SystemExit
if __name__ == '__main__':
    rows = []
    for f in glob.glob(f'{CR}/C90s3_*.json') + glob.glob(f'{CR}/C86_stage3_*.json'):
        for r in json.load(open(f)):
            if r.get('PASS3') and r.get('found') and os.path.exists(f"{CR}/ring_cache/{r['hash']}_{r['O7']}.pkl"):
                fd = r['found']; rows.append((f"{r['hash']}:{r['O7']}", fd['U4'], fd['SpL'], fd['SpR'], fd['F'], fd['budget'], r['bulk']))
    with Pool(2) as p: res = p.map(fix, rows)
    res.sort(key=lambda o: o.get('T', 1e9))
    for o in res:
        if 'error' in o: print(o['key'], 'ERROR', o['error']); continue
        print(f"T {o['T']:8.1f}  {o['key']:22s} chi {o['chi']:4d} g_s {o['gs'] if o['gs'] is None else round(o['gs'], 2)}  " +
              '  '.join(f"{k}: chi2 {v['chi2']:.1f}" for k, v in o['rungs'].items()) + f"  culprits {o['culprit']}")
    json.dump(res, open(f'{CR}/C104_gps.json', 'w'), indent=1, default=float)
