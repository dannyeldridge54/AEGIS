"""C296 (G37, real error bars): affine-invariant MCMC (emcee) over the lead's centre dials (W0, g_s, p, dark_mismatch, thread_amp, mp_scale; knobs held) with L = exp(-Phi/2) (Phi = the sieve objective:
pulls^2 + bound softplus + discrete residuals), flat priors on each dial's box in its natural (lin/log) coordinate. Not predictive (no new data):
it replaces the Laplace/Fisher approximation for the error bars. python c296_mcmc.py [steps] -> cloud_runs/C296_mcmc.json"""
import os, sys, json, time
import numpy as np, emcee
os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO, fit as FT
cand = 'quiver_onehost_lbu'; C = CO.Core(); st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
P = FT.Problem(C, cand, st); CENTRE = ('W0', 'g_s', 'p', 'dark_mismatch', 'thread_amp', 'mp_scale')   # the centre's continuous dials; knobs held at the record (each knob's own window is in CONTAINERS)
P.keys = [k for k in P.keys if st.get(k) is not None and k in CENTRE]; P.fixed = {k: v for k, v in st.items() if k not in P.keys}
P.box = {k: P.box[k] for k in P.keys}; P.lin = {k: P.lin[k] for k in P.keys}
u0 = P.to_u(st); ev0 = P.eval(u0); phi0 = FT.phi(ev0); score0 = ev0['score']
DER = ('Vol', 'm32', 'M_s', 'infl_ns', 'r_infl', 'T_rh', 'sum_mnu_eV', 'm_h')
keep = []
def lnp(u):
    if np.any(u < 0) or np.any(u > 1): return -np.inf
    e = P.eval(u)
    return -0.5*FT.phi(e) - 25.0*max(0, e['score'] - score0)   # a light flipping worse costs heavily but stays finite (walkers can always move back)
steps = int(sys.argv[1]) if len(sys.argv) > 1 else 400; nw = max(2*len(P.keys) + 2, 16); t = time.time()
rng = np.random.default_rng(296); p0 = np.clip(u0 + 1e-3*rng.standard_normal((nw, len(u0))), 1e-6, 1 - 1e-6)
S = emcee.EnsembleSampler(nw, len(u0), lnp); S.run_mcmc(p0, steps, progress=False)
ch = S.get_chain(discard=steps//3, flat=True); acc = float(np.mean(S.acceptance_fraction))
try: tau = S.get_autocorr_time(discard=steps//3, quiet=True).tolist()
except Exception: tau = None
def nat(k, x): a, b = P._f(k, P.box[k][0]), P._f(k, P.box[k][1]); y = a + x*(b - a); return y if P.lin[k] else float(np.exp(y))
marg = {}
for j, k in enumerate(P.keys):
    v = np.array([nat(k, x) for x in ch[:, j]]); q = np.percentile(v, [16, 50, 84]); marg[k] = dict(best=st[k], p16=q[0], p50=q[1], p84=q[2])
der = {k: [] for k in DER}
for u in ch[rng.choice(len(ch), min(150, len(ch)), replace=False)]:
    vals = C.evaluate(cand, P.to_state(u))['values']
    for k in DER:
        if isinstance(vals.get(k), (int, float)): der[k].append(float(vals[k]))
derived = {k: dict(p16=float(np.percentile(v, 16)), p50=float(np.percentile(v, 50)), p84=float(np.percentile(v, 84))) for k, v in der.items() if v}
out = dict(candidate=cand, dials=len(P.keys), walkers=nw, steps=steps, samples=len(ch), acceptance=acc, autocorr=tau, phi_record=phi0, score_record=score0,
           marginals=marg, derived=derived, seconds=round(time.time() - t), evals=P.nevals,
           note='flat priors on each box; samples stay on the record score; tau longer than steps/50 means the chains are short and the intervals are indicative')
json.dump(out, open('cloud_runs/C296_mcmc.json', 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k not in ('marginals',)}, indent=1, default=float)[:3000])
