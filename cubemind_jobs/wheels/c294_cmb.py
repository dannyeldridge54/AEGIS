"""C294 (PREREG_C294_CMB_SPECTRA): the UFE's fixed numbers against Planck 2018 plik-lite TT/TE/EE + low-l TT bins, with CAMB.
python c294_cmb.py [--quick]  -> cloud_runs/C294_cmb.json (cache read by unit U76)"""
import os, sys, json, time, math
import numpy as np, camb
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); PL = '/home/claude/ext/planck-lite-py'
sys.path.insert(0, PL); from planck_lite_py import PlanckLitePy
LIKE = PlanckLitePy(data_directory=os.path.join(PL, 'data'), year=2018, spectra='TTTEEE', use_low_ell_bins=True)
TAU = (0.0544, 0.0073)

def spectra(p):
    P = camb.CAMBparams(); P.set_cosmology(H0=p['H0'], ombh2=p['ombh2'], omch2=p['omch2'], mnu=p['mnu'], nnu=p['nnu'], tau=p['tau'], num_massive_neutrinos=1)
    if p.get('w0', -1) != -1 or p.get('wa', 0) != 0: P.set_dark_energy(w=p['w0'], wa=p['wa'], dark_energy_model='ppf')
    P.InitPower.set_params(As=p['As'], ns=p['ns'], nrun=p.get('nrun', 0.0), r=p.get('r', 0.0)); P.WantTensors = p.get('r', 0) > 0
    P.set_for_lmax(2600, lens_potential_accuracy=1)
    cl = camb.get_results(P).get_cmb_power_spectra(P, CMB_unit='muK', raw_cl=False)['total']
    return cl[:, 0], cl[:, 3], cl[:, 1]   # D_l TT, TE, EE from l = 0

def chi2(p):
    try: tt, te, ee = spectra(p)
    except Exception: return 1e9
    return -2*LIKE.loglike(tt[2:2509], te[2:2509], ee[2:2509], 2) + ((p['tau'] - TAU[0])/TAU[1])**2

NUIS = ['ombh2', 'omch2', 'H0', 'lnAs', 'tau']
def best(fixed, free_ns=False, maxev=180):
    x0 = [0.02237, 0.1200, 67.36, math.log(1e10*2.1e-9), 0.0544] + ([0.9649] if free_ns else [])
    sc = np.array([0.00015, 0.0012, 0.6, 0.015, 0.007] + ([0.004] if free_ns else []))
    def f(u):
        x = np.array(x0) + u*sc; p = dict(fixed, ombh2=x[0], omch2=x[1], H0=x[2], As=math.exp(x[3])/1e10, tau=x[4])
        if free_ns: p['ns'] = x[5]
        return chi2(p)
    r = minimize(f, np.zeros(len(x0)), method='Nelder-Mead', options=dict(maxfev=maxev, xatol=0.05, fatol=0.02, initial_simplex=None))
    x = np.array(x0) + r.x*sc; return dict(chi2=float(r.fun), evals=int(r.nfev), **{k: float(v) for k, v in zip(NUIS + (['ns'] if free_ns else []), x)})

UFE = dict(ns=0.97621, nrun=-2.83e-4, r=1.83e-5, mnu=0.06357, nnu=3.044 + 0.0347 + 0.0109 + 0.0077, w0=-0.794, wa=-0.792)
LCDM = dict(mnu=0.06, nnu=3.044, w0=-1, wa=0)

# ---- fast mode (Danny 11:06): the spectra scale exactly with the amplitude, so chi2 is a parabola in a = A_s/A_ref; it is minimised in closed form
# from three likelihood calls on ONE CAMB run. tau sits at its prior centre (at high l only A_s e^{-2 tau} is seen; the low-l bins carry the rest).
# Free: ombh2, omch2, H0 (+ n_s for LCDM). About 5x fewer CAMB calls. Verdicts stay with the locked slow run; fast mode is the board's cached check.
_MEMO_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', 'cmb_memo.jsonl'); _MEMO = None
def _memo():
    """C344 speed: every (parameters -> profiled chi2) ever computed, shared by all fits and processes (append-only jsonl)"""
    global _MEMO
    if _MEMO is None:
        _MEMO = {}
        if os.path.exists(_MEMO_F):
            for ln in open(_MEMO_F):
                try: k, v, a = json.loads(ln); _MEMO[k] = (v, a)
                except Exception: pass
    return _MEMO
def _mkey(p): return json.dumps({k: (float('%.10g' % v) if isinstance(v, float) else v) for k, v in sorted(p.items())})
def chi2_profiled(p):
    k = _mkey(p); m = _memo()
    if k in m: return m[k]
    v = _chi2_profiled(p)
    if v[1] is not None:
        m[k] = v
        try: open(_MEMO_F, 'a').write(json.dumps([k, v[0], v[1]]) + '\n')
        except OSError: pass
    return v
def _chi2_profiled(p):
    try: tt, te, ee = spectra(dict(p, As=2.1e-9, tau=TAU[0]))
    except Exception: return 1e9, None
    f = lambda a: -2*LIKE.loglike(a*tt[2:2509], a*te[2:2509], a*ee[2:2509], 2)
    c0, c1, c2 = f(0.95), f(1.0), f(1.05); A = (c0 - 2*c1 + c2)/(2*0.05**2); B = (c2 - c0)/(2*0.05)
    a = 1.0 - B/(2*A) if A > 0 else 1.0; return f(a), 2.1e-9*a
def best_fast(fixed, free_ns=False, maxev=70, start=None):   # C344 speed: start = a nearby fit's best (ombh2, omch2, H0)
    x0 = (list(start) if start else [0.02237, 0.1200, 67.36]) + ([0.9649] if free_ns else []); sc = np.array([0.00015, 0.0012, 0.6] + ([0.004] if free_ns else []))
    def f(u):
        x = np.array(x0) + u*sc; p = dict(fixed, ombh2=x[0], omch2=x[1], H0=x[2])
        if free_ns: p['ns'] = x[3]
        return chi2_profiled(p)[0]
    n_ = len(x0); r = minimize(f, np.zeros(n_), method='Nelder-Mead', options=dict(maxfev=maxev, xatol=0.05, fatol=0.02, initial_simplex=np.vstack([np.zeros(n_), np.eye(n_)])))   # one-sigma first steps (the default step from zero is ~0)
    x = np.array(x0) + r.x*sc; return dict(chi2=float(r.fun), evals=int(r.nfev), **{k: float(v) for k, v in zip(['ombh2', 'omch2', 'H0'] + (['ns'] if free_ns else []), x)})
def inputs_from_record():
    import os as _o; _o.environ.setdefault('WHEEL_NORECORD', '1'); sys.path.insert(0, HERE)
    from sieve import ufe_system as US
    v = US.UFESystem('quiver_onehost_lbu').vals
    return dict(ns=round(v['infl_ns'], 5), r=float(f"{v.get('r_infl', 0.0):.3g}"), mnu=round(v['sum_mnu_eV'], 5),
                nnu=round(3.044 + v.get('dN_axion', 0) + v.get('dNeff_coupled', 0) + v.get('dN_mod_all', 0), 4), w0=round(v['w0_thread'], 4), wa=round(v['wa_thread'], 4))
def key_of(inp): return '|'.join(f'{k}={inp[k]}' for k in sorted(inp))

def best2(fixed, free_ns=False, maxev=250):   # D3: the locked slow method with one-sigma first steps (the default NM step from zero is ~0) and 250 evaluations
    x0 = [0.02237, 0.1200, 67.36, math.log(1e10*2.1e-9), 0.0544] + ([0.9649] if free_ns else []); sc = np.array([0.00015, 0.0012, 0.6, 0.015, 0.007] + ([0.004] if free_ns else []))
    def f(u):
        x = np.array(x0) + u*sc; p = dict(fixed, ombh2=x[0], omch2=x[1], H0=x[2], As=math.exp(x[3])/1e10, tau=x[4])
        if free_ns: p['ns'] = x[5]
        return chi2(p)
    n_ = len(x0); r = minimize(f, np.zeros(n_), method='Nelder-Mead', options=dict(maxfev=maxev, xatol=0.05, fatol=0.02, initial_simplex=np.vstack([np.zeros(n_), np.eye(n_)])))
    x = np.array(x0) + r.x*sc; return dict(chi2=float(r.fun), evals=int(r.nfev), **{k: float(v) for k, v in zip(NUIS + (['ns'] if free_ns else []), x)})

if __name__ == '__main__' and '--slow2' in sys.argv:
    t = time.time()
    from concurrent.futures import ProcessPoolExecutor   # speed (Danny 13:05): the two fits are independent - one per core
    with ProcessPoolExecutor(2) as ex: fr, fu = ex.submit(best2, LCDM, True), ex.submit(best2, UFE)
    ref, ufe = fr.result(), fu.result(); d = ufe['chi2'] - ref['chi2']
    out = dict(mode='slow2 (locked method, D3 first steps; the two fits run in parallel)', lcdm=ref, ufe=ufe, dchi2=d, light='IN' if d <= 4 else ('EDGE' if d <= 9 else 'OUT'), seconds=round(time.time() - t), generated=time.strftime('%Y-%m-%d %H:%M'))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C294_cmb_slow2.json'), 'w'), indent=1); print(json.dumps(out, indent=1)); sys.exit()

if __name__ == '__main__' and '--fast' in sys.argv:
    t = time.time(); inp = inputs_from_record(); fn_ = os.path.join(HERE, 'cloud_runs', 'C294_cmb_fast.json')
    prev = json.load(open(fn_)) if os.path.exists(fn_) else {}
    ref = prev['lcdm'] if prev.get('lcdm') and prev.get('lcdm_code') == 'v1' else best_fast(LCDM, free_ns=True)   # C344 speed: the LCDM reference does not depend on the UFE inputs - reuse it
    ufe = best_fast(inp, start=[prev['ufe'][k] for k in ('ombh2', 'omch2', 'H0')] if prev.get('ufe') else None)   # C344 speed: warm start
    d = ufe['chi2'] - ref['chi2']
    out = dict(mode='fast (amplitude profiled analytically, tau at prior centre)', lcdm_code='v1', key=key_of(inp), inputs=inp, lcdm=ref, ufe=ufe, dchi2=d,
               light='IN' if d <= 4 else ('EDGE' if d <= 9 else 'OUT'), seconds=round(time.time() - t), generated=time.strftime('%Y-%m-%d %H:%M'))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C294_cmb_fast.json'), 'w'), indent=1); print(json.dumps(out, indent=1)); sys.exit()

if __name__ == '__main__':
    t = time.time(); mx = 60 if '--quick' in sys.argv else 120
    ref = best(LCDM, free_ns=True, maxev=mx); ufe = best(UFE, maxev=mx)
    rob_w = best(dict(UFE, w0=-1, wa=0), maxev=mx); rob_n = best(dict(UFE, nnu=UFE['nnu'] + 0.3703), maxev=mx)
    d = ufe['chi2'] - ref['chi2']
    out = dict(lock='PREREG_C294_CMB_SPECTRA', inputs=UFE, lcdm=ref, ufe=ufe, dchi2=d, light='IN' if d <= 4 else ('EDGE' if d <= 9 else 'OUT'),
               robustness=dict(ufe_w_minus1=dict(chi2=rob_w['chi2'], dchi2=rob_w['chi2'] - ref['chi2']), ufe_plus_dN_dark=dict(chi2=rob_n['chi2'], dchi2=rob_n['chi2'] - ref['chi2'])),
               seconds=round(time.time() - t), quick='--quick' in sys.argv)
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C294_cmb.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
