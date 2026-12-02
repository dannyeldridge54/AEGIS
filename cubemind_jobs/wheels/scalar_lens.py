"""C194 (lock PREREG_C194): the rolling dark energy seen through quantum-precision observables - clocks (alpha-dot), MICROSCOPE (EP), CMB birefringence."""
import math, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ALPHA = 1/137.035999; H0_YR = 67.4/3.0857e19*3.156e7   # H0 in 1/yr
def displacement(w0, wa, OL=0.6847, N=4000):
    a = np.exp(np.linspace(math.log(1/1091), 0, N)); w = w0 + wa*(1 - a)
    rho_de = np.exp(3*np.cumsum(np.r_[0, -(1 + w[1:])*np.diff(np.log(a))])); rho_de = rho_de/rho_de[-1]*OL   # DE density relative to today's critical density
    Om = 1 - OL; rho_m = Om*a**-3 + 9e-5*a**-4; Ophi = rho_de/(rho_de + rho_m)
    opw = 1 + w; phantom = bool(np.any(opw < 0)); rate = np.sqrt(3*np.abs(opw)*Ophi)
    dphi = float(np.trapezoid(rate, np.log(a))); phidot = math.sqrt(3*abs(1 + w0)*OL)*H0_YR
    dnp = float(np.trapezoid(np.where(opw >= 0, rate, 0.0), np.log(a)))   # C199: the part a single canonical scalar can actually do
    return dict(dphi=dphi, phidot_per_yr=phidot, phantom=phantom, dphi_nonphantom=dnp)
def control():
    a = displacement(-1.0, 0.0)
    # constant w with Omega_phi held fixed: compare the integrand form directly
    x = math.sqrt(3*0.1*0.7)*math.log(1091); N = 4000; la = np.linspace(math.log(1/1091), 0, N); y = float(np.trapezoid(np.full(N, math.sqrt(3*0.1*0.7)), la))
    return dict(ok=a['dphi'] == 0 and a['phidot_per_yr'] == 0 and abs(y/x - 1) < 0.01)
def u63(w0_thread, wa_thread, coupled_dphi=0.0):
    R = __import__('regcache').load(); d = displacement(float(w0_thread), float(wa_thread), R['Omega_L'][0])
    if coupled_dphi and coupled_dphi > 0: d = dict(d, dphi=float(coupled_dphi), dphi_nonphantom=float(coupled_dphi), phantom=False)   # C364: a canonical coupled field is never phantom; its own excursion
    ad, sad = R['alpha_dot_over_alpha'][0], R['alpha_dot_over_alpha'][1]; eta = R['EP_eta_microscope']
    zmax_clock = (abs(ad) + 2*sad)/d['phidot_per_yr'] if d['phidot_per_yr'] > 0 else float('inf')
    zmax_ep = math.sqrt(2*eta[1]/1e-3)
    rolling = d['dphi'] > 0 or d['phidot_per_yr'] > 0
    if not rolling:   # C199 (referee R2): a cosmological constant has no scalar to test - nothing to bound, nothing to twist
        return dict(dphi_MP=0.0, phidot_per_yr=0.0, phantom=0.0, zeta_max_clock=float('inf'), zeta_max_EP=zmax_ep, c_birefringence=float('inf'), dphi_nonphantom_MP=0.0,
                    c_birefringence_nonphantom=float('inf'), dilaton_verdict=0.0, light_scalar_axion=0.0, light_scalar_dark_energy=0.0)
    dil = 0.0 if (zmax_clock >= 1 and zmax_ep >= 1) else (1.0 if min(zmax_clock, zmax_ep) >= 0.1 else 2.0)
    beta = math.radians(R['beta_birefringence_deg'][0]); c_need = 2*beta/(ALPHA/(2*math.pi)*d['dphi']) if d['dphi'] > 0 else float('inf')
    c_np = 2*beta/(ALPHA/(2*math.pi)*d['dphi_nonphantom']) if d['dphi_nonphantom'] > 0 else float('inf')
    ax = 0.0 if 0.1 <= c_need <= 100 else (1.0 if 0.01 <= c_need <= 1000 else 2.0)
    if d['phantom'] and ax == 0.0: ax = 1.0   # C199 (referee R2): most of the roll is phantom - EDGE until a two-field / coupled model is on the board
    # C194 D1: the two couplings are alternatives - the dark energy is one or the other. The board scores the better one (light_scalar_dark_energy);
    # the dilaton verdict is kept as a reported number (dilaton_verdict), not a second wall.
    return dict(dphi_MP=d['dphi'], phidot_per_yr=d['phidot_per_yr'], phantom=1.0 if d['phantom'] else 0.0, zeta_max_clock=zmax_clock, zeta_max_EP=zmax_ep, c_birefringence=c_need, dphi_nonphantom_MP=d['dphi_nonphantom'], c_birefringence_nonphantom=c_np,
                dilaton_verdict=dil, light_scalar_axion=ax, light_scalar_dark_energy=min(dil, ax))
if __name__ == '__main__':
    print('control', control())
    for w0, wa in ((-1.0, 0.0), (-0.85, -0.55), (-0.75, -0.86), (-0.8, -0.7)): print((w0, wa), {k: (round(v, 5) if isinstance(v, float) else v) for k, v in u63(w0, wa).items()})
