"""C314 (PREREG_C314_GW_BACKGROUND): the model's gravitational-wave background - the returning waves (Danny 13:28-13:32).
Sources are toggles: inflation tensors (re-entry, early matter era), cosmic strings (off by physics), reheating/oscillon burst (estimate),
dark-confinement snap (estimate), echo (reflected copy, default 0). Inputs come from the lead's board. Vectorised over frequency (numpy).
  python gw.py  -> teeth + spectrum -> cloud_runs/C314_gw.json"""
import os, json, math, numpy as np
OMR_H2 = 4.18e-5; H0_H = 3.2408e-18; MP = 2.435e18; GSTAR = 0.39   # Omega_r h^2 (photons + 3 nu), H0/h in s^-1, reduced Planck mass GeV, g* transfer factor
def f_of_T(T, g=106.75): return 2.6e-8*T*(g/100)**(1/6)   # Hz today for a mode re-entering at plasma temperature T (GeV)

def inflation(f, r, As=2.1e-9, T_d=None):
    o = OMR_H2/24*r*As*GSTAR*np.ones_like(f)
    if T_d: fd = f_of_T(T_d); o = np.where(f > fd, o*(fd/f)**2, o)   # modes re-entering during the early matter era are diluted
    return o
def strings(f, Gmu, Gamma=50.0): return 8.04*OMR_H2*math.sqrt(Gmu/Gamma)*np.where(f > 1e-11, 1.0, 0.0)   # stable Nambu-Goto plateau
def reheat_burst(f, H, T_d, kH=10.0, peak=1e-11):
    rho4 = (3*H*H*MP*MP)**0.25; fp = 4e10*kH*H/rho4*(f_of_T(T_d)/f_of_T(rho4))**(1/3)   # matter-era redshift (estimate)
    return peak*(f/fp)**3/(1 + (f/fp)**4)*2, fp
def dark_snap(f, LamD_ratio, xi, beta_H=1e4, g=106.75):
    Tc = LamD_ratio*0.33; Tvis = Tc/xi; a = 0.3*xi**4; k = a/(0.73 + 0.083*math.sqrt(a) + a); v = 1.0
    fsw = 1.9e-5/v*(beta_H)*(Tvis/100)*(g/100)**(1/6); x = f/fsw
    sw = 2.65e-6/beta_H*(k*a/(1 + a))**2*(100/g)**(1/3)*v*x**3*(7/(4 + 3*x*x))**3.5
    return sw, fsw, Tvis

# C314 D1 (Danny 13:35: the same echo at every stage as it unfolds): each change in the plasma's make-up (degrees of freedom) leaves a step in the
# returning-wave spectrum at the frequency of the modes re-entering then. g*(T) steps of the Standard Model (visible) plus the dark plasma (xi^4-weighted).
SM = [(1e20, 106.75, 'all of the Standard Model'), (170, 96.25, 'top quark leaves'), (80, 86.25, 'W, Z, Higgs leave (electroweak)'), (4.2, 75.75, 'bottom, charm, tau leave'),
      (0.15, 17.25, 'quarks and gluons bind into hadrons (QCD)'), (0.10, 14.25, 'pions and muons leave'), (5e-4, 10.75, 'electrons and positrons annihilate'), (0.0, 3.36, 'today: photons + neutrinos')]
def gstar(T):
    for Tc, g, _ in SM:
        if T >= Tc: return g
    return 3.36
def stages(B, r, As=2.1e-9):
    rows = []; base = OMR_H2/24*r*As
    for i, (Tc, g, what) in enumerate(SM[1:-1], 1):
        ga, gb = SM[i - 1][1], g; T = max(Tc, 1e-4)
        fa = f_of_T(T, ga)
        amp = lambda gg: base*(gg/3.36)*(3.91/gg)**(4/3)   # (g*/g*0)(g*s0/g*s)^(4/3), g* = g*s above the electron era
        rows.append(dict(stage=what, T_GeV=Tc, f_Hz=fa, step=amp(gb)/amp(ga)))
    fd = f_of_T(B['T_d_moduli']); rows.append(dict(stage='volume field decays: early matter era ends (the burst geometry above this is diluted as f^-2)', T_GeV=B['T_d_moduli'], f_Hz=fd, step=None))
    xi = B['xi_D']; rows.append(dict(stage='dark side: dark confinement snap', T_GeV=B.get('T_dark_snap_vis'), f_Hz=B.get('f_dark_peak'), step=None))
    rows.append(dict(stage='dark side: dark atoms form (dark recombination)', T_GeV=B.get('dark_rec_T_GeV'), f_Hz=f_of_T(B['dark_rec_T_GeV']/max(xi, 1e-9)) if B.get('dark_rec_T_GeV') else None, step=1 - xi**4*0.3))
    return sorted(rows, key=lambda r: -(r['f_Hz'] or 0))

def nanograv_omega(A=2.4e-15, f=1/(365.25*86400)): return 2*math.pi**2/3*f*f*A*A/H0_H**2
def teeth():
    ng = nanograv_omega(); pl = inflation(np.array([1e-3]), 0.1)[0]; st = strings(np.array([1.0]), 1e-10)[0]
    ok = 2e-9 <= ng <= 6e-9 and 1e-16 <= pl <= 1e-15 and 1e-10 <= st <= 1e-9
    return ok, dict(nanograv_Omega_h2=ng, plateau_r01=pl, strings_Gmu1e10=st)

def spectrum(B, on=dict(inflation=True, strings=False, reheat=True, dark=True), echo=0.0):
    f = np.logspace(-10, 10, 801); tot = np.zeros_like(f); parts = {}
    if on.get('inflation'): parts['inflation'] = inflation(f, B['r_infl'], T_d=B['T_d_moduli'])
    if on.get('strings'): parts['strings'] = strings(f, B['Gmu'])
    if on.get('reheat'): parts['reheat'], B['f_reheat_peak'] = reheat_burst(f, B['H_inf'], B['T_d_moduli'])
    if on.get('dark'): parts['dark'], B['f_dark_peak'], B['T_dark_snap_vis'] = dark_snap(f, B['LamD_ratio'], B['xi_D'])
    for v in parts.values(): tot = tot + v
    tot = tot*(1 + echo); return f, tot, parts

DET = dict(NANOGrav=(3.17e-8, 3.6e-9, 'signal'), LVK_O3=(25.0, 5.8e-9, 'bound'), LISA=(3e-3, 1e-13, 'reach'), BBO_DECIGO=(0.1, 1e-17, 'reach'), ET_CE=(10.0, 1e-12, 'reach'))
if __name__ == '__main__':
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ.setdefault('WHEEL_NORECORD', '1')
    from sieve import ufe_system as US
    v = US.UFESystem('quiver_onehost_lbu').vals; B = {k: v[k] for k in ('r_infl', 'T_d_moduli', 'Gmu', 'H_inf', 'LamD_ratio', 'xi_D', 'M_PS_over_H', 'dark_rec_T_GeV')}
    ok, tt = teeth(); print('teeth', ok, tt)
    f, tot, parts = spectrum(dict(B))
    at = {d: dict(freq=fr, model=float(np.interp(np.log10(fr), np.log10(f), tot)), level=lv, kind=k) for d, (fr, lv, k) in DET.items()}
    passed = ok and at['LVK_O3']['model'] < 5.8e-9 and at['NANOGrav']['model'] < 3.6e-9
    seen = [d for d, x in at.items() if x['model'] >= x['level']]
    fs, ts, _ = spectrum(dict(B), on=dict(inflation=True, strings=True, reheat=True, dark=True))
    strings_at = {d: float(np.interp(np.log10(fr), np.log10(fs), ts)) for d, (fr, lv, k) in DET.items()}
    pk = {n: (float(f[np.argmax(p)]), float(p.max())) for n, p in parts.items()}
    st = stages(dict(B, f_dark_peak=pk.get('dark', (None,))[0], T_dark_snap_vis=dark_snap(np.array([1.0]), B['LamD_ratio'], B['xi_D'])[2]), B['r_infl'])
    for s_ in st: print('  stage %-70s f = %-10s step %s' % (s_['stage'][:70], '%.3g Hz' % s_['f_Hz'] if s_['f_Hz'] else '-', '%.3f' % s_['step'] if s_['step'] else '-'))
    out = dict(teeth=dict(ok=ok, **tt), inputs=B, at_detectors=at, verdict='PASS' if passed else 'MISS', detectable_by=seen or ['none planned'],
               peaks=pk, stages=st, strings_switch_on=strings_at, spectrum=dict(f=f[::8].tolist(), omega_h2=tot[::8].tolist()))
    json.dump(out, open('cloud_runs/C314_gw.json', 'w'), indent=1, default=float)
    print(json.dumps({k: out[k] for k in ('verdict', 'detectable_by', 'peaks', 'strings_switch_on')}, indent=1, default=float))
    print({d: '%.2e (vs %.1e %s)' % (x['model'], x['level'], x['kind']) for d, x in at.items()})
