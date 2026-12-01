"""C127 chronometer meter (lock PREREG_C127_CHRONOMETER). One clock for the whole field.
  U49  cosmic chronometers: H(z) of the field (flat, Planck omega_m, the thread's w0, wa) vs 33 H(z) points; H0 fitted analytically (counted) and at Planck.
  meter every breaking point of the field on one time axis, from the strings; fractalization = are the log-time steps equal (lattice)?"""
import json, os, math, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CC = [(0.0708,69.0,19.6),(0.09,69.0,12.0),(0.12,68.6,26.2),(0.17,83.0,8.0),(0.179,75.0,4.0),(0.199,75.0,5.0),(0.20,72.9,29.6),(0.27,77.0,14.0),(0.28,88.8,36.6),
      (0.352,83.0,14.0),(0.3802,83.0,13.5),(0.4,95.0,17.0),(0.4004,77.0,10.2),(0.4247,87.1,11.2),(0.4497,92.8,12.9),(0.47,89.0,23.0),(0.4783,80.9,9.0),(0.48,97.0,62.0),
      (0.593,104.0,13.0),(0.68,92.0,8.0),(0.75,98.8,33.6),(0.781,105.0,12.0),(0.80,113.1,15.1),(0.875,125.0,17.0),(0.88,90.0,40.0),(0.9,117.0,23.0),(1.037,154.0,20.0),
      (1.3,168.0,17.0),(1.363,160.0,33.6),(1.43,177.0,18.0),(1.53,140.0,14.0),(1.75,202.0,40.0),(1.965,186.5,50.4)]
def E(z, h, w0, wa, om=0.1430, orad=4.18e-5):
    Om = om/h/h; Or = orad/h/h; Ol = 1 - Om - Or; a = 1/(1 + z)
    de = a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a))
    return math.sqrt(Om*(1 + z)**3 + Or*(1 + z)**4 + Ol*de)
_Z, _H, _S = (np.array(c) for c in zip(*CC))
def _chi2_vec(w0, wa, hs, om=0.1430, orad=4.18e-5):   # C181: same formula as E(), all h and all points in one numpy pass
    hs = np.atleast_1d(np.asarray(hs, float))[:, None]; Om = om/hs/hs; Or = orad/hs/hs; Ol = 1 - Om - Or; a = 1/(1 + _Z)
    de = a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)); Ez = np.sqrt(Om*(1 + _Z)**3 + Or*(1 + _Z)**4 + Ol*de)
    return (((100*hs*Ez - _H)/_S)**2).sum(axis=1)
from functools import lru_cache
@lru_cache(maxsize=65536)
def _chi2_c(w0, wa, h):
    if h is None:   # H = 100 h E(z; h) - E depends on h through Omega_m; 1-d scan
        hs = np.linspace(0.6, 0.78, 361); c = _chi2_vec(w0, wa, hs); i = int(np.argmin(c)); return float(c[i]), float(hs[i])
    return float(_chi2_vec(w0, wa, [h])[0]), h
def chi2(w0, wa, h=None): return _chi2_c(float(w0), float(wa), None if h is None else float(h))
def _chi2_loop(w0, wa, h):   # the original loop, kept for the control
    return sum(((100*h*E(z, h, w0, wa) - H)/s)**2 for z, H, s in CC)
def u49(w0_thread, wa_thread):
    cT, hT = chi2(w0_thread, wa_thread); cL, hL = chi2(-1.0, 0.0); cP, _ = chi2(w0_thread, wa_thread, 0.6736); dof = len(CC) - 1
    r = cT/dof
    return dict(chi2_CC_thread=cT, chi2_CC_LCDM=cL, chi2_CC_thread_Planck_h=cP, h_CC_thread=hT, h_CC_LCDM=hL,
                light_chronometers=0.0 if r <= 1.5 else (1.0 if r <= 2 else 2.0))
def tz(T_GeV, gs=106.75):
    return 2.42/math.sqrt(gs)*(T_GeV*1e3)**-2
def age_at(z, h=0.6736, w0=-1.0, wa=0.0):
    from scipy.integrate import quad
    H0 = 100*h/3.0857e19; return quad(lambda zz: 1/((1 + zz)*E(zz, h, w0, wa)), z, np.inf, limit=200)[0]/H0
def meter(d, der, extra=None):
    """breaking points from the strings -> (name, T [GeV], t [s])."""
    MP = 2.435e18; pts = []
    H = der.get('H_INF', d.get('H_INF', 5e12)); Tinf = (90/(math.pi**2*106.75))**0.25*math.sqrt(H*MP)
    for name, T, gs in (('inflation ends (H_inf)', Tinf, 228.75), ('string scale M_s', der.get('M_s_in', 1e16), 228.75), ('PS / visible breaking M_PS', d['M_PS'], 228.75),
                        ('reheating T_rh', d['T_rh'], 228.75), ('soft (SUSY) scale', d['m32']*d['Vol']**(-d['seq_power']), 228.75),
                        ('electroweak', 160.0, 106.75), ('QCD confinement', 0.155, 61.75), ('neutrino decoupling', 1.0e-3, 10.75), ('BBN (elements)', 7e-5, 3.36)):
        pts.append((name, T, tz(T, gs)))
    if extra:
        for name, T in extra: pts.append((name, T, tz(T, 3.36)))
    for name, z in (('matter-radiation equality', 3400.0), ('recombination (light)', 1089.9), ('first stars', 20.0), ('dark energy takes over', 0.3), ('today', 0.0)):
        pts.append((name, 2.3487e-13*(1 + z), age_at(z)))
    pts.sort(key=lambda p: p[2]); lt = [math.log10(p[2]) for p in pts]; st = [b - a for a, b in zip(lt, lt[1:])]
    m = sum(st)/len(st); rms = math.sqrt(sum((x - m)**2 for x in st)/len(st))
    return pts, st, rms
if __name__ == '__main__':
    sys.path.insert(0, HERE); import field as FD
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'; g, d, der, src, where, F = FD.wire(cand)
    u = u49(d['w0_thread'], d['wa_thread']); print('CHRONOMETERS:', {k: (round(v, 3) if isinstance(v, float) else v) for k, v in u.items()})
    import breath
    P = dict(d_p=F['master'].get('dD_p', 1), d_e=F['master'].get('dD_e', 100), d_a=F['master'].get('dD_a', 100), xi=F['master'].get('xi_D', 0.2), kappa=5.36, eps=1e-12, lam_HD=1e-6, theta2=1e-20)
    Td = breath.tissue(P, 3)[0]['T_seen_eV']*1e-9
    pts, st, rms = meter(d, der, extra=[('dark hydrogen condenses (seen)', Td)] if Td > 2.35e-13*3400 else None)
    print(f'BREAKING-POINT METER on {cand} (time after the big bang):')
    for n, T, t in pts: print(f'  {n:32s} T {T:9.3g} GeV   t {t:9.3g} s   log10 t {math.log10(t):+6.1f}')
    print(f'  log-time steps: {[round(x, 1) for x in st]}  rms {rms:.2f} -> ' + ('lattice' if rms <= 0.3 else 'not one lattice (steps unequal)'))
    json.dump(dict(chronometers=u, meter=[(n, T, t) for n, T, t in pts], steps=st, rms=rms), open(os.path.join(HERE, 'cloud_runs', f'C127_chrono_{cand}.json'), 'w'), indent=1)
