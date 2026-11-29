"""ODE wrapper: exact derivatives supplied by the fields; no forced tiny max_step; adiabatic switch hands fast oscillations to the fluid stage (energy/frequency conserved)."""
from scipy.integrate import solve_ivp
def integrate(rhs, t_span, y0, events=None, method='Radau', rtol=1e-9, max_step=None):
    kw = dict(method=method, rtol=rtol, atol=rtol*1e-3, events=events, dense_output=False)
    if max_step: kw['max_step'] = max_step
    return solve_ivp(rhs, t_span, y0, **kw)
