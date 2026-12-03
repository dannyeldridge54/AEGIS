"""s8_coupled: S8 of the coupled-quintessence dark energy rail (coupled_de = 1), from linear sub-horizon growth.

Conventions (match wheels/coupled.py + coupled2.py exactly; M_P(reduced) = 1, H0 = 1, N = ln a):
  rho_c' = -3 rho_c - beta rho_c phi'          ->  m_c ∝ exp(-beta phi)
  phi''  = -(3 + H'/H) phi' - V_phi/H^2 + beta rho_c/H^2,   V = V0 exp(-slope phi)  (dd_shape 0 = 'exp')
  field frozen (phi = phi' = 0) at z = 1100 (the rail's own initial condition); rho_c(today) = 3 Oc, H(today) = 1 (shooting).
Growth (standard coupled-quintessence equations, Amendola astro-ph/9908023 / Pettorino-Baccigalupi 0802.1086 form, written from knowledge, not re-read, G_eff,cc = G(1 + 2 beta^2)):
  dc'' + (2 + H'/H - beta phi') dc' = 1.5 [ (1 + 2 beta^2) Om_c dc + Om_b db ]
  db'' + (2 + H'/H) db'               = 1.5 [ Om_c dc + Om_b db ]
  matter-era initial conditions at z = 1100 (d ∝ a), same initial amplitude as the LCDM reference (same A_s: the field is frozen before z = 1100).
S8 = S8_LCDM * [D_m(0)/D_m^LCDM(0)] * sqrt(Om_model/Om_LCDM); D_m = (Oc dc + Ob db)/Om.
Energy flow: Q_c = -beta phi' rho_c; -beta phi' > 0 means DE -> DM (DM mass grows), < 0 means DM -> DE.

Labels: DERIVED = linear theory on the rail's own background (same equations as the board's coupled2 rail).
        CONDITIONAL on (i) the rail's z = 1100 frozen start (no phi-MDE before recombination), (ii) linear sigma8 (no nonlinear/
        baryonic correction to the ratio), (iii) CMB normalisation carried by S8_LCDM (today's Omega_c held at the board value,
        so early omega_c is NOT re-fitted to the CMB peaks; the 'cmb_anchored' variant re-shoots with early omega_c fixed instead).
"""
import os, sys, math, functools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
WHEELS = os.path.dirname(os.path.abspath(__file__))   # C430 REF2 N10
if WHEELS not in sys.path: sys.path.insert(0, WHEELS)
import coupled as Q          # read-only import: constants h, Oc, Ob, Or, NI
import coupled2 as Q2

S8_DES_Y6 = (0.789, 0.012)   # arXiv:2601.14559 (board registry S8_DESY6)

def _shoot(slope, beta, Oc):
    v, dv, p0 = Q2.SHAPES['exp']; Ob, Or = Q.Ob, Q.Or
    def rhs(N, y):
        p, dp, rc = y; V = V0*v(p, slope); rb, rr = 3*Ob*math.exp(-3*N), 3*Or*math.exp(-4*N)
        H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        return [dp, -(3 + dlnH)*dp - V0*dv(p, slope)/H2 + beta*rc/H2, -3*rc - beta*rc*dp]
    def run(x, dense=False):
        nonlocal V0; V0 = math.exp(x[0])
        return solve_ivp(rhs, (Q.NI, 0.0), [0.0, 0.0, math.exp(x[1])], rtol=1e-10, atol=1e-13, method='LSODA', dense_output=dense)
    V0 = 1.0
    def F(x):
        r = run(x); p, dp, rc = r.y[:, -1]; V = V0*v(p, slope)
        return [math.log((3*Ob + 3*Or + rc + V)/(3 - dp*dp/2)), math.log(rc/(3*Oc))]
    x0 = [math.log(3*(1 - Oc - Ob - Or)), math.log(3*Oc*1101**3)]
    x, info, ier, msg = fsolve(F, x0, full_output=True, xtol=1e-12)
    if max(abs(t) for t in F(x)) > 1e-7: return None
    r = run(x, dense=True); return r.sol, V0, slope, beta

def _growth(bg, Oc):
    sol, V0, slope, beta = bg; Ob, Or = Q.Ob, Q.Or
    def rhs(N, y):
        p, dp, rc = sol(N); V = V0*math.exp(-slope*p); rb, rr = 3*Ob*math.exp(-3*N), 3*Or*math.exp(-4*N)
        H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        Oc_, Ob_ = rc/(3*H2), rb/(3*H2); dc, dcp, db, dbp = y
        return [dcp, -(2 + dlnH - beta*dp)*dcp + 1.5*((1 + 2*beta*beta)*Oc_*dc + Ob_*db),
                dbp, -(2 + dlnH)*dbp + 1.5*(Oc_*dc + Ob_*db)]
    a0 = math.exp(Q.NI); r = solve_ivp(rhs, (Q.NI, 0.0), [a0, a0, a0, a0], rtol=1e-10, atol=1e-14, method='LSODA', dense_output=True)
    dc, _, db, _ = r.y[:, -1]; p, dp, rc = sol(0.0)
    # energy-flow diagnostic: integrated d ln m_c = -beta dphi over 0 < z < 1100, and sign of Q today
    p0 = float(sol(Q.NI)[0]); Om = Oc + Ob
    return dict(Dm=(Oc*dc + Ob*db)/Om, Om=Om, dln_mc=-beta*(float(p) - p0), Q_today_sign=float(np.sign(-beta*dp)), dphi=float(p) - p0)

@functools.lru_cache(maxsize=256)
def _ratio(beta, slope, cmb_anchored=False):
    ref = _growth(_shoot(1e-6, 0.0, Q.Oc), Q.Oc)                # LCDM reference, same h, Om (the board's background)
    bg = _shoot(slope, beta, Q.Oc); g = _growth(bg, Q.Oc)
    if cmb_anchored:   # keep early omega_c (z = 1100) at the LCDM value: today's Oc absorbs the mass drift m(0)/m(1100)
        Oc2 = Q.Oc*math.exp(g['dln_mc']); bg = _shoot(slope, beta, Oc2); g = _growth(bg, Oc2)
    return g['Dm']/ref['Dm'], math.sqrt(g['Om']/ref['Om']), g

def _light(S8):
    p = abs(S8 - S8_DES_Y6[0])/S8_DES_Y6[1]
    return (0 if p <= 2 else 1 if p <= 3 else 2), p

def s8_coupled(beta, slope, Om=0.31, S8_LCDM=0.832, cmb_anchored=False):
    """S8 for coupled quintessence (exp potential, constant beta) on the board's background.
    Om is the reference matter fraction for the sqrt(Om) factor only as a ratio (the background uses coupled.py's Om = %.4f)."""
    rD, rO, g = _ratio(float(beta), float(slope), bool(cmb_anchored))
    S8 = S8_LCDM*rD*rO; light, pull = _light(S8)
    flow = 'DE->DM today (DM mass growing)' if g['Q_today_sign'] > 0 else 'DM->DE today (DM mass falling)' if g['Q_today_sign'] < 0 else 'none'
    flow += '; integrated z=1100->0: ' + ('DM->DE (m_c fell %.1f%%)' % (100*(1-math.exp(g['dln_mc']))) if g['dln_mc'] < 0 else 'DE->DM (m_c rose %.1f%%)' % (100*(math.exp(g['dln_mc'])-1)))
    note = (f"DERIVED/CONDITIONAL: linear growth ratio D/D_LCDM = {rD:.4f}, sqrt(Om) factor {rO:.4f} -> S8 = {S8:.4f}; "
            f"DES Y6 pull {pull:.2f} sigma; dln m_c(1100->0) = {g['dln_mc']:+.4f}; {flow}; "
            f"fifth force 2 beta^2 = {2*beta*beta:.3f}; |beta| = {abs(beta):.3f} vs CMB bound |beta| < ~0.07 (as quoted in 2611.12792) "
            f"{'EXCEEDED' if abs(beta) > 0.073 else 'ok'}; conditional on rail's frozen field before z=1100 and {'CMB-anchored early omega_c' if cmb_anchored else 'Omega_c(today) held fixed'}.")
    return dict(S8=S8, light_S8_DES=light, pull_DES=pull, growth_ratio=rD, Om_factor=rO, dln_mc=g['dln_mc'], label='DERIVED/CONDITIONAL', note=note)

def test():
    # teeth: beta = 0, slope -> 0 must return S8_LCDM exactly
    t0 = s8_coupled(0.0, 1e-6); assert abs(t0['S8'] - 0.832) < 1e-6, t0
    out = {}
    for b, s, tag in [(-0.2, 1.5, 'NATURAL'), (-0.02, 1.15, 'best DESI-2sig floor'), (0.0, 1.5, 'uncoupled same slope'), (-0.066, 1.2, 'rail default'), (0.2, 1.5, 'beta sign flipped')]:
        r = s8_coupled(b, s); ra = s8_coupled(b, s, cmb_anchored=True); w = Q2.project('exp', s, b, False)
        out[tag] = (r, ra, w)
        print(f"{tag:22s} beta {b:+.3f} slope {s:.2f}  (w0,wa)=({w['w0e']:+.3f},{w['wae']:+.3f})  S8 = {r['S8']:.4f} light {r['light_S8_DES']} "
              f"(pull {r['pull_DES']:.2f})  | CMB-anchored S8 = {ra['S8']:.4f} light {ra['light_S8_DES']}  dln_mc {r['dln_mc']:+.4f}")
    print(out['NATURAL'][0]['note'])
    return out

if __name__ == '__main__': test()

@functools.lru_cache(maxsize=256)
def u85(coupled_beta=0.0, dd_slope_used=1.2, coupled_on=0.0):
    """C430 U85 (TIERFIX, REF2 N2): rail off -> light IN by construction (U48 carries S8); rail on -> the coupled background always (continuous at beta -> 0) x U48 condensation factor vs DES Y6; CMB bound |beta| < 0.073."""
    b = float(coupled_beta or 0.0)
    if not coupled_on: return dict(S8_coupled=0.8269, light_S8_coupled=0.0, light_beta_CMB=0.0)
    r = s8_coupled(b if b else 1e-9, float(dd_slope_used or 1.2), cmb_anchored=True); S = float(r['S8'])*0.8269/0.832; pull = (S - 0.789)/0.012
    lS = 0.0 if abs(pull) <= 2 else (1.0 if abs(pull) <= 3 else 2.0)
    lB = 0.0 if abs(b) <= 0.073 else (1.0 if abs(b) <= 0.1 else 2.0)
    return dict(S8_coupled=S, light_S8_coupled=lS, light_beta_CMB=lB)
