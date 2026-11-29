"""D2609 (PREREG_D2609_ALTERNATING_PUSH) — D2605 engine with a sign-alternating push."""
"""D2605 (PREREG_D2605_FLIPFLOP_ENGINE)."""
import json, math, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
XI = 12*8.89274510040/(4*(2*math.pi)**3); C = 1.62
def V0(x): return -(3*XI/4)/x**3 + C/x**(10/3)
def _uplift(p):
    from scipy.optimize import brentq as _bq
    dV0 = lambda x: (9*XI/4)/x**4 - (10/3)*C/x**(13/3)
    g = lambda x: V0(x) + x*dV0(x)/p
    x0 = minimize_scalar(V0, bounds=(10, 1e6), method='bounded', options={'xatol': 1e-8}).x
    xs = [x0*1.0001*1.01**i for i in range(3000)]
    for a, b in zip(xs, xs[1:]):
        if g(a)*g(b) < 0: xu = _bq(g, a, b, xtol=1e-10); break
    return xu, xu**(p + 1)*dV0(xu)/p
xm, U = _uplift(2.0)
def Vs(x): return V0(x) + U/x**2
pm = math.sqrt(2/3)*math.log(xm); X = lambda f: math.exp(f/math.sqrt(2/3)); h = 1e-4
m2s = (Vs(X(pm + h)) - 2*Vs(X(pm)) + Vs(X(pm - h)))/h**2
def dVs(f): return (Vs(X(f + 1e-6)) - Vs(X(f - 1e-6)))/2e-6
_xs = np.logspace(math.log10(xm*1.001), math.log10(xm*1e4), 20000); XB = float(_xs[int(np.argmax([Vs(x) for x in _xs]))]); PB = math.sqrt(2/3)*math.log(XB)
d01 = json.load(open('field_tests/results/d2601_modulus_fraction.json'))['rows']
pts = sorted((float(k.split('log_m32=')[1]), v['survive']['log_rmax']) for k, v in d01.items() if k.startswith('Z=1.0,') and isinstance(v['survive'], dict))
def rmax(m32): return 10**float(np.interp(math.log10(m32), [q[0] for q in pts], [q[1] for q in pts]))
def run(m32, delta, beta=1.5, k=1.0, keep=False, p0=2.0, dN=1.0):
    mu = 0.348*m32/math.sqrt(1.11e4)/4.96e12; pinf = pm + math.sqrt(2/3)*delta
    def s(N): return 0.0 if N < 0 else (N*N/(2*k) if N <= k else N - k/2)
    def pp(N): return (p0 if ((N + 5) % dN) < dN/2 else -p0) if N <= k else 0.0
    def w(N): return -1.0 if N < 0 else -1.0 + min(1.0, N/k)
    def parts(N, f, fp):
        ri = 3*math.exp(-3*s(N))*(xm/X(f))**pp(N); e = math.exp(min(beta*(f - pinf)**2, 700)); V2 = mu*mu*Vs(X(f))/m2s
        H2 = (ri*e + V2)/(3 - fp*fp/2); return ri, e, V2, H2
    def rhs(N, y):
        f, fp = y; ri, e, V2, H2 = parts(N, f, fp)
        rho = 3*H2; K = fp*fp*H2/2; eps = 1.5*((1 + w(N))*ri*e + 2*K)/rho
        Vf = ri*e*(2*beta*(f - pinf) - pp(N)*math.sqrt(1.5)) + mu*mu*dVs(f)/m2s
        return [fp, -(3 - eps)*fp - Vf/H2]
    def stop(N, y): ri, e, V2, H2 = parts(N, y[0], y[1]); return math.sqrt(H2) - mu/100
    stop.terminal = True; stop.direction = -1
    sol = solve_ivp(rhs, [-5, 200], [pinf, 0.0], method='Radau', rtol=1e-9, atol=1e-12, max_step=2e-3, events=stop, dense_output=False)
    N, F, FP = sol.t, sol.y[0], sol.y[1]
    rows = [parts(n, f, fp) for n, f, fp in zip(N, F, FP)]
    H2 = np.array([r[3] for r in rows]); ri = np.array([r[0] for r in rows]); e = np.array([r[1] for r in rows]); V2 = np.array([r[2] for r in rows])
    K = FP**2*H2/2; rho = 3*H2; rphi = K + V2; Ebond = ri*(e - 1)
    held = bool(F.max() < PB) and abs(F[-1] - pm)/math.sqrt(2/3) < 0.01
    r_end = rphi[-1]/rho[-1]; G2 = r_end <= rmax(m32)
    Hh = np.sqrt(H2); late = N > N[0] + 0.8*(N[-1] - N[0]); dphi = F[late] - pm; zc = np.sum(np.diff(np.sign(dphi)) != 0)
    span = N[late][-1] - N[late][0]; meas = zc/2/span*2*math.pi if span > 0 else float('nan')   # angular freq per e-fold
    pred = float(np.mean(mu/Hh[late])); G3 = abs(meas/pred - 1) < 0.1 if pred > 0 and zc > 4 else False
    win = (Hh <= 3*mu) & (Hh >= mu/3)
    corr = float(np.corrcoef(np.gradient(rphi[win], N[win]), np.gradient(Ebond[win], N[win]))[0, 1]) if win.sum() > 10 else float('nan')
    pres = (w(0)*0) # placeholder
    p = np.array([w(n) for n in N])*ri*e + K - V2
    led = np.abs(np.gradient(rho, N) + 3*(rho + p))/rho
    out = dict(m32=m32, mu=mu, delta=delta, k=k, beta=beta, status=int(sol.status), N_end=float(N[-1]), held=held, x_end_over_xmin=float(X(F[-1])/xm), max_x_over_barrier=float(X(F.max())/XB),
               r_end=float(r_end), r_max=rmax(m32), G2=bool(G2), freq_measured=float(meas), freq_pred=pred, zero_crossings=int(zc), G3=bool(G3), mirror_corr=corr,
               ledger_max=float(led.max()), ledger_median=float(np.median(led)))
    if keep:
        idx = np.linspace(0, len(N) - 1, 6000).astype(int)
        out['trace'] = dict(N=N[idx].tolist(), dphi=(F[idx] - pm).tolist(), rho_phi_frac=(rphi[idx]/rho[idx]).tolist(), bond_frac=(Ebond[idx]/rho[idx]).tolist(), H_over_mvol=(Hh[idx]/mu).tolist())
    return out

import hashlib
res = []
for m32 in (5e12, 8.5e13, 1.41e15):
    for p0 in (2.0, 4/3):
        for dN in (0.5, 1.0):
            for beta in (0.0, 1.5):
                r = run(m32, 0.0, beta=beta, k=1.0, p0=p0, dN=dN); r.update(p0=p0, dN=dN, category='hold/flip-section')
                r['hash'] = hashlib.sha256(json.dumps({k: v for k, v in r.items()}, sort_keys=True, default=float).encode()).hexdigest()[:12]
                res.append(r); print({kk: (round(v, 6) if isinstance(v, float) else v) for kk, v in r.items() if kk not in ('trace', 'freq_measured', 'freq_pred', 'zero_crossings', 'G3')}, flush=True)
                json.dump(res, open('field_tests/results/d2609_alternating_push.json', 'w'), indent=1, default=float)
ok = {}
for r in res: ok.setdefault((r['p0'], r['dN'], r['beta']), []).append(r['held'] and r['G2'])
full = [k for k, v in ok.items() if len(v) == 3 and all(v)]
verdict = 'FLIP-HOLDS' if any(k[0] == 2.0 for k in full) else ('FLIP-PARTIAL' if any(any(v) for v in ok.values()) else 'FLIP-FAILS')
json.dump(dict(runs=res, holds_all_masses=full, verdict=verdict), open('field_tests/results/d2609_alternating_push.json', 'w'), indent=1, default=float)
print('holds at all masses:', full, verdict)
