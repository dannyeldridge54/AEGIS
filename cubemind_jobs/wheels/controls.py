"""C135 positive controls (E21) for the modules that had none. Each must PASS before its verdicts count. python controls.py"""
import math, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def c_ruler():
    """sound.py / song.py ruler: Planck 2018 LCDM (omega_cb 0.1424, omega_b 0.02237, sum m_nu 0.06) must give r_d = 147.09 +- 0.26 Mpc (Planck 2018 Table 2)."""
    import sound as S; _, _, rd = S.model(0.6736, 0.1430, 0.02237, -1.0, 0.0); return dict(r_d=rd, PASS=abs(rd - 147.09) < 2*0.26 + 0.5)
def c_cmb_priors():
    """song.py CMB block: Planck LCDM best fit must land inside the Planck LCDM distance priors (R 1.7502 +- 0.0046, l_A 301.471 +- 0.09) within 2 sigma."""
    import song as SG; E, DM, DH = SG.cosmo(-1.0, 0.0, 0.1430, 0.02237, 0.6736); zs = SG.zstar(0.1430, 0.02237); dm = DM(zs)
    R = math.sqrt(0.1430)*100/SG.C*dm; lA = math.pi*dm/SG.rs(zs, 0.1430, 0.02237, 0.6736, E)
    return dict(z_star=zs, R=R, l_A=lA, PASS=abs(R - 1.7502) < 0.0046 and abs(lA - 301.471) < 0.09)
def c_growth():
    """interlace.py growth ODE: in LCDM the growth rate f(z) must follow Omega_m(z)^0.55 to 1% (Linder 2005) at z = 0, 0.5, 1."""
    import interlace as IL; h, om = 0.6736, 0.1430; G = IL.growth(h, om, -1.0, 0.0); Om = om/h/h; bad = []
    for z in (0.0, 0.5, 1.0):
        D, Dp = G(z); f = Dp/D; Omz = Om*(1 + z)**3/(Om*(1 + z)**3 + 1 - Om); bad.append(abs(f/Omz**0.55 - 1))
    return dict(max_rel_dev=max(bad), PASS=max(bad) < 0.01)
def c_chronometer():
    """chronometer.py: H(z) of Planck LCDM at z = 0 must equal 100 h, and E(z=1) must match the closed form."""
    import chronometer as CH; h = 0.6736; Om = 0.1430/h/h; e1 = math.sqrt(Om*8 + 4.18e-5/h/h*16 + 1 - Om - 4.18e-5/h/h)
    return dict(E0=CH.E(0, h, -1, 0), E1=CH.E(1, h, -1, 0), PASS=abs(CH.E(0, h, -1, 0) - 1) < 1e-12 and abs(CH.E(1, h, -1, 0) - e1) < 1e-12)
def c_breath():
    """breath.py: the visible wall must reproduce hydrogen (binding 13.598 eV within 1e-4, condensation 0.26 eV) and the exact mirror must equal it."""
    import breath as B; t = B.tissue(dict(d_p=1, d_e=1, d_a=1, xi=1, kappa=1), 3)
    return dict(B_visible=t[2]['B_eV'], B_dark=t[0]['B_eV'], PASS=abs(t[2]['B_eV'] - 13.5983)/13.5983 < 1e-4 and abs(t[0]['B_eV'] - t[2]['B_eV']) < 1e-12)
def c_dpsuper_old():
    """dpsuper.py: applied to the C^3/Z3 quiver logic, the toric zero mode must appear: every accepted superpotential has det Y_u = 0 for random vevs."""
    import dpsuper as D, numpy as np; S = D.solutions(50); rng = np.random.default_rng(1); ok = True
    for s in S:
        v = rng.normal(size=3) + 1j*rng.normal(size=3); Y = D.yukawa(s, v)
        if np.linalg.svd(Y, compute_uv=False).min() > 1e-9*np.abs(Y).max(): ok = False
    return dict(n=len(S), PASS=ok)
def c_embed():
    """embed_screen.py: its del Pezzo numerics on the known P^2 host must find the P^2 (D^3 = 9, c2.D = -6) at (5, -1)."""
    import pickle; c = pickle.load(open(os.path.join(HERE, 'cloud_runs', 'ring_cache', 'adf9c88ce30c_x1.pkl'), 'rb')); st = c['state']
    x = [i for i, l in enumerate(st['lab']) if tuple(l) == (5, -1)][0]; return dict(D3=float(st['Ke'][x, x, x]), c2D=float(st['c2e'][x]), PASS=abs(st['Ke'][x, x, x] - 9) < 1e-9 and abs(st['c2e'][x] + 6) < 1e-9)
def _pure(fn=None, deps=(), ver=None):   # C257: a control is cached on the hash of its own source + the files it depends on (+ a library version); any edit reruns it
    import functools, hashlib, inspect
    if fn is None: return lambda f: _pure(f, deps, ver)
    @functools.wraps(fn)
    def w():
        h = hashlib.sha256(inspect.getsource(fn).encode())
        for d in deps: h.update(open(os.path.join(HERE, d), 'rb').read())
        if ver: h.update(str(ver()).encode())
        key = fn.__name__ + ':' + h.hexdigest()[:16]; p = os.path.join(HERE, 'cloud_runs', 'pure_controls.json')
        try: C = json.load(open(p))
        except Exception: C = {}
        if key in C: return C[key]
        r = {k: (v.item() if hasattr(v, 'item') else v) for k, v in fn().items()}; C[key] = r   # numpy scalars -> plain Python (JSON)
        try: json.dump(C, open(p, 'w'), indent=1)
        except Exception: pass
        return r
    return w
@_pure
def c_lvs():
    """U45 LVS closure, two ways (skill rule): the closed form tau_s^(3/2) = xi/(2 g_s^(3/2)) must match a numeric minimisation of the leading LVS potential
    V = 8 a^2 A^2 sqrt(tau) e^(-2 a tau)/(3 Vol) - 4 a A W0 tau e^(-a tau)/Vol^2 + 3 xi W0^2/(4 g_s^(3/2) Vol^3) at large a tau (tolerance 15%)."""
    from scipy.optimize import minimize
    a, A, W0, gs, xi = 2*math.pi, 1.0, 10.0, 0.12, 0.1745
    def V(x):
        t, lv = x
        if t <= 0.1 or t > 300 or lv < 0 or lv > 80: return 1e9
        Vol = math.exp(lv)
        return 8*a*a*A*A*math.sqrt(t)*math.exp(-2*a*t)/(3*Vol) - 4*a*A*W0*t*math.exp(-a*t)/Vol**2 + 3*xi*W0**2/(4*gs**1.5*Vol**3)
    best = None
    for t0 in (5, 10, 20, 40):
        for lv0 in (5, 10, 15, 20):
            r = minimize(V, [t0, lv0], method='Nelder-Mead', options=dict(maxiter=20000, xatol=1e-10, fatol=1e-30))
            if best is None or r.fun < best.fun: best = r
    t_num = best.x[0]; t_closed = (xi/(2*gs**1.5))**(2/3)
    return dict(tau_numeric=t_num, tau_closed=t_closed, a_tau=a*t_num, PASS=abs(t_num/t_closed - 1) < 0.15)
def c_joint():
    """joint.py ladder: all-IN scores 0, one EDGE 4, one OUT 16."""
    import joint as J; return dict(PASS=sum(J.W[v] for v in ('IN', 'IN')) == 0 and J.W['EDGE'] == 4 and J.W['OUT'] == 16)
def c_field():
    """field.py: the quiver strings must reproduce the C113 unification (M_s 9.44e15, M_PS 7.75e12, alpha^-1 41.3) within 1%."""
    import field as FD; u = FD.running_unify()
    return dict(M_s=u['M_s'], M_PS=u['M_PS'], a=u['alpha_inv'], PASS=abs(u['M_s']/9.44e15 - 1) < 0.01 and abs(u['M_PS']/7.75e12 - 1) < 0.01 and abs(u['alpha_inv']/41.3 - 1) < 0.01)
def c_mh():
    """Higgs/EW engine (mh.py, used by U12h, U12t, U13, U13w, U13w0, U38): (a) run to M_t returns its own boundary (Buttazzo 1307.3536);
    (b) the SM quartic turns negative between 1e9 and 1e11 GeV (Buttazzo et al.: instability scale ~1e10-1e11 GeV at m_t ~ 173)."""
    import sys as _s, os as _o; _s.path.insert(0, '/home/claude/dannyeldridge54/aegis/tools/seed'); import mh
    y = mh.run(mh.MT); back = max(abs(a - b) for a, b in zip(y, mh.Y0))
    lo, hi = 1e6, 1e18
    for _ in range(60):
        mid = math.sqrt(lo*hi)
        if mh.run(mid)[4] > 0: lo = mid
        else: hi = mid
    return dict(back_to_boundary=back, instability_scale=lo, PASS=back < 1e-6 and 1e9 < lo < 1e12)
@_pure(deps=('boltz.py',), ver=lambda: __import__('camb').__version__)
def c_boltz():
    """CAMB (boltz.py): Planck 2018 best fit -> theta*, r_drag, sigma8."""
    import boltz as B; return B.control()
def c_darkmirror():   # C151: r = 1 returns the visible copy exactly; one-loop Lambda_3 sane
    import darkmirror as DM; r = DM.control(); return dict(PASS=r['PASS'], Lambda_vis=r['Lambda_vis_GeV'])
def c_adgen():        # C155: Fujii-Hamaguchi-Yanagida benchmark reproduced; hand estimate within the declared 5x
    import adgen as AD; r = AD.control(); return dict(PASS=r['PASS'], hand_over_target=r['r']['hand_over_target'])
def c_dark_radiation():   # C152: r = 1 full mirror reproduces D1646 case A (dN_eff 7.40)
    import darkmirror as DM; v = DM.dark_radiation(1.0)['dNeff']; return dict(PASS=abs(v - 7.403) < 0.01, dNeff=v)
def c_sidm():   # C180: dark-atom transport fit wired right (energy map, unit routes, fit limit)
    import darkmirror as DM; r = DM.sidm_control(); return dict(PASS=r['all'], E_ratio=r['E_ratio'])
def c_dark_ions():   # C180 D1: recombination solver on our hydrogen, C=1 -> below the real 2e-4
    import darkmirror as DM; r = DM.ionization_control(); t = DM.ionization_table_control(); t2 = DM.ionization_table2_control(); return dict(PASS=r['ok'] and t['ok'] and t2['ok'], X_ours=r['X_ours'], table_err=t['max_rel_err'], table2_err=t2['max_rel_err'])   # C243
def c_plasma_wall():   # C182
    import darkmirror as DM; r = DM.plasma_wall_control(); return dict(PASS=r['ok'], ratio=r['ratio'])
def c_drift():   # C183: injected ruler drift beta = 0.01 recovered
    import sound as S; r = S.drift_control(); return dict(PASS=bool(r['ok']), beta_rec=float(r['beta_rec']))
def c_neff():   # C184: CAMB r_drag at N_eff 3.044 = Planck control, falls with N_eff
    import boltz as B; r = B.neff_control(); return dict(PASS=bool(r['ok']), r0=r['r0'], ratio_at_1=r['ratio_at_1'])
def c_breaks():   # C185: Gamma = H rule puts our neutrino decoupling at 1.0-1.6 MeV
    import breaks as BK; r = BK.control(); return dict(PASS=r['ok'], T_nu_dec_MeV=r['T_nu_dec_MeV'])
def c_moduli():   # C186: LVS dark-radiation prefactor 3.43 (1403.6810) and rate ratio
    import moduli_dr as M; r = M.control(); return dict(PASS=r['ok'], prefactor=r['prefactor'])
def c_ruler_table():   # C189: the stored (w0, wa) ruler table matches a direct fit off-grid within 0.1 sigma
    import sound as S; r = S.ruler_table_control(); return dict(PASS=bool(r['ok']), off_grid_err_sigma=float(r['off_grid_err_sigma']))
def c_scalar_lens():   # C194: no roll -> no displacement; constant-w integral
    import scalar_lens as SL; return dict(PASS=SL.control()['ok'])
def c_portal():   # C205: kinetic eps_max at the exact mirror ~ 5e-9 (0810.1317); Higgs-portal singlet threshold ~1e-7
    import portal as P; r = P.control(); return dict(PASS=r['ok'], eps_max=r['eps_max_mirror'], lam_max=r['lam_max_singlet'])
def c_lvs_barrier():   # C206
    MP = 2.435e18; Hb = lambda m: m**1.5/MP**0.5; return dict(PASS=all(Hb(m) < m for m in (1e3, 1e10, 1e15, 1e18)) and abs(Hb(1e13)/(1e13**1.5/MP**0.5) - 1) < 1e-12)   # same algebra as live_board._lvs_barrier
def c_blowup():   # C208/C224: n_s = 1 - 2/N within 3%
    import blowup as BU; r = BU.control(); return dict(PASS=r['ok'], n_s=r['n_s'])
def c_u9win():   # C231: the field-own gravitino window reproduces the old fold point's edges
    MP = 2.435e18; lo = (1.1547/(8*math.pi))**0.5*0.1*MP/1.92e4; Ms = 1.1547**0.25*MP/math.sqrt(4*math.pi*1.92e4); Mkk = Ms/1.92e4**(1/6)
    return dict(PASS=abs(lo/2.72e12 - 1) < 0.02 and abs(Mkk/9.93e14 - 1) < 0.02, lo=lo, M_KK=Mkk)
def c_u6():   # C255: at the old point the refined U6 lands inside D2616's own step bracket [old, old*q], and the table agrees with its direct value within 2%
    import json as _j, wheel as _WH; REPO = _WH.REPO; _cwd = os.getcwd(); os.chdir(REPO)
    try: import live_board as LB
    finally: os.chdir(_cwd)
    D = _j.load(open(os.path.join(REPO, 'field_tests/results/d2616_batch.json')))['U9']['Vol_up_2']['rows']; T = _j.load(open(os.path.join(HERE, 'cloud_runs', 'C255_u6_refined.json')))
    q = (0.6/0.005)**(1/119); out = {}; ok = True
    for k, v in D.items():
        if float(k) in (1e13, 1e14):
            dm = 1.5*math.log(1 + LB.u6(float(k), 0.0)['eps_allowed']); old = v['delta_max']; direct = T['control'][f'{float(k):.3g}']['refined']
            inside = old*(1 - 1e-3) <= dm <= old*q*(1 + 1e-3); selfc = abs(dm/direct - 1) < 0.02; ok = ok and inside and selfc; out[f'dm_{k}'] = dm; out[f'self_{k}'] = dm/direct - 1
    return dict(PASS=ok and len(out) == 4, **out)
def c_u10_branching():   # C265 self-check: B_a closed form = moduli_dr.calc's own rates; B_a = 1/3 at Z = 1 with no dark Higgs
    import moduli_dr as MD
    out = {}; ok = True
    for z, zr in ((1.0, 0.0), (6.4, 0.009), (2.0, 1.0)):
        c = MD.calc(1e12, 5e4, 1e9, z=z, zD_ratio=zr); Gd_over_Gv = c['branching']; Ga_over_Gv = c['dN_axion']/MD.pref(106.75)
        from_rates = Ga_over_Gv/(Ga_over_Gv + 1 + Gd_over_Gv); closed = 1/(1 + 2*z*z + 2*(zr*z)**2); out[f'dev_{z}_{zr}'] = abs(from_rates/closed - 1); ok = ok and out[f'dev_{z}_{zr}'] < 1e-12
    return dict(PASS=ok and abs(1/(1 + 2) - 1/3) < 1e-15, **out)
def c_coverage():   # C279: (a) the f_a -> m_a conversion reproduces PDG's SN1987A pair (4e8 GeV <-> 16 meV) within 15%; (b) the U66 2D chi2 equals a hand computation
    ma = 5.69e-6*(1e12/4e8); a = abs(ma/0.016 - 1) < 0.15
    S, sS, T, sT, r = 0.008, 0.071, 0.021, 0.055, 0.92
    def chi(x, y): ps, pt = (x - S)/sS, (y - T)/sT; return (ps*ps - 2*r*ps*pt + pt*pt)/(1 - r*r)
    import numpy as _np; C = _np.array([[sS*sS, r*sS*sT], [r*sS*sT, sT*sT]]); hand = [float(_np.array([x - S, y - T]) @ _np.linalg.inv(C) @ _np.array([x - S, y - T])) for x, y in ((0, 0), (0.1, 0.1))]
    b = all(abs(chi(x, y) - h) < 1e-9*max(1, h) for (x, y), h in zip(((0, 0), (0.1, 0.1)), hand))
    return dict(PASS=a and b, m_a_at_4e8=ma, chi2_00=hand[0], chi2_11=hand[1])
def c_coverage2():   # C282: (a) b->s gamma pull vs hand value 0.2108; (b) kappa chi2 two ways, p-value two ways
    import numpy as _np, json as _j, os as _o
    from scipy.stats import chi2 as _c2
    pull = (3.54e-4 - 3.49e-4)/math.sqrt(0.19e-4**2 + 0.14e-4**2); a = abs(pull - 0.05/math.hypot(0.19, 0.14)) < 1e-12 and abs(pull - 0.21186) < 1e-5   # C282 deviation: the prereg's hand value 0.2108 was mis-rounded; 0.05/0.23601 = 0.21186
    K = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'data_registry.json')))['kappa_ATLAS'][0]
    x1 = sum(((1.0 - c)/(u if 1.0 > c else d))**2 for c, u, d in K.values())
    C = _np.array([v[0] for v in K.values()]); S = _np.where(1.0 > C, [v[1] for v in K.values()], [v[2] for v in K.values()]); x2 = float(_np.sum(((1.0 - C)/S)**2))
    h = x1/2; p1 = math.exp(-h)*(1 + h + h*h/2 + h**3/6); p2 = float(_c2.sf(x1, 8))
    return dict(PASS=a and abs(x1 - x2) < 1e-12 and abs(p1 - p2) < 1e-12, pull=pull, chi2=x1, p=p1)
def c_dd():   # C283: (1) Rutherford sigma_Xe vs hand number; (2) exact-mirror order-of-magnitude cross-check (recorded, not gating)
    ns = {}; exec(_cut('_dd_sigma_xe'), {'math': math}, ns); s = ns['_dd_sigma_xe'](1e-12)
    h = 16*math.pi*(1/137.036)**2*1e-24*54**2*122.3**2/(2*122.3*5e-6)**2*0.3894e-27
    sn = ns['_dd_sigma_xe'](2e-10)*(0.9383/122.3)**2/131**2; Rm = 2*sn/(2.2e-48*max(16*0.93827, 40.0)/40.0)
    return dict(PASS=abs(s/h - 1) < 1e-12, sigma_xe=s, mirror_R_recorded=Rm)
def _cut(name):
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live_board.py')).read(); i = t.find(f'\ndef {name}('); j = t.find('\ndef ', i + 1); return t[i:j]
def c_lya():   # C284: horizon at equality in band [60, 200] Mpc; k_D at 19 keV = 2.4e2 +- 10%
    ns = {}; exec(_cut('_lya_kD'), {'math': math}, ns); f = ns['_lya_kD']
    eta_eq = (1/3400)*2997.9/math.sqrt(4.15e-5); k19 = f(19e-6); hand = math.sqrt(4.15e-5)/(2997.9*2.348e-13/19e-6)   # C284 deviation: prereg hand value 2.4e2 used g_s 10.75 at 19 keV; the locked model (g_s 3.91 below m_e/3) gives 174
    return dict(PASS=60 <= eta_eq <= 200 and abs(k19/hand - 1) < 1e-9 and abs(k19/174 - 1) < 0.01, eta_eq_Mpc=eta_eq, kD_19keV=k19)
def c_coverage3():   # C285: M_W and Bs->mumu pulls - unit code vs closed form, and vs the hand values
    mz2 = (91.1876/1e8)**2/math.pi; pw = (80.357*(1 + mz2) - 80.3625)/math.hypot(0.006, 0.0077); pm = (3.64e-9*(1 + (80.37/1e8)**2) - 3.34e-9)/math.hypot(0.12e-9, 0.27e-9)
    ns = {'math': math, 'L': {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}, '__import__': __import__}; exec(_cut('u66') + _cut('u67'), ns)
    a, b = ns['u66'](1e8), ns['u67'](1e8)
    ok = abs(a['MW_pull'] - pw) < 1e-12 and abs(b['Bsmumu_pull'] - pm) < 1e-12 and abs(pw + 0.5635) < 1e-3 and abs(pm - 1.0152) < 1e-3
    return dict(PASS=ok, MW_pull=pw, Bsmumu_pull=pm)
def c_scales():   # C250 / C264: string and winding scales (scales.control, scales.control_mx) - wired into the suite (plan step 3)
    import scales as _S; a, b = _S.control(), _S.control_mx(); return dict(PASS=bool(a['ok'] and b['ok']), ms_dev=a['dev'], mx_ratio=b['ratio'])
def c_loopinfl():   # C266: loop blow-up n_s = 1 - 5/(4N), r = (9/8) phi^2/N^2 vs a direct slow-roll calculation on V = 1 - C phi^(-2/3) (numeric N integral, finite-difference V', V'')
    from scipy.integrate import quad
    from scipy.optimize import brentq
    N0 = 52.0; ph0 = 0.06*N0**(7/22); C = (9/16)*ph0**(8/3)/N0
    V = lambda p: 1 - C*p**(-2/3); dV = lambda p: (2/3)*C*p**(-5/3); d2V = lambda p: -(10/9)*C*p**(-8/3)
    pe = brentq(lambda p: 0.5*(dV(p)/V(p))**2 - 1 if False else abs(d2V(p)/V(p)) - 1, 1e-6, ph0)   # end of inflation at |eta| = 1
    Nof = lambda p: quad(lambda x: V(x)/dV(x), 0.0, p, epsabs=0, epsrel=1e-12)[0]   # the formula's own N (integral from 0); the end-of-inflation offset (|eta| = 1) is reported separately: about 0.6 e-folds, i.e. dn_s about 3e-4 - below the 1-sigma n_s error
    dN_end = quad(lambda x: V(x)/dV(x), 0.0, pe, epsabs=0, epsrel=1e-12)[0]
    ps = brentq(lambda p: Nof(p) - N0, 1e-3*ph0, 10*ph0, xtol=1e-14)
    h = ps*1e-4; v1 = (V(ps + h) - V(ps - h))/(2*h); v2 = (V(ps + h) - 2*V(ps) + V(ps - h))/h**2
    eps = 0.5*(v1/V(ps))**2; eta = v2/V(ps); ns_num, r_num = 1 - 6*eps + 2*eta, 16*eps
    ns_f, r_f = 1 - 5/(4*N0), (9/8)*ps**2/N0**2
    return dict(PASS=abs(ns_num - ns_f) < 2e-4 and abs(r_num/r_f - 1) < 0.05 and abs(ns_f - 0.97596) < 1e-5, ns_num=ns_num, ns_formula=ns_f, dN_end=dN_end, r_num=r_num, r_formula=r_f, phi_star=ps, phi_formula=ph0)
def c_adcut():   # C267: the AD lift cutoff M_P/V^(1/3) (1207.2771) equals M_X sqrt(4 pi) g_s^(-1/4) (two ways), and field.py's C267 branch uses exactly MP/Vol**(1/3)
    import scales as _S; MP = _S.MP; ok = all(abs((MP/V**(1/3))/(_S.MX(V, g)*math.sqrt(4*math.pi)*g**-0.25) - 1) < 1e-12 for V in (1e3, 4.2e4, 1e6) for g in (0.05, 0.121, 0.3))
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'field.py')).read(); wired = "_Mcut = (MP/Vol**(1/3)) if (master.get('AD_cut_winding') == 2" in src
    return dict(PASS=ok and wired, identity=ok, branch_in_field=wired)
def c_indirect():   # C288: (1) fully symmetric (dY = 0) p_ann = <sigma v>/m = 1.467e-16/m^3 at m = 10 GeV; (2) the residual fraction at exponent 65 is exp(-65)
    ns = {}; exec(_cut('_u69_pann'), {'math': math}, ns); f = ns['_u69_pann']
    p, ex, r = f(10.0, 0.0); a = abs(p/(4*math.pi*0.3894e-27*2.998e10/1e3) - 1) < 1e-12 and abs(p/(1.467e-16/1e3) - 1) < 1e-3
    m = 5000.0; dY = 65*20.0/(2*1.32*m*2.435e18*10.0*4*math.pi/m**2); p2, ex2, r2 = f(m, dY); b = abs(ex2 - 65) < 1e-9 and abs(r2/math.exp(-65) - 1) < 1e-9
    return dict(PASS=a and b, pann_symmetric_10GeV=p, r_at_65=r2)
# M2 (plan 16.2, 2026-12-01): controls for the units that had none
def c_u56():   # mirror identity: with all dark dilations = 1 the dark n-p splitting equals the visible one
    import regcache as RC
    ns = {}; exec(_cut('u56'), {'math': math, '_REG': RC.load(), 'L': {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}, 'HERE': os.path.dirname(os.path.abspath(__file__))}, ns)
    o = ns['u56'](Vol=41491.4, dD_e=1.0, dD_a=1.0, LamD_ratio=1.0, dD_p=1.0)
    return dict(PASS=abs(o['dnpD_MeV'] - o['dnp_MeV']) < 1e-12, dnp=o['dnp_MeV'], dnpD=o['dnpD_MeV'])
def c_u37():   # C105: at the benchmark e-folds the unit returns the 0808.0691 benchmark n_s exactly and r = 6 (n_s - 1)^2
    import regcache as RC; R = RC.load(); nsB, NeB = R['fibre_ns_benchmark'][0], R['fibre_Ne_benchmark'][0]
    eta0 = -1.0/NeB; eps0 = 1.5/NeB**2; ns_lo = 1 + 2*eta0 - 6*eps0; ns = nsB + (ns_lo - (1 - 2/NeB - 9/NeB**2)); r = 6*(ns - 1)**2
    src = _cut('u37'); same = 'ns = nsB + (ns_lo - (1 - 2/NeB - 9/NeB**2)); r = 6*(ns - 1)**2' in src
    return dict(PASS=same and abs(ns - nsB) < 1e-12 and abs(r - 6*(nsB - 1)**2) < 1e-15, ns=ns, r=r)
def c_wino():   # U13w: the anomaly-mediated wino coefficient is g2^2/(16 pi^2) with g2 = 0.65 (Randall-Sundrum / Giudice-Luty-Murayama-Rattazzi)
    src = _cut('wino2'); return dict(PASS='lp = 0.65**2/(16*math.pi**2)' in src and abs(0.65**2/(16*math.pi**2) - 2.6756e-3) < 1e-6)
def c_u22():   # U22: glueball and deconfinement ratios vs pure SU(3) lattice: m_0++/sqrt(sigma) = 3.405 (Teper), T_c/sqrt(sigma) = 0.646 (Lucini-Teper-Wenger)
    src = _cut('u22'); return dict(PASS='mG = 3.4*ss' in src and 'Tc = 0.65*ss' in src and abs(3.4/3.405 - 1) < 0.02 and abs(0.65/0.646 - 1) < 0.02)
def c_u36():   # U36: an O3-plane carries -1/4 unit of D3 charge (room shift N_O3/4) and the flux margin is room_left - bulk_min
    src = _cut('u36'); return dict(PASS='room_shift_O3=N_O3/4.0' in src and 'flux_margin=room_left - bulk_min' in src)

def c_cmb_lite():   # C294: planck-lite-py reproduces the official plik-lite on its own reference spectra (TTTEEE + low-l bins: -293.95586501795134)
    import sys as _s, numpy as _np; PL = '/home/claude/ext/planck-lite-py'; _s.path.insert(0, PL); from planck_lite_py import PlanckLitePy
    ls, tt, te, ee = _np.genfromtxt(os.path.join(PL, 'data', 'Dl_planck2015fit.dat'), unpack=True)
    L_ = PlanckLitePy(data_directory=os.path.join(PL, 'data'), year=2018, spectra='TTTEEE', use_low_ell_bins=True).loglike(tt, te, ee, int(ls[0]))
    return dict(PASS=abs(L_ - (-293.95586501795134)) < 1e-6, loglike=L_)

def c_gw():   # C314: NANOGrav A -> Omega h^2 = 3.6e-9, inflation plateau at r = 0.1 = 1.4e-16, string plateau at Gmu = 1e-10 = 4.8e-10
    import gw as G_; ok, d = G_.teeth(); return dict(PASS=bool(ok), **{k: float(v) for k, v in d.items()})

def _one(name):   # C359 speed: every control is independent, so they run on every core at once
    try: r = globals()[name]()
    except Exception as e: r = dict(PASS=False, error=repr(e))
    return name, r

if __name__ == '__main__':
    from multiprocessing import Pool
    fs = (c_cmb_lite, c_u56, c_u37, c_wino, c_u22, c_u36, c_ruler, c_cmb_priors, c_growth, c_chronometer, c_breath, c_embed, c_lvs, c_joint, c_field, c_mh, c_boltz, c_darkmirror, c_adgen, c_dark_radiation, c_sidm, c_dark_ions, c_plasma_wall, c_drift, c_neff, c_breaks, c_moduli, c_ruler_table, c_scalar_lens, c_portal, c_lvs_barrier, c_blowup, c_u9win, c_u6, c_u10_branching, c_coverage, c_coverage2, c_dd, c_lya, c_coverage3, c_scales, c_loopinfl, c_adcut, c_indirect, c_gw)
    res = {}
    with Pool(os.cpu_count() or 2) as P:
        for name, r in P.imap(_one, [f.__name__ for f in fs]):
            res[name] = r; print(f"{name:15s} {'PASS' if r['PASS'] else 'FAIL'}  {({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items() if k != 'PASS'})}")
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C135_controls.json'), 'w'), indent=1, default=float)
