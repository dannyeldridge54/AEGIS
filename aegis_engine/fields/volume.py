"""Overall volume: two-term hold (alpha'^3 vs loop, P engine) with the proper Minkowski uplift u/x^p (V = V' = 0 at the new minimum, D2603b). Exact derivatives in phi = sqrt(2/3) ln x."""
import math
from scipy.optimize import brentq
from .. import constants as K
S = math.sqrt(1.5)
def V0(x): return -(3*K.XI/4)/x**3 + K.C_LOOP/x**(10/3)
def dV0(x): return (9*K.XI/4)/x**4 - (10/3)*K.C_LOOP/x**(13/3)
def d2V0(x): return -9*K.XI/x**5 + (130/9)*K.C_LOOP/x**(16/3)
def uplift(p=2.0):
    g = lambda x: V0(x) + x*dV0(x)/p; xa = K.VOL_ADS
    xu = brentq(g, xa*1.0001, xa*50, xtol=1e-10); return xu, xu**(p + 1)*dV0(xu)/p
X_MIN, U = uplift(2.0)
PHI_MIN = math.log(X_MIN)/S
def x_of(phi): return math.exp(S*phi)
def V(phi):  x = x_of(phi); return V0(x) + U/x**2
def dV(phi): x = x_of(phi); return S*x*(dV0(x) - 2*U/x**3)
def d2V(phi):
    x = x_of(phi); return S*S*x*(dV0(x) - 2*U/x**3) + S*S*x*x*(d2V0(x) + 6*U/x**4)
M2 = d2V(PHI_MIN)                                     # curvature at the minimum (the unit for mu)
def barrier():
    lo, hi = PHI_MIN + 1e-6, PHI_MIN + 10
    a, b = lo, hi
    for _ in range(200):
        m1, m2 = a + (b - a)/3, b - (b - a)/3
        if V(m1) < V(m2): a = m1
        else: b = m2
    return (a + b)/2
PHI_BARRIER = barrier()
