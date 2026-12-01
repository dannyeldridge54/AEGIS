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

if __name__ == '__main__':
    t = time.time(); mx = 60 if '--quick' in sys.argv else 120
    ref = best(LCDM, free_ns=True, maxev=mx); ufe = best(UFE, maxev=mx)
    rob_w = best(dict(UFE, w0=-1, wa=0), maxev=mx); rob_n = best(dict(UFE, nnu=UFE['nnu'] + 0.3703), maxev=mx)
    d = ufe['chi2'] - ref['chi2']
    out = dict(lock='PREREG_C294_CMB_SPECTRA', inputs=UFE, lcdm=ref, ufe=ufe, dchi2=d, light='IN' if d <= 4 else ('EDGE' if d <= 9 else 'OUT'),
               robustness=dict(ufe_w_minus1=dict(chi2=rob_w['chi2'], dchi2=rob_w['chi2'] - ref['chi2']), ufe_plus_dN_dark=dict(chi2=rob_n['chi2'], dchi2=rob_n['chi2'] - ref['chi2'])),
               seconds=round(time.time() - t), quick='--quick' in sys.argv)
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C294_cmb.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
