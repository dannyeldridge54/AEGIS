"""Phase 2: fluids in ln a — inflaton decays at H(T_rh), volume oscillation (matter; adiabatic invariant) decays at (Z^2 + 1) m^3/(48 pi M_P^2) into Higgs (SM) and its axion (dark radiation)."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from .. import constants as K
GINF = math.sqrt(math.pi**2*106.75/90)*K.T_RH**2/K.MP/K.H_INF
def run(rho_inf, rho_phi, mu, Z=1.0, on=True):
    Gphi = (Z*Z + 1)*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); Ba = 1/(1 + Z*Z); rp0 = rho_phi if on else 0.0; tot = rho_inf + rho_phi
    def rhs(y, u):
        ri, rp, rr, rd = np.exp(u); H = math.sqrt((ri + rp + rr + rd)/3)
        return [-3 - GINF/H, -3 - Gphi/H, -4 + (GINF*ri + (1 - Ba)*Gphi*rp)/(H*rr), -4 + Ba*Gphi*rp/(H*rd)]
    def done(y, u): ri, rp, rr, rd = np.exp(u); return math.log10((ri + rp)/(rr + rd)) + 12
    done.terminal = True; done.direction = -1
    sol = solve_ivp(rhs, [0, 400], np.log([rho_inf, max(rp0, 1e-25*tot), 1e-25*tot, 1e-25*tot]), method='Radau', rtol=1e-8, atol=1e-10, events=done)
    ri, rp, rr, rd = np.exp(sol.y[:, -1]); y = sol.t[-1]; T = 1e3
    for _ in range(6): T = (30*rr*K.H_INF**2*K.MP**2/(math.pi**2*K.gstar(T)))**0.25
    return dict(rr_a4=float(rr*math.exp(4*y)), rd=float(rd), rr=float(rr), T_end=float(T))
def observables(rho_inf, rho_phi, mu, Z=1.0):
    a = run(rho_inf, rho_phi, mu, Z, True); b = run(rho_inf, rho_phi, mu, Z, False)
    D = max(1.0, (a['rr_a4']/b['rr_a4'])**0.75)
    dN = (43/7)*(a['rd']/a['rr'])*(10.75/K.gstar(a['T_end']))**(1/3) + K.DNEFF_NEG_SPACE*D**(-4/3)
    return dict(D=D, dN=dN, T_end=a['T_end'])
