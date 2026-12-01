"""C322 (R1 build, Danny 14:06): the flavour small parameter from a quiver flat direction.
A D-flat direction Phi of the dP3 quiver, pushed by a tachyonic soft mass and lifted by a superpotential term W = kappa Phi^n / M_s^(n-3):
  V(x = |Phi|^2) = -m^2 x + (n kappa)^2 x^(n-1) / M_s^(2n-6)
minimum: x^(n-2) = m^2 M_s^(2n-6) / ((n-1) (n kappa)^2)  ->  eps = <Phi>/M_s.
n = 4 (the quartic dP3 superpotential terms, arXiv:1002.1790) is the default; kappa is the quartic coupling (the one number left; a disk amplitude).
Toggle in the engine: master rail 'flavour_vev' (1 = knob_eps_up computed from kappa_q instead of fitted).
Teeth: the closed form against a direct numerical minimum, for n = 4 and n = 5."""
import math
from scipy.optimize import minimize_scalar

def eps(m_soft, M_s, kappa=1.0, n=4):
    """closed-form <Phi>/M_s"""
    x = (m_soft**2*M_s**(2*n - 6)/((n - 1)*(n*kappa)**2))**(1.0/(n - 2)); return math.sqrt(x)/M_s

def eps_numeric(m_soft, M_s, kappa=1.0, n=4):
    """same minimum found numerically in units of M_s (no closed form used)"""
    m = m_soft/M_s
    V = lambda ly: -m*m*math.exp(ly) + (n*kappa)**2*math.exp((n - 1)*ly)
    r = minimize_scalar(V, bounds=(-60, 5), method='bounded', options=dict(xatol=1e-12)); return math.sqrt(math.exp(r.x))

def kappa_for(eps_target, m_soft, M_s, n=4):
    """the coupling that would put eps at a target value (to read a measured window as a window on kappa)"""
    return math.sqrt(m_soft**2*M_s**(2*n - 6)/((n - 1)*n*n*(eps_target*M_s)**(2*(n - 2))))

def teeth():
    ok = all(abs(eps(1.64e10, 1.99e15, k, n)/eps_numeric(1.64e10, 1.99e15, k, n) - 1) < 1e-4 for k in (0.05, 0.1, 1.0) for n in (4, 5))
    back = abs(eps(1.64e10, 1.99e15, kappa_for(3.7e-3, 1.64e10, 1.99e15)) - 3.7e-3) < 1e-12
    return ok and back, dict(closed_vs_numeric=ok, inverse=back)

if __name__ == '__main__':
    print('teeth', teeth())
    ms, Ms = 1.6429118404e10, 1.988892365273285e15
    print('kappa window for eps_up 3.18e-3..4.26e-3 (n = 4):', kappa_for(4.26e-3, ms, Ms), kappa_for(3.18e-3, ms, Ms), ' record 3.68e-3 ->', kappa_for(3.6815e-3, ms, Ms))
