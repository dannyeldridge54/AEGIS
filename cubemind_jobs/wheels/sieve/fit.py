"""THE SIEVE - fit layer (SIEVE_DESIGN module 4; definitions and thresholds locked in PREREG C281).
All free dials at once: box-scaled natural coordinates (log when the box spans >= 20x), residual vector from sieve.core (pulls, softplus bound
penalties, discrete fallbacks; conditions held), central-difference Jacobian, Levenberg-Marquardt (mu0 1e-3, <= 50 iterations), then Fisher:
eigen spectrum, stiff / solid / flat, effective count, chi2/dof over pulls with its p-value, expected EDGE count, centre-only (Schur) sigmas.
Never backward: the result is kept only if the light score does not get worse AND the objective drops; otherwise the island of record stays."""
import os, sys, json, math, time
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from sieve import core as CO
import lungs as LG, wheel as WH

MASTERS = ('W0', 'g_s', 'p', 'dark_mismatch', 'lamHD', 'theta2_D', 'thread_amp', 'mp_scale')

class Problem:
    def __init__(self, core, cand, state):
        self.C, self.cand = core, cand; self.state0 = dict(state)
        B = LG.boxes(cand); fz = LG.frozen(cand)
        self.keys = [k for k in sorted(state) if k in B and k not in fz and B[k][0] < B[k][1]]
        self.fixed = {k: v for k, v in state.items() if k not in self.keys}
        self.box = {k: B[k] for k in self.keys}; self.lin = {k: LG.is_lin(k, B[k]) for k in self.keys}
        self.nevals = 0; self.cache = {}
    # natural coordinates scaled to the box: u in [0, 1]
    def _f(self, k, v): return v if self.lin[k] else math.log(max(v, 1e-300))
    def to_u(self, st):
        return np.array([(self._f(k, st[k]) - self._f(k, self.box[k][0]))/(self._f(k, self.box[k][1]) - self._f(k, self.box[k][0])) for k in self.keys])
    def to_state(self, u):
        st = dict(self.fixed)
        for k, x in zip(self.keys, u):
            a, b = self._f(k, self.box[k][0]), self._f(k, self.box[k][1]); y = a + float(np.clip(x, 0, 1))*(b - a)
            st[k] = y if self.lin[k] else math.exp(y)
        return st
    def eval(self, u):
        key = tuple(np.round(u, 12))
        if key in self.cache: return self.cache[key]
        e = self.C.evaluate(self.cand, self.to_state(u)); self.nevals += 1
        keep = set(e['scored'])   # na removed, dedupe = worst of a group, alternatives = best of a group (same as the score of record)
        r, names, cond = [], [], {}
        for k in sorted(keep):
            if k.startswith('CRASH'): r.append(1e3); names.append(k); continue
            x = e['residuals'].get(k)
            if x is None: continue
            if x['kind'] == 'condition': cond[k] = x['margin']; continue
            r.append(x['residual']); names.append(k)
        out = dict(r=np.array(r, float), names=names, cond=cond, score=e['score'], lights=e['scored'], kinds={k: e['residuals'][k]['kind'] for k in names if k in e['residuals']})
        self.cache[key] = out; return out

def phi(ev): return float(np.sum(ev['r']**2))

def cond_ok(ev, ev0):
    """C281 hard conditions, read as: no condition that held at the start may fail, and none that failed may get worse (deviation note C281-D1)"""
    for k, m in ev['cond'].items():
        m0 = ev0['cond'].get(k)
        if m is None or m0 is None: continue
        if m0 <= 0 < m: return False
        if m0 > 0 and m > m0 + 1e-12: return False
    return True

def jacobian(P, u, ev, h=1e-3):
    J = np.zeros((len(ev['r']), len(u))); idx = {n: i for i, n in enumerate(ev['names'])}
    for j in range(len(u)):
        up, dn = u.copy(), u.copy(); up[j] = min(1.0, u[j] + h); dn[j] = max(0.0, u[j] - h); w = up[j] - dn[j]
        if w <= 0: continue
        a, b = P.eval(up), P.eval(dn)
        ra = np.array([a['r'][a['names'].index(n)] if n in a['names'] else ev['r'][i] for i, n in enumerate(ev['names'])])
        rb = np.array([b['r'][b['names'].index(n)] if n in b['names'] else ev['r'][i] for i, n in enumerate(ev['names'])])
        J[:, j] = (ra - rb)/w
    return J

def lm(P, u0, mu0=1e-3, iters=50, log=print):
    u = u0.copy(); ev0 = P.eval(u); ev = ev0; f = phi(ev); mu = mu0; hist = [dict(it=0, phi=f, score=ev['score'], evals=P.nevals)]
    J = jacobian(P, u, ev)
    for it in range(1, iters + 1):
        g = J.T @ ev['r']; A = J.T @ J; D = np.diag(np.maximum(np.diag(A), 1e-12))
        try: step = -np.linalg.solve(A + mu*D, g)
        except np.linalg.LinAlgError: mu *= 10; continue
        un = np.clip(u + step, 0, 1); evn = P.eval(un); fn = phi(evn)
        if fn < f and evn['score'] <= ev['score'] and cond_ok(evn, ev0) and evn['names'] == ev['names']:
            u, ev, f = un, evn, fn; mu = max(mu/3, 1e-9); J = jacobian(P, u, ev)
            hist.append(dict(it=it, phi=f, score=ev['score'], mu=mu, evals=P.nevals)); log(f'  LM {it}: phi {f:.4g} score {ev["score"]} mu {mu:.2g} evals {P.nevals}')
            if np.linalg.norm(step) < 1e-6: break
        else:
            mu *= 5
            if mu > 1e8: break
    return u, ev, J, hist

def fisher(P, u, ev, J):
    """C281: F = J^T J on pulls and bound penalties in box units; both step sizes for the smoothness flag"""
    J2 = jacobian(P, u, ev, h=3e-3)
    nonsmooth = [P.keys[j] for j in range(J.shape[1]) if np.linalg.norm(J[:, j]) > 0 and np.linalg.norm(J[:, j] - J2[:, j]) > 0.1*np.linalg.norm(J[:, j])]
    F = J.T @ J; lam, V = np.linalg.eigh(F); lmax = max(lam.max(), 1e-300)
    sig = np.where(lam > 0, 1/np.sqrt(np.maximum(lam, 1e-300)), np.inf)
    stiff = [i for i, l in enumerate(lam) if l >= 1]; solid = [i for i in stiff if sig[i] <= 0.02]; flat = [i for i, l in enumerate(lam) if l <= 1e-4*lmax or sig[i] > 1]
    top = lambda i: sorted(((abs(V[j, i]), P.keys[j]) for j in range(len(P.keys))), reverse=True)[:3]
    pulls = [x for n, x in zip(ev['names'], ev['r']) if ev['kinds'].get(n) == 'pull']
    from scipy.stats import chi2 as _c2
    dof = max(len(pulls) - len(stiff), 1); c2 = float(np.sum(np.square(pulls)))
    cn = np.linalg.norm(J, axis=0); dead = [P.keys[j] for j in range(J.shape[1]) if cn[j] <= 1e-9*max(cn.max(), 1e-300)]
    Fi = np.linalg.pinv(F); schur = {k: (float('inf') if k in dead or Fi[j, j] <= 0 else float(math.sqrt(Fi[j, j]))) for j, k in enumerate(P.keys) if k in MASTERS}   # dead or null directions are undetermined (inf), not 0
    return dict(eig=[float(x) for x in lam], stiff=[dict(lam=float(lam[i]), sigma=float(sig[i]), dials=[(k, round(a, 3)) for a, k in top(i)]) for i in stiff],
                solid=[dict(lam=float(lam[i]), sigma=float(sig[i]), dials=[(k, round(a, 3)) for a, k in top(i)]) for i in solid],
                flat=len(flat), n_eff=len(stiff), chi2_pulls=c2, n_pulls=len(pulls), dof=dof, chi2_dof=c2/dof, p_value=float(_c2.sf(c2, dof)),
                edge_expected=0.0428*len(pulls), dead=dead, nonsmooth=nonsmooth, centre_only_sigma=schur)

def run(cand, core=None, log=print):
    core = core or CO.Core(); t0 = time.time()
    fn = os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json')
    st = json.load(open(fn)).get('state') or {}
    P = Problem(core, cand, st); u0 = P.to_u(st); ev0 = P.eval(u0)
    log(f'sieve.fit {cand}: {len(P.keys)} free dials, {len(ev0["r"])} residuals, start phi {phi(ev0):.4g} score {ev0["score"]}')
    u, ev, J, hist = lm(P, u0, log=log)
    better = phi(ev) < phi(ev0) and ev['score'] <= ev0['score']
    if not better: u, ev = u0, ev0; J = jacobian(P, u, ev)
    FI = fisher(P, u, ev, J)
    out = dict(candidate=cand, seconds=round(time.time() - t0, 1), evals=P.nevals, start=dict(phi=phi(ev0), score=ev0['score']), end=dict(phi=phi(ev), score=ev['score']),
               kept=bool(better), history=hist, fisher=FI, state=P.to_state(u), not_in={k: v for k, v in ev['lights'].items() if v != 'IN'},
               top_residuals=sorted(((float(abs(x)), n) for n, x in zip(ev['names'], ev['r'])), reverse=True)[:12], free=P.keys,
               J=[dict(dial=P.keys[j], light=ev['names'][i], weight=float(J[i, j])) for i in range(J.shape[0]) for j in range(J.shape[1]) if abs(J[i, j]) > 1e-6])   # dial -> light edges (box units)
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'SIEVE_FIT_{cand}.json'), 'w'), indent=1, default=float)
    return out

class ToyP:
    """E21-style positive control for the fitter: 5 parameters, 40 nonlinear residuals generated from known values"""
    def __init__(self):
        rng = np.random.default_rng(7); self.true = np.array([0.31, 0.72, 0.15, 0.58, 0.44]); self.x = np.linspace(0, 1, 40); self.keys = [f't{i}' for i in range(5)]; self.nevals = 0
        self.sig = 0.01; self.data = self.model(self.true)
    def model(self, u): x = self.x; return u[0]*np.exp(-3*u[1]*x) + u[2]*np.sin(4*x + u[3]) + u[4]*x**2
    def eval(self, u):
        self.nevals += 1; r = (self.model(u) - self.data)/self.sig
        return dict(r=r, names=[f'd{i}' for i in range(len(r))], cond={}, score=0, lights={}, kinds={f'd{i}': 'pull' for i in range(len(r))})
def toy_control():
    T = ToyP(); u, ev, J, hist = lm(T, np.array([0.5]*5), log=lambda *a: None)
    err = float(np.max(np.abs(u - T.true))); return dict(PASS=err < 1e-3, max_err=err, evals=T.nevals, iters=len(hist) - 1)

if __name__ == '__main__':
    if sys.argv[1:2] == ['toy']: print(toy_control()); sys.exit()
    import machine_lock as ML
    C = CO.Core()
    with ML.hold('sieve.fit'):
        for c in sys.argv[1:] or ['quiver_onehost_lbu']:
            o = run(c, C)
            print(c, 'kept' if o['kept'] else 'island stays', o['start'], '->', o['end'], f"{o['seconds']} s, {o['evals']} evals")
            F = o['fisher']; print('  n_eff', F['n_eff'], 'chi2/dof', round(F['chi2_dof'], 3), 'p', round(F['p_value'], 3), 'pulls', F['n_pulls'], 'EDGE expected', round(F['edge_expected'], 2), 'dead', F['dead'], 'non-smooth', F['nonsmooth'])
            print('  solid', [s['dials'][0] for s in F['solid']]); print('  centre-only sigma', {k: round(v, 4) for k, v in F['centre_only_sigma'].items()})
            print('  not IN', o['not_in']); print('  top residuals', o['top_residuals'][:6])
