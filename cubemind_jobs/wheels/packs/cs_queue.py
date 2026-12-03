"""Computer-science demo pack (C447): M/M/1 queue. Utilisation rho = lambda/mu, mean time in system W = 1/(mu - lambda). Textbook; numbers ILLUSTRATIVE.
Lights: stable (rho < 0.9), latency (W <= SLA), cost (mu within a capacity budget). Planted failure: service rate 85/s against 80/s arrivals -> latency fails; the fold should ask mu up ~x1.06+."""
def stable(lam, mu): r = lam/mu; return dict(rho=r, light_stable=0.0 if r < 0.9 else (1.0 if r < 1.0 else 2.0))
def latency(lam, mu, SLA):
    W = 1.0/(mu - lam) if mu > lam else float('inf'); return dict(W=W, light_latency=0.0 if W <= SLA else (1.0 if W <= 1.5*SLA else 2.0))
def cost(mu, mu_budget): return dict(capacity_used=mu/mu_budget, light_cost=0.0 if mu <= mu_budget else (1.0 if mu <= 1.1*mu_budget else 2.0))
UNITS = [('Q1', ['lam', 'mu'], ['rho', 'light_stable'], stable),
         ('Q2', ['lam', 'mu', 'SLA'], ['W', 'light_latency'], latency),
         ('Q3', ['mu', 'mu_budget'], ['capacity_used', 'light_cost'], cost)]
def DIALS(key):
    lam, mu = key
    return dict(lam=lam, mu=mu, SLA=0.1, mu_budget=200.0)
ROLES = {'lam': 'DATA', 'SLA': 'DATA', 'mu_budget': 'DATA', 'mu': 'DIAL'}
EPOCHS = {'Q1': 1.0, 'Q2': 1.0, 'Q3': 1.0}
SECTORS = {'Q1': 'VACUUM', 'Q2': 'VISIBLE', 'Q3': 'DARK'}
LEAD = (80.0, 85.0)
VACUA = [(78.0, 85.0), (82.0, 85.0), (80.0, 84.0), (80.0, 86.0)]
