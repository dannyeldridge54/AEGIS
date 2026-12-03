"""Thawing-quintessence candidate for the UFE board (read-only use of the wheels engine).
Models (M_P = 1, H0 = 1 units, N = ln a):
  axion hilltop  V = V0 (1 + cos(phi/f))/2   (Kim-Nilles / Svrcek / Frieman-Hill-Stebbins-Waga PNGB), start phi_i = f*delta below the top
  exponential    V = V0 exp(-lam phi)        (LVS volume/fibre modulus class, Cicoli-Cunillera-Padilla-Pedro 2112.10779)
V0 is shot so Omega_phi(today) = 1 - Om - Or. Outputs: w(a), CPL (w0, wa) least-squares fit on z in [0, 1.5],
sigma8 ratio vs LCDM (same omega_m, same early normalisation, h chosen to keep the CMB distance D_M(z*) fixed),
growth index gamma(z=0), and the engine lights U50 (sound), U51 (growth), U62 (DESI) evaluated on the CPL fit.
python candidate.py           -> self-checks + scans + vacuum chain
"""
import math, sys, os
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
WHEELS = '/home/claude/wheels_repo/cubemind_jobs/wheels'
OMH2, ORH2 = 0.143, 4.18e-5*(1 + 0.2271*3.044)/(1 + 0.2271*3.044)   # same radiation convention as sound.py
ZSTAR = 1089.9

def background(kind, p, Om, Or, a_i=1e-4):
    """returns arrays N, phi, psi, H (H(a=1) = 1) for the shot V0."""
    if kind == 'axion':
        f, delta = p
        V = lambda x, V0: V0*(1 + math.cos(x/f))/2; dV = lambda x, V0: -V0*math.sin(x/f)/(2*f); x0 = f*delta
    else:
        lam, = p
        V = lambda x, V0: V0*math.exp(-lam*x); dV = lambda x, V0: -lam*V0*math.exp(-lam*x); x0 = 0.0
    def run(V0, dense=False):
        def rhs(N, y):
            x, s = y; a = math.exp(N); rm = 3*Om*a**-3; rr = 3*Or*a**-4; v = V(x, V0)
            H2 = (rm + rr + v)/(3 - s*s/2); dlnH = -(rm + 4*rr/3 + H2*s*s)/(2*H2)
            return [s, -(3 + dlnH)*s - dV(x, V0)/H2]
        sol = solve_ivp(rhs, [math.log(a_i), 0.0], [x0, 0.0], method='LSODA', rtol=1e-9, atol=1e-12, dense_output=dense)
        return sol
    def miss(V0):
        s = run(V0); x, ps = s.y[:, -1]; v = V(x, V0); H2 = (3*Om + 3*Or + v)/(3 - ps*ps/2); return H2 - 1.0
    Vtarget = 3*(1 - Om - Or)
    lo, hi = Vtarget*0.3, Vtarget*30
    if kind == 'axion': lo, hi = Vtarget/(1 + math.cos(delta))*2*0.999, Vtarget/(1 + math.cos(delta))*2*1e4
    V0 = brentq(miss, lo, hi, xtol=1e-12, rtol=1e-11)
    s = run(V0, dense=True); N = np.linspace(math.log(a_i), 0, 4000); x, ps = s.sol(N)
    a = np.exp(N); v = np.array([V(xi, V0) for xi in x]); H2 = (3*Om*a**-3 + 3*Or*a**-4 + v)/(3 - ps*ps/2)
    kin = 0.5*H2*ps*ps; w = (kin - v)/(kin + v)
    return dict(N=N, a=a, w=w, H=np.sqrt(H2), V0=V0, phi=x, Ophi=(kin + v)/(3*H2))

def cpl_fit(B, zmax=1.5):
    m = B['a'] >= 1/(1 + zmax); a = B['a'][m]; w = B['w'][m]
    A = np.vstack([np.ones_like(a), 1 - a]).T; (w0, wa), *_ = np.linalg.lstsq(A, w, rcond=None); return float(w0), float(wa)

def growth(B, Om):
    lnH = np.log(B['H']); dlnH = np.gradient(lnH, B['N'])
    def rhs(N, y):
        D, Dp = y; a = math.exp(N); H = np.interp(N, B['N'], B['H']); g = np.interp(N, B['N'], dlnH)
        return [Dp, -(2 + g)*Dp + 1.5*Om*a**-3/H**2*D]
    a0 = B['a'][0]; s = solve_ivp(rhs, [B['N'][0], 0.0], [a0, a0], rtol=1e-9, atol=1e-13, dense_output=True)
    D0, Dp0 = s.y[:, -1]; fz0 = Dp0/D0; Om0 = Om/B['H'][-1]**2
    return D0, fz0, math.log(fz0)/math.log(Om0), s

def lcdm_B(Om, Or):
    N = np.linspace(math.log(1e-4), 0, 4000); a = np.exp(N); H = np.sqrt(Om*a**-3 + Or*a**-4 + (1 - Om - Or))
    return dict(N=N, a=a, H=H, w=-np.ones_like(a))

def DMstar(B, h, Om, Or):   # comoving distance to z* in units of c/H0; beyond the table a -> matter+rad (DE negligible)
    zt = 1/B['a'][::-1] - 1; Ht = B['H'][::-1]; m = zt <= 1/B['a'][0] - 1
    I1 = np.trapezoid(1/Ht[m], zt[m]); I2 = quad(lambda z: 1/math.sqrt(Om*(1 + z)**3 + Or*(1 + z)**4), zt[m][-1], ZSTAR)[0]
    return (I1 + I2)/h

def solve_h(kind, p):
    """h such that D_M(z*) [Mpc] equals the LCDM one at Planck h = 0.6736 (theta* held, r_d fixed by omega_m, omega_b)."""
    hL = 0.6736; OmL, OrL = OMH2/hL**2, ORH2/hL**2; target = DMstar(lcdm_B(OmL, OrL), hL, OmL, OrL)/hL   # in Mpc*100/c units (1/h folded)
    def miss(h):
        Om, Or = OMH2/h**2, ORH2/h**2; return DMstar(background(kind, p, Om, Or), h, Om, Or)/h - target
    return brentq(miss, 0.55, 0.75, xtol=1e-5)

def evaluate(kind, p, fix_h=None, lights=True):
    h = fix_h or solve_h(kind, p); Om, Or = OMH2/h**2, ORH2/h**2
    B = background(kind, p, Om, Or); w0, wa = cpl_fit(B)
    D, f0, gam, _ = growth(B, Om); hL = 0.6736; DL, fL, gL, _ = growth(lcdm_B(OMH2/hL**2, ORH2/hL**2), OMH2/hL**2)
    s8r = D/DL; S8r = s8r*math.sqrt(Om/(OMH2/hL**2))
    out = dict(h=h, Om=Om, V0=B['V0'], w_today=float(B['w'][-1]), w0=w0, wa=wa, sigma8_ratio=s8r, S8_ratio=S8r, gamma0=gam, gamma0_LCDM=gL)
    if lights: out.update(engine_lights(w0, wa))
    return out

def engine_lights(w0, wa):
    sys.path.insert(0, WHEELS); import sound as SO, interlace as IL, regcache as RC
    from scipy.stats import chi2 as c2, norm as nm
    R = RC.load(); o = {}; worst = 0
    for tag, k in (('DESDovekie', 'DESI_w0wa_DESDovekie'), ('PantheonP', 'DESI_w0wa_PantheonP'), ('Union3', 'DESI_w0wa_Union3')):   # u62 logic, copied (live_board.py needs files absent here)
        (m0, ma), (s0, sa), src = R[k][0], R[k][1], R[k][2]; rho = float(src.split('rho ')[1].split(',')[0].rstrip(')'))
        v = np.array([w0 - m0, wa - ma]); C = np.array([[s0*s0, rho*s0*sa], [rho*s0*sa, sa*sa]]); d2 = float(v@np.linalg.solve(C, v))
        sg = float(nm.isf(c2.sf(d2, 2)/2)); o['sig_' + tag] = sg; worst = max(worst, sg)
    o['U62'] = 0 if worst <= 2 else (1 if worst <= 3 else 2)
    u50 = SO.u50(w0, wa); o['chi2_U50'] = float(u50['chi2_sound_thread']); o['U50'] = u50['light_sound']
    u51 = IL.u51(w0, wa); o['chi2_U51'] = float(u51['chi2_growth']); o['U51'] = u51['light_growth']
    return o

# ---------------- vacuum chain (LVS numbers from the brief) ----------------
VAC = dict(Vol=6.74e4, gs=0.1065, W0=3.79, Ms_GeV=1.5e15)
MP_GeV = 2.435e18; RHO_DE_MP4 = 3*(0.6736*2.133e-42/MP_GeV)**2*0.6847   # 3 H0^2 Omega_L in M_P^4 (H0 = 2.133e-42 h GeV)
def vacuum_chain(A=1.0):
    """Lambda^4 = A * W0 * S * e^{-S} / Vol^2 (LVS non-perturbative term, ESTIMATE, A = O(1) KNOB). Solve S, then f for three cycle types."""
    Vol, W0 = VAC['Vol'], VAC['W0']; tgt = RHO_DE_MP4*Vol**2/(A*W0)
    S = brentq(lambda S: math.log(S) - S - math.log(tgt), 50, 2000); tau = S/(2*math.pi)
    f_bulk = math.sqrt(1.5)/(2*math.pi*tau)                          # K = -3 ln(T+Tbar): K_TT = 3/(4 tau^2)
    f_fibre = 1/(math.sqrt(2)*2*math.pi*tau)                         # K3 fibre: K_ff = 1/(4 tau_f^2)
    f_blow = math.sqrt(2*3/(8*Vol*math.sqrt(tau)))/(2*math.pi)       # small blow-up cycle: K_ss = 3/(8 Vol sqrt(tau))
    rows = {}
    for nm_, f in (('bulk', f_bulk), ('fibre', f_fibre), ('blowup', f_blow)):
        mH = math.sqrt(1.5*0.6847)/f                                 # hilltop tachyonic mass / H0, from V0 = 3 H0^2 Omega_DE, m^2 = V0/(2 f^2)
        rows[nm_] = dict(f_MP=f, f_GeV=f*MP_GeV, m_over_H0=mH, ln_delta_needed=1.5*math.log(mH) - mH)   # Lin-Visinelli-Yanagida eq.6 scaling
    return dict(S=S, tau=tau, rho_DE_MP4=RHO_DE_MP4, cycles=rows)

if __name__ == '__main__':
    np.set_printoptions(precision=4)
    print('== self-checks ==')
    hL = 0.6736; Om, Or = OMH2/hL**2, ORH2/hL**2
    B = background('axion', (0.5, 1e-6), Om, Or); print('  frozen hilltop -> LCDM: w0, wa =', [round(x, 5) for x in cpl_fit(B)])
    # slow-roll thawing calibration (de Putter & Linder 0808.0189, wa ~ -1.58 (1+w0)); Scherrer-Sen 0712.3450 thawing w(a)
    for f, d in ((2.0, 0.6), (1.0, 0.25), (0.5, 0.02)):
        B = background('axion', (f, d), Om, Or); w0, wa = cpl_fit(B); print(f'  axion f={f} delta={d}: w0 {w0:+.3f} wa {wa:+.3f}  wa/(1+w0) {wa/(1 + w0):+.2f}')
    for lam in (0.5, 0.8, 1.0):
        B = background('exp', (lam,), Om, Or); w0, wa = cpl_fit(B); print(f'  exp lam={lam}: w0 {w0:+.3f} wa {wa:+.3f}  wa/(1+w0) {wa/(1 + w0):+.2f}')
    # Lin-Visinelli-Yanagida closure (2504.17638 eq.7 limit) checked analytically in vacuum_chain: F m = sqrt(1.5 Omega_DE) H0
    print('== scan (h from theta*; engine lights on the CPL fit) ==')
    for kind, p in (('exp', (0.8,)), ('exp', (1.155,)), ('exp', (math.sqrt(27/2),)), ('axion', (1.0, 0.25)), ('axion', (0.3, 0.003)), ('axion', (0.15, 1e-5)), ('axion', (0.08, 1e-10))):
        try:
            r = evaluate(kind, p); print(' ', kind, p, {k: round(float(v), 4) for k, v in r.items()})
        except Exception as e: print(' ', kind, p, 'FAIL', e)
    print('== vacuum chain ==')
    vc = vacuum_chain(); print('  S needed', round(vc['S'], 1), 'tau', round(vc['tau'], 2), 'rho_DE/M_P^4', f"{vc['rho_DE_MP4']:.3e}")
    for k, v in vc['cycles'].items(): print('  ', k, {a: (f'{b:.3e}' if isinstance(b, float) else b) for a, b in v.items()})
