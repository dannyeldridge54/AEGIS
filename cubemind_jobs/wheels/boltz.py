"""C143 Boltzmann code on the wheel (CAMB 2.0.5): z*, r_s*, theta*, r_drag, sigma8, S8 from the actual perturbation equations (replaces the Hu-Sugiyama z*,
the Aubourg r_d fit, the r_s calibration and the Planck-normalised growth in the song).
Control (E21): Planck 2018 TT,TE,EE+lowE+lensing best fit -> 100 theta* 1.04110, r_drag 147.09 Mpc, sigma8 0.8111 (Planck 2018 Table 2)."""
import camb, math, functools
PL = dict(ombh2=0.02237, omch2=0.1200, H0=67.36, mnu=0.06, As=2.100e-9, ns=0.9649, tau=0.0544)
@functools.lru_cache(maxsize=4096)
def derived(ombh2, omch2, H0, w0=-1.0, wa=0.0, mnu=0.06, As=2.1e-9, ns=0.9649, need_sigma8=False):
    p = camb.set_params(ombh2=ombh2, omch2=omch2, H0=H0, mnu=mnu, As=As, ns=ns, tau=0.0544, WantTransfer=need_sigma8, num_massive_neutrinos=1)
    if w0 != -1.0 or wa != 0.0: p.set_dark_energy(w=w0, wa=wa, dark_energy_model='ppf')
    if need_sigma8: p.set_matter_power(redshifts=[0.0], kmax=2.0)
    r = camb.get_results(p) if need_sigma8 else camb.get_background(p); d = r.get_derived_params()
    out = dict(zstar=d['zstar'], rstar=d['rstar'], thetastar=d['thetastar'], rdrag=d['rdrag'], DAstar=d['DAstar'])
    if need_sigma8:
        s8 = float(r.get_sigma8_0()); Om = (ombh2 + omch2 + mnu/93.14)/(H0/100)**2; out.update(sigma8=s8, S8=s8*math.sqrt(Om/0.3))
    return out
def control():
    d = derived(PL['ombh2'], PL['omch2'], PL['H0'], need_sigma8=True)
    ok = abs(d['thetastar'] - 1.04110) < 0.0006 and abs(d['rdrag'] - 147.09) < 0.6 and abs(d['sigma8'] - 0.8111) < 0.01
    return dict(PASS=ok, **{k: round(v, 5) for k, v in d.items()})
if __name__ == '__main__':
    import time; t = time.time(); print('CONTROL (Planck 2018 best fit):', control(), f'{time.time() - t:.1f} s')
    t = time.time(); derived(0.0224, 0.119, 68.0); print(f'background only: {time.time() - t:.2f} s per call')
