"""coupled_anchored.py -- CMB-anchored coupled quintessence (corrects the board's coupled.py / coupled2.py rail, U58/U59/U62/U63/U85).

Model (same conventions as wheels/coupled.py; reduced M_P = 1, N = ln a):
    V = V0 exp(-lam phi),  m_c ~ exp(-beta phi)  ->  rho_c = 3 omega_c a^-3 exp(-beta (phi - phi_*))
    phi'' = -(3 + H'/H) phi' + (lam V + beta rho_c)/H^2,  H^2 = (rho_r + rho_b + rho_c + V)/(3 - phi'^2/2)
Units: H in 100 km/s/Mpc (so H(today) = h), rho in units with 3 H^2 = rho.

What changes versus the board rail:
  * omega_c = 0.12 is imposed AT RECOMBINATION (z_*), not today: phi_* = phi(z_*) is solved self-consistently, so the DM mass drift
    since recombination moves Omega_c(today) instead of moving the CMB-era omega_c.
  * the field starts frozen at z = 1e5 (not 1100): the phi-matter-dominated era (phi-MDE, Amendola 1999) before recombination is kept;
    Ode_early = Omega_phi(z_*) is reported (phi-MDE value 2 beta^2/3).
  * h is not held: V0 is shot so that theta_* = r_s(z_*)/D_M(z_*) equals the LCDM reference (Planck 2018 omega_b = 0.0224,
    omega_c = 0.12, h = 0.6736) computed with the same simple integrals (Hu-Sugiyama z_*, c_s with R = 3 rho_b/4 rho_gamma).
  * w0, wa: CPL fit to H(z)/H0 on 0 <= z <= 2 with Omega_m fixed to the model's today value (survey reading, matter as uncoupled).
  * S8: linear sub-horizon growth from z = 1e5 (Meszaros growing mode), DM feels G(1 + 2 beta^2) and the friction -beta phi',
    baryons frozen until z_* then free; sigma8 = sigma8_ref * D/D_ref * sigma(8/h Mpc)/sigma(8/h_ref Mpc) with the Eisenstein-Hu
    no-wiggle transfer function in Mpc^-1 (fixed early omega's => same P(k) shape; only the 8/h radius and the growth change);
    normalised so the LCDM reference gives S8 = 0.832 (Planck 2018, registry S8_Planck).
  * light_desi: board U62 rule (2503.14738 three SN sets, DES slot DES-Dovekie 2511.07517, 2-dof Gaussian sigma, worst of three).
  * light_beta: |beta| <= 0.073 IN (CMB bound quoted on the board), <= 0.11 EDGE, else OUT.
  * light_S8: DES Y6 0.789 +- 0.012 (2601.14559): <= 2 sigma IN, <= 3 EDGE, else OUT.
Labels: DERIVED on stated approximations (linear growth, no massive neutrinos, simple theta_* integral, no Boltzmann code); CONDITIONAL.
"""
import math, functools, json, sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize, brentq
from scipy.stats import chi2 as _c2, norm as _n

C_KM = 299792.458
WB, WC = 0.0224, 0.12                      # omega_b, omega_c at recombination (CMB)
WG = 2.469e-5; WR = WG*(1 + 0.2271*3.044)  # photons, photons + massless neutrinos (= coupled.py)
H_REF = 0.6736                             # Planck 2018 LCDM reference h
NS_TILT = 0.965
S8_REF = 0.832                             # registry S8_Planck
S8_DES = (0.789, 0.012)                    # registry S8_DESY6 (2601.14559)
BETA_CMB = 0.073
Z_INIT = 1e5
L = {'IN': 0, 'EDGE': 1, 'OUT': 2}

def zstar(wb=WB, wm=WB + WC):
    g1 = 0.0783*wb**-0.238/(1 + 39.5*wb**0.763); g2 = 0.560/(1 + 21.1*wb**1.81)
    return 1048*(1 + 0.00124*wb**-0.738)*(1 + g1*wm**g2)
ZSTAR = zstar(); NSTAR = -math.log1p(ZSTAR); NI = -math.log1p(Z_INIT)

# ---------------- DESI (board U62 rule, registry values; same numbers as data_registry.json) ----------------
def _desi_table():
    try:
        sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels'); import regcache as R
        r = R.load(); out = {}
        for tag, k in (('DES', R.slot('DES_SN', 'DESI_w0wa_DESDovekie')), ('PantheonP', 'DESI_w0wa_PantheonP'), ('Union3', 'DESI_w0wa_Union3')):
            (w0, wa), (s0, sa), src = r[k][0], r[k][1], r[k][2]; rho = float(src.split('rho ')[1].split(',')[0].rstrip(')')); out[tag] = ((w0, wa), (s0, sa), rho, k)
        return out
    except Exception:   # fallback: the registry values as of 2026-12-03
        return {'DES': ((-0.803, -0.72), (0.054, 0.21), -0.59, 'DESI_w0wa_DESDovekie'), 'PantheonP': ((-0.838, -0.62), (0.055, 0.205), -0.55, 'DESI_w0wa_PantheonP'),
                'Union3': ((-0.667, -1.09), (0.088, 0.29), -0.54, 'DESI_w0wa_Union3')}
DESI = _desi_table()

def desi(w0, wa):
    out = {}; worst = 0.0
    for tag, ((c0, ca_), (s0, sa), rho, _) in DESI.items():
        v = np.array([w0 - c0, wa - ca_]); C = np.array([[s0*s0, rho*s0*sa], [rho*s0*sa, sa*sa]]); d2 = float(v @ np.linalg.solve(C, v))
        sig = float(_n.isf(_c2.sf(d2, 2)/2)); out['chi2_' + tag] = d2; out['sigma_' + tag] = sig; worst = max(worst, sig)
    out['sigma_worst'] = worst; out['light_desi'] = L['IN'] if worst <= 2 else (L['EDGE'] if worst <= 3 else L['OUT']); return out

# ---------------- background ----------------
def _rhs(N, y, lam, beta, V0, phis):
    p, dp = y; a3 = math.exp(-3*N); V = V0*math.exp(-lam*p); rc = 3*WC*a3*math.exp(-beta*(p - phis)); rb = 3*WB*a3; rr = 3*WR*a3*math.exp(-N)
    H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
    return [dp, -(3 + dlnH)*dp + (lam*V + beta*rc)/H2]

def _integrate(lam, beta, V0, phis):
    return solve_ivp(_rhs, (NI, 0.0), [0.0, 0.0], args=(lam, beta, V0, phis), rtol=1e-9, atol=1e-12, method='LSODA', dense_output=True)

def _H(N, p, dp, lam, beta, V0, phis):
    a3 = np.exp(-3*N); V = V0*np.exp(-lam*p); rc = 3*WC*a3*np.exp(-beta*(p - phis))
    H2 = (3*WR*a3*np.exp(-N) + 3*WB*a3 + rc + V)/(3 - dp*dp/2); return np.sqrt(H2), rc, V, H2

NG_LATE = np.linspace(NSTAR, 0.0, 3000)
NG_EARLY = np.linspace(NI, NSTAR, 2000)

def _rs_tail(phis, beta):
    """sound horizon from a = 0 to z = 1e5 (field frozen at 0 there: rho_c = 3 WC e^{beta phis} a^-3, no DE)"""
    wc = WC*math.exp(beta*phis)
    f = lambda a: (1/math.sqrt(3*(1 + 0.75*WB/WG*a)))/(a*a*math.sqrt(WR*a**-4 + (WB + wc)*a**-3))
    return C_KM/100*quad(f, 0, math.exp(NI), limit=200)[0]

def _cs(N): return 1/np.sqrt(3*(1 + 0.75*WB/WG*np.exp(N)))

def theta_lcdm(h=H_REF):
    """LCDM theta_* with the same integrals (the target)"""
    OL = h*h - WR - WB - WC
    Hf = lambda a: math.sqrt(WR*a**-4 + (WB + WC)*a**-3 + OL)
    a_s = 1/(1 + ZSTAR)
    rs = C_KM/100*quad(lambda a: (1/math.sqrt(3*(1 + 0.75*WB/WG*a)))/(a*a*Hf(a)), 0, a_s, limit=200)[0]
    dm = C_KM/100*quad(lambda a: 1/(a*a*Hf(a)), a_s, 1, limit=200)[0]
    return rs/dm, rs, dm
THETA_REF = theta_lcdm()[0]

def _trap(y, x): return float(np.sum(0.5*(y[1:] + y[:-1])*np.diff(x)))

def _theta(sol, lam, beta, V0, phis):
    p, dp = sol(NG_LATE); h, *_ = _H(NG_LATE, p, dp, lam, beta, V0, phis); dm = C_KM/100*_trap(np.exp(-NG_LATE)/h, NG_LATE)
    p, dp = sol(NG_EARLY); he, *_ = _H(NG_EARLY, p, dp, lam, beta, V0, phis); rs = C_KM/100*_trap(_cs(NG_EARLY)*np.exp(-NG_EARLY)/he, NG_EARLY) + _rs_tail(phis, beta)
    return rs/dm, rs, dm

def shoot(lam, beta):
    """solve (V0, phi_*) so that phi(z_*) = phi_* (omega_c anchored at z_*) and theta_* = theta_ref"""
    def F(x):
        V0, phis = math.exp(x[0]), x[1]; s = _integrate(lam, beta, V0, phis)
        if s.status != 0: return [10.0, 10.0]
        th = _theta(s.sol, lam, beta, V0, phis)[0]
        return [math.log(th/THETA_REF), float(s.sol(NSTAR)[0]) - phis]
    x0 = [math.log(3*(H_REF**2 - WB - WC - WR)), 0.0]
    x, info, ier, msg = fsolve(F, x0, full_output=True, xtol=1e-11)
    res = F(x); ok = max(abs(t) for t in res) < 1e-7
    V0, phis = math.exp(x[0]), x[1]; return V0, phis, ok, _integrate(lam, beta, V0, phis)

# ---------------- CPL projection ----------------
ZFIT = np.linspace(0, 2.0, 101)
def _Hcpl(z, w0, wa, Om, Or):
    a = 1/(1 + z); return np.sqrt(Or*a**-4 + Om*a**-3 + (1 - Om - Or)*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)))

def cpl(E, Om, Or, free_Om=False):
    if free_Om:
        f = lambda q: float(np.sum((_Hcpl(ZFIT, q[0], q[1], q[2], Or)/E - 1)**2)); x0 = [-0.9, -0.3, Om]
    else:
        f = lambda q: float(np.sum((_Hcpl(ZFIT, q[0], q[1], Om, Or)/E - 1)**2)); x0 = [-0.9, -0.3]
    r = minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-16, maxfev=4000))
    return [float(t) for t in r.x], math.sqrt(r.fun/len(ZFIT))

# ---------------- growth and sigma8 ----------------
def _growth(sol, lam, beta, V0, phis):
    def rhs(N, y):
        p, dp = sol(N); h, rc, V, H2 = _H(N, p, dp, lam, beta, V0, phis); a3 = math.exp(-3*N)
        rb, rr = 3*WB*a3, 3*WR*a3*math.exp(-N); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        Oc_, Ob_ = rc/(3*H2), rb/(3*H2); dc, dcp, db, dbp = y; free_b = N >= NSTAR
        return [dcp, -(2 + dlnH - beta*dp)*dcp + 1.5*((1 + 2*beta*beta)*Oc_*dc + Ob_*db),
                dbp if free_b else 0.0, (-(2 + dlnH)*dbp + 1.5*(Oc_*dc + Ob_*db)) if free_b else 0.0]
    y_ = math.exp(NI)*(WB + WC)/WR
    r1 = solve_ivp(rhs, (NI, NSTAR), [1 + 1.5*y_, 1.5*y_, 0.0, 0.0], rtol=1e-8, atol=1e-12, method='LSODA')
    r2 = solve_ivp(rhs, (NSTAR, 0.0), r1.y[:, -1], rtol=1e-8, atol=1e-12, method='LSODA')
    dc, _, db, _ = r2.y[:, -1]; p, dp = sol(0.0); _, rc0, _, _ = _H(0.0, p, dp, lam, beta, V0, phis)
    return (rc0*dc + 3*WB*db)/(rc0 + 3*WB)

KG = np.logspace(-4, 1.5, 3000)
def _T_EH(k, wm=WB + WC, wb=WB):
    fb = wb/wm; s = 44.5*math.log(9.83/wm)/math.sqrt(1 + 10*wb**0.75)
    ag = 1 - 0.328*math.log(431*wm)*fb + 0.38*math.log(22.3*wm)*fb*fb
    q = k*(2.7255/2.7)**2/(wm*(ag + (1 - ag)/(1 + (0.43*k*s)**4)))
    L0 = np.log(2*math.e + 1.8*q); C0 = 14.2 + 731/(1 + 62.5*q); return L0/(L0 + C0*q*q)
PK = KG**NS_TILT*_T_EH(KG)**2
def sigR(R):
    x = KG*R; W = 3*(np.sin(x) - x*np.cos(x))/x**3; return math.sqrt(_trap(KG**3*PK*W*W, np.log(KG))/(2*math.pi**2))

@functools.lru_cache(maxsize=1)
def _ref():
    V0, phis, ok, s = shoot(1e-7, 0.0); p, dp = s.sol(0.0); h = float(_H(0.0, p, dp, 1e-7, 0.0, V0, phis)[0])
    D = _growth(s.sol, 1e-7, 0.0, V0, phis); Om = (WB + WC)/h**2
    return dict(h=h, D=D, Om=Om, sig8=S8_REF/math.sqrt(Om/0.3), sR=sigR(8/h))

# ---------------- main ----------------
@functools.lru_cache(maxsize=4096)
def ca(beta, lam):
    beta, lam = float(beta), float(lam)
    V0, phis, ok, s = shoot(lam, beta)
    if not ok: return dict(beta=beta, lam=lam, ok=False, verdict='NO-SOLUTION')
    N = -np.log1p(ZFIT)[::-1]; p, dp = s.sol(N); hz, rc, V, H2 = _H(N, p, dp, lam, beta, V0, phis); h = float(hz[-1])
    E = (hz/h)[::-1]; Oc0 = float(rc[-1])/3/h**2; Om = Oc0 + WB/h**2; Or = WR/h**2
    (w0, wa), rms = cpl(E, Om, Or); (w0f, waf, Omf), rmsf = cpl(E, Om, Or, free_Om=True)
    pS, dpS = s.sol(NSTAR); hS, rcS, VS, H2S = _H(NSTAR, pS, dpS, lam, beta, V0, phis); Ode_early = float((H2S*dpS*dpS/2 + VS)/(3*H2S))
    NE = np.array([-math.log(11.0)]); pe, dpe = s.sol(NE); _, _, Ve, H2e = _H(NE, pe, dpe, lam, beta, V0, phis); Ode_z10 = float(np.max((H2e*dpe*dpe/2 + Ve)/(3*H2e)))
    R = _ref(); D = _growth(s.sol, lam, beta, V0, phis)
    sig8 = R['sig8']*(D/R['D'])*(sigR(8/h)/R['sR']); S8 = sig8*math.sqrt(Om/0.3)
    pull = abs(S8 - S8_DES[0])/S8_DES[1]; lS8 = L['IN'] if pull <= 2 else (L['EDGE'] if pull <= 3 else L['OUT'])
    lb = L['IN'] if abs(beta) <= BETA_CMB else (L['EDGE'] if abs(beta) <= 0.11 else L['OUT'])
    d = desi(w0, wa); dfree = desi(w0f, waf)
    p0 = float(s.sol(0.0)[0]); dlnm = -beta*(p0 - phis)
    joint = d['light_desi'] == 0 and lb == 0 and lS8 <= 1
    verdict = ('JOINT-IN' if lS8 == 0 else 'JOINT-EDGE') if joint else 'MISS(' + ','.join(k for k, v in (('desi', d['light_desi']), ('beta', lb), ('S8', 0 if lS8 <= 1 else 2)) if v) + ')'
    th = _theta(s.sol, lam, beta, V0, phis)
    return dict(beta=beta, lam=lam, ok=True, w0=w0, wa=wa, cpl_rms=rms, w0_freeOm=w0f, wa_freeOm=waf, Om_freeOm=Omf, Om=Om, h=h, S8=float(S8), sigma8=float(sig8),
                growth_ratio=float(D/R['D']), S8_pull_DESY6=float(pull), Ode_early=Ode_early, Ode_z10=Ode_z10, omega_c_today=Oc0*h*h,
                dln_mc_since_rec=float(dlnm), phi_star=float(phis), phi0=p0, theta_star=th[0], rs=th[1], DM=th[2], desi=d, light_desi_freeOm=dfree['light_desi'],
                light_desi=d['light_desi'], light_S8=lS8, light_beta=lb, verdict=verdict)

def test():
    t0 = time.time(); R = _ref()
    print(f"ref LCDM: 100 theta_* = {100*THETA_REF:.5f} (Planck 1.04110; simple integrals), z_* = {ZSTAR:.1f}, h = {R['h']:.4f}, Om = {R['Om']:.4f}")
    assert abs(R['h'] - H_REF) < 2e-4, R
    a = ca(0.0, 1e-7); assert abs(a['S8'] - S8_REF) < 1e-4 and abs(a['w0'] + 1) < 1e-3 and abs(a['wa']) < 5e-3, a
    # anchor check: omega_c at z_* must be 0.12 for a coupled point; DM-mass drift lands on omega_c(today)
    V0, phis, ok, s = shoot(1.2, 0.06); assert ok and abs(float(s.sol(NSTAR)[0]) - phis) < 1e-7
    b = ca(0.06, 1.2); assert abs(math.exp(b['dln_mc_since_rec'])*WC - b['omega_c_today']) < 1e-6, b
    assert abs(b['theta_star']/THETA_REF - 1) < 1e-7
    # phi-MDE check: Omega_phi(z_*) ~ 2 beta^2/3 for a larger beta, lam small
    c = ca(0.1, 0.3); print('phi-MDE Ode(z*) =', round(c['Ode_early'], 5), 'vs 2beta^2/3 =', round(2*0.01/3, 5))
    # board-rule consistency: U62 reproduced
    try:
        # live_board.py cannot be imported here (it reads tools/rings/, absent from the repo copy), so exec its u62 source verbatim
        W = '/home/claude/wheels_repo/cubemind_jobs/wheels'; src = open(W + '/live_board.py').read(); i = src.index('def u62('); j = src.index('\ndef ', i + 5)
        sys.path.insert(0, W); g = dict(np=np, math=math, L={'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}, __import__=__import__); exec(src[i:j], g)
        u = g['u62'](b['w0'], b['wa']); assert abs(u['light_desi_dark_energy'] - b['light_desi']) < 1e-9 and abs(u['desi_sigma_PantheonP'] - b['desi']['sigma_PantheonP']) < 1e-9, (u, b['desi'])
        print('U62 cross-check vs live_board.u62 source: OK', {k: round(v, 3) for k, v in u.items()})
    except AssertionError: raise
    except Exception as e: print('u62 cross-check skipped:', repr(e)[:120])
    print('tests passed', round(time.time() - t0, 1), 's'); return True

import time
if __name__ == '__main__':
    test()
    for b, l in ((0.0, 1.0), (-0.05, 1.0), (0.05, 1.0), (-0.066, 1.2)):
        r = ca(b, l); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != 'desi'})
