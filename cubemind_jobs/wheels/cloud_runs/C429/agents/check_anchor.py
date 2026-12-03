import sys, math, numpy as np
sys.path.insert(0, '/tmp/claude-0/agentDE'); import de_string as D
from scipy.optimize import brentq, minimize
# anchor rho_c a^3 at z=1100 to the CMB value (omega_c=0.12, h=0.688 held), shoot V0 for H0=1 only
for lam, beta in ((1.5, -0.2), (2/math.sqrt(3), -0.1), (2/math.sqrt(3), -0.066), (1.5, 0.0)):
    NI = -math.log(1101.0); rci = 3*D.Oc*1101**3
    def g(x):
        s = D._integrate(lam, beta, math.exp(x), rci, NI); return math.log(D._Hof(lam, math.exp(x), s.y[:, -1], 0.0))
    x = brentq(g, math.log(1e-4), math.log(6)); V0 = math.exp(x); s = D._integrate(lam, beta, V0, rci, NI)
    Hm = D._Hof(lam, V0, s.y, s.t); z = np.expm1(-s.t); Oc0 = s.y[2, -1]/3
    f = lambda q: float(np.sum((np.sqrt(D.Or*(1+z)**4 + q[2]*(1+z)**3 + (1-q[2]-D.Or)*(1+z)**(3*(1+q[0]+q[1]))*np.exp(-3*q[1]*z/(1+z)))/Hm - 1)**2))
    r = minimize(f, [-0.9, -0.3, D.Om], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-15, maxfev=4000))
    print(lam, beta, 'Omega_c0 today', round(Oc0, 4), 'vs CMB-scaled', round(D.Oc, 4), 'ratio', round(Oc0/D.Oc, 3), '| CPL(w0,wa,Om free)', np.round(r.x, 3), 'rms', math.sqrt(r.fun/len(z)), D.desi(r.x[0], r.x[1]))
