"""D2612 (PREREG_D2612_FAST_RESPONSE): universal release-response curve r(delta, mu), then everything per mass from it."""
import json, math, os, hashlib, sys
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '../..')
def _core():
    G = {'__name__': 'core'}; cwd = os.getcwd(); os.chdir(ROOT); exec(open(os.path.join(HERE, 'ff_core_d2612.py')).read(), G); os.chdir(cwd); return G
DELTAS = list(np.logspace(math.log10(0.005), math.log10(0.6), 16)); MUS = [0.0566, 0.3, 0.94]
def _job(args):
    mu, d, N0, meth, rt = args; C = _core(); p = C['phase1'](mu, d, N0=N0, method=meth, rtol=rt)
    return dict(mu=mu, delta=d, N0=N0, method=meth, rtol=rt, r1=p['r1'], held=p['held'], G3_ratio=p['G3_ratio'], mirror=p['mirror'], rho_inf=p['rho_inf'], rho_phi=p['rho_phi'])
_TAB = None
def r_of(delta, mu, path=os.path.join(ROOT, 'field_tests/results/d2612_response.json')):
    global _TAB
    if _TAB is None: _TAB = json.load(open(path))['S1']
    curves = {}
    for row in _TAB: curves.setdefault(row['mu'], []).append((row['delta'], row['r1'], row['rho_inf']))
    mus = sorted(curves); lr = []
    for m in mus:
        c = sorted(curves[m]); lr.append(float(np.interp(math.log(delta), [math.log(x[0]) for x in c], [math.log(max(x[1], 1e-300)) for x in c])))
    if mu <= mus[0]: return math.exp(lr[0])
    return math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
if __name__ == '__main__':
    os.chdir(ROOT); C = _core(); out = {}
    with Pool(2) as pool:
        out['S1'] = pool.map(_job, [(mu, d, -1.0, 'Radau', 1e-9) for mu in MUS for d in DELTAS]); json.dump(out, open('field_tests/results/d2612_response.json', 'w'), indent=1, default=float); print('S1 done', flush=True)
        S2 = pool.map(_job, [(0.00333, d, -1.0, 'Radau', 1e-9) for d in (0.01, 0.1, 0.3)])
        S4 = pool.map(_job, [(mu, 0.1, -5.0, 'Radau', 1e-9) for mu in MUS])
    out['S2'] = [dict(**s, ref=r_of(s['delta'], 0.0566), rel=abs(s['r1']/r_of(s['delta'], 0.0566) - 1)) for s in S2]
    out['S4'] = [dict(**s, ref=r_of(0.1, s['mu']), rel=abs(s['r1']/r_of(0.1, s['mu']) - 1)) for s in S4]
    s2ok = all(x['rel'] < 0.01 for x in out['S2']); s4ok = all(x['rel'] < 0.01 for x in out['S4'])
    print('S2', [round(x['rel'], 4) for x in out['S2']], 'S4', [round(x['rel'], 4) for x in out['S4']], flush=True)
    # S3: per mass from the curve
    S3 = {}
    for m32 in (5e12, 2e13, 8.5e13, 3.5e14, 1.41e15):
        mu = 0.348*m32/math.sqrt(1.11e4)/4.96e12; rows = []
        for d in np.logspace(math.log10(0.005), math.log10(0.6), 200):
            r = r_of(d, mu); rinf = 3*(mu/50)**2*(1 - r); rphi = 3*(mu/50)**2*r
            a = C['phase2'](rinf, rphi, mu, on=True); b = C['phase2'](rinf, rphi, mu, on=False)
            D = max(1.0, (a['rr_a4']/b['rr_a4'])**0.75); dN = (43/7)*(a['rd']/a['rr'])*(10.75/C['gstar'](a['T_end']))**(1/3) + 0.134*D**(-4/3)
            rows.append(dict(delta=float(d), r1=r, D=D, dN=dN, ok=bool(C['DLO'] <= dN <= C['DHI'] and D <= 1e3)))
        ok = [x['delta'] for x in rows if x['ok']]; dmax = max(ok) if ok and rows[0]['ok'] else 0.0
        # largest delta such that all smaller pass
        dm = 0.0
        for x in rows:
            if x['ok']: dm = x['delta']
            else: break
        S3[f'{m32:.3g}'] = dict(mu=mu, delta_max=dm, dN_at_1pct=float(np.interp(0.01, [x['delta'] for x in rows], [x['dN'] for x in rows])), D_at_1pct=float(np.interp(0.01, [x['delta'] for x in rows], [x['D'] for x in rows])), rows=rows[::10])
        print('S3', f'{m32:.3g}', 'delta_max', round(dm, 4), 'dN(1%)', round(S3[f'{m32:.3g}']['dN_at_1pct'], 4), 'D(1%)', round(S3[f'{m32:.3g}']['D_at_1pct'], 3), flush=True)
    out['S3'] = S3
    # GC compass at mu = 0.0566
    CYC = [('BDF', 1e-9), ('LSODA', 1e-9), ('DOP853', 1e-9), ('Radau', 1e-10), ('BDF', 1e-10), ('LSODA', 1e-10), ('DOP853', 1e-10)]
    comp = []
    with Pool(2) as pool:
        for d in (0.01, 0.1, 0.3):
            v1 = r_of(d, 0.0566); v2 = (math.sqrt(2/3)*d)**2/6
            v3s = pool.map(_job, [(0.0566, d, -1.0, m, rt) for m, rt in CYC])
            centre = None; nulls = 0; rounds = []
            for v in v3s:
                c = float(np.median([v1, v2, v['r1']])); mv = abs(c - centre)/abs(centre) if centre else 1.0
                nulls = nulls + 1 if centre is not None and mv < 0.01 else 0; rounds.append(dict(method=v['method'], rtol=v['rtol'], V3=v['r1'], centre=c, move=mv)); centre = c
            v3 = v3s[-1]['r1']; spread = max(abs(x - centre) for x in (v1, v2, v3))/centre; spread13 = abs(v3 - v1)/v1
            rec = dict(delta=d, V1=v1, V2=v2, V3=v3, centre=centre, spread=spread, engine_vs_integrators=spread13, verdict='TRIANGULATED' if spread <= 0.1 else 'SPLIT',
                       outlier=None if spread <= 0.1 else max({'V1': v1, 'V2': v2, 'V3': v3}.items(), key=lambda kv: abs(kv[1] - centre))[0],
                       arrows={'V2': 'up' if v2 > v1 else 'down', 'V3': 'up' if v3 > v1 else ('down' if v3 < v1 else 'level')}, rotation='7 null rounds' if nulls >= 7 else f'{nulls} trailing nulls', rounds=rounds)
            rec['hash'] = hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()[:12]; rec['category'] = 'hold/response/compass'; comp.append(rec)
            print('compass', d, rec['verdict'], round(spread, 3), 'engine-vs-integrators', round(spread13, 4), rec['arrows'], rec['rotation'], flush=True)
    out['GC'] = comp
    ref = [x for x in out['S1'] if x['mu'] == 0.0566]
    n, lnA = np.polyfit(np.log([x['delta'] for x in ref]), np.log([x['r1'] for x in ref]), 1); out['fit'] = dict(A=float(math.exp(lnA)), n=float(n))
    out['G3_ref_median'] = float(np.nanmedian([x['G3_ratio'] for x in ref]))
    out['verdict'] = 'FAST-VALID' if s2ok and s4ok else 'FAST-INVALID'
    json.dump(out, open('field_tests/results/d2612_response.json', 'w'), indent=1, default=float)
    print('fit', out['fit'], 'G3 median', out['G3_ref_median'], out['verdict'])
