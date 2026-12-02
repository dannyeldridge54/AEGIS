"""C378 (PREREG_C378_FLUX_BY_CONSTRUCTION): flux vacua built backwards. Choose the point first (all moduli turning together: Re z = theta, Im z = s*tip; tau* = i/g_s),
write the vacuum conditions as LINEAR equations in the integer fluxes x = (f, h), find small integer x with A x ~ 0 by lattice reduction (fpylll LLL on [I | lam A^T]),
then polish each candidate with the C375 Newton solver (instantons on) and run the C375 acceptance + twin checks. Live progress: cloud_runs/C378_progress.json."""
import json, time, warnings, os, sys, itertools, numpy as np
from multiprocessing import Pool
warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluxmm as FM
from fpylll import IntegerMatrix, LLL

GS_T = 0.121; LAMS = (10, 30, 100, 300, 1000, 3000); THETAS = (0.0, 0.25, 0.5, 0.75); SS = (1.0, 1.5, 2.0); CONE = 0.5; PROG = 'cloud_runs/C378_progress.json'

def system(m, z, tau):
    """real (2n+2, 2L) matrix A with A x = 0  <=>  D_a W = 0 (a = 1..n) and the ISD / D_tau condition, at the fixed point (z, tau); x = (f, h)"""
    Pi, dPi = m.parts(z[None]); SP = m._S(Pi)[0]; SdP = m._S(dPi)[0]
    em = 1j*np.vdot(Pi[0], SP); Ka = -(1j*(SdP @ np.conj(Pi[0])))/em
    V = SdP + Ka[:, None]*SP[None]                                        # D_a W = G.V_a,  G = f - tau h
    rows = [np.concatenate([v, -tau*v]) for v in V] + [np.concatenate([SP, -np.conj(tau)*SP])]
    Ac = np.array(rows); Ac /= np.linalg.norm(Ac, axis=1, keepdims=True); return np.vstack([Ac.real, Ac.imag])

def short_vectors(A, lam):
    """LLL on the embedding [I | round(lam A^T)]: rows are integer x with lam*|A x| small; returns the reduced x's (shortest first)"""
    L2 = A.shape[1]; Bm = np.hstack([np.eye(L2, dtype=np.int64), np.rint(lam*A.T).astype(np.int64)])
    M = IntegerMatrix.from_matrix(Bm.tolist()); LLL.reduction(M); R = np.array([[M[i, j] for j in range(M.ncols)] for i in range(M.nrows)], float)
    X = R[:, :L2]; X = X[np.abs(X).sum(1) > 0]; return X[np.argsort(np.linalg.norm(R, axis=1)[np.abs(R[:, :L2]).sum(1) > 0])]

def candidates(m, A, lams=LAMS, pairs=24):
    L = A.shape[1]//2; out = []
    for lam in lams:
        X = short_vectors(A, lam); out += list(X)
        out += [X[i] + s*X[j] for i, j in itertools.combinations(range(min(pairs, len(X))), 2) for s in (1, -1)]
    X = np.unique(np.array(out), axis=0); f, h = X[:, :L], X[:, L:]; tp = np.einsum('ij,ij->i', h, m._S(f))
    k = (tp >= 1) & (tp <= 88) & (np.abs(h).sum(1) > 0); return f[k], h[k], tp[k]

def accept(m, PCP, H, f, h, tp, z, tau, W0, res, em):
    out, rej = [], dict(not_converged=0, metric=0, outside_cone=0, instantons_uncontrolled=0, gs=0)
    for i in range(len(f)):
        if not (res[i] < 1e-8 and np.isfinite(res[i])): rej['not_converged'] += 1; continue
        if em[i] <= 0 or tau[i].imag <= 0: rej['metric'] += 1; continue
        cone = float((H @ z[i].imag).min()) if H is not None else 1.0
        if cone < CONE: rej['outside_cone'] += 1; continue
        if hasattr(m, 'inst_size') and m.inst_size(z[i:i+1])[0] > 0.1: rej['instantons_uncontrolled'] += 1; continue
        gs = 1/tau[i].imag
        if not (0 < gs < 1): rej['gs'] += 1; continue
        twin = None
        if PCP is not None:
            f2, h2, z2, t2 = FM.cp_partner_mm(m, PCP, f[i], h[i], z[i], tau[i]); D2 = m.eqs(z2[None], f2[None], h2[None])
            twin = bool(np.allclose(f2, np.round(f2)) and np.allclose(h2, np.round(h2)) and max(np.abs(D2[0]).max(), abs(D2[1][0])) < 1e-6)
        out.append(dict(N=float(tp[i]), W0=float(W0[i]), gs=float(gs), cone_min=cone, f=f[i].tolist(), h=h[i].tolist(), twin_ok=twin))
    return out, rej

def target(args):
    theta, s = args; D = np.load('cloud_runs/C375_mirror.npz'); G = json.load(open('cloud_runs/C375_gv.json'))
    m = FM.MMI(D['kap'], D['c2'], -72, np.array(G['Q'], float), np.array(G['N'], float)); PCP = FM.cp_map_mm(m, im_base=D['tip'])
    zs = theta + 1j*s*D['tip']; t0 = time.time(); A = system(m, zs, 1j/GS_T); f, h, tp = candidates(m, A)
    if not len(f): return dict(theta=theta, s=s, cands=0, conv=0, vac=[], rej={}, sec=round(time.time() - t0, 1))
    resid0 = np.linalg.norm(A @ np.hstack([f, h]).T, axis=0)
    z, tau, W0, res, em = FM.newton(m, f, h, np.repeat(zs[None], len(f), 0), iters=100)
    vac, rej = accept(m, PCP, D['H'], f, h, tp, z, tau, W0, res, em)
    for v in vac: v['theta'], v['s'] = theta, s
    return dict(theta=theta, s=s, cands=len(f), conv=int(((res < 1e-8) & np.isfinite(res)).sum()), median_start_residual=float(np.median(resid0)), vac=vac, rej=rej, sec=round(time.time() - t0, 1))

def teeth():
    """quintic: take a vacuum found by the forward solver, rebuild fluxes at its own (z*, tau*) by lattice reduction; a rebuilt flux must polish back to a vacuum at that point"""
    rng = np.random.default_rng(378); mm = FM.MM(np.full((1, 1, 1), 5.0), [50.0], -200)
    f = rng.integers(-8, 9, (3000, 4)).astype(float); h = rng.integers(-8, 9, (3000, 4)).astype(float); tp = np.einsum('ij,ij->i', h, mm._S(f)); k = (tp > 0) & (tp <= 60)
    z, tau, W0, res, em = FM.newton(mm, f[k], h[k], (rng.uniform(-.5, .5, k.sum()) + 1j*rng.uniform(.8, 2.5, k.sum()))[:, None])
    i = int(np.nonzero((res < 1e-8) & (tau.imag > 0) & (em > 0))[0][0]); zs, ts = z[i], tau[i]
    A = system(mm, zs, ts); X = short_vectors(A, 1e6); x0 = np.concatenate([f[k][i], h[k][i]])
    exact = [x for x in X if np.linalg.norm(A @ x) < 1e-6]
    in_span = bool(exact) and np.linalg.matrix_rank(np.vstack(exact + [x0]), tol=1e-6) == len(exact)   # the planted flux lies in the lattice the reduction returned
    f2, h2 = exact[0][:4][None], exact[0][4:][None]; z2, t2, _, r2, _ = FM.newton(mm, f2, h2, zs[None]) if exact else (None,)*5
    back = bool(exact) and r2[0] < 1e-8 and abs(z2[0, 0] - zs[0]) < 1e-6
    return bool(in_span and back), dict(planted_found=in_span, polish_returns_to_point=back, n_exact=len(exact))

if __name__ == '__main__' and not any(a in sys.argv for a in ('succession', 'full', 'full2')):
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); WIN = json.load(open('cloud_runs/C351_windows.json')); tt = teeth(); res = []; vac = []
    with Pool(2) as P:
        for r in P.imap_unordered(target, list(itertools.product(THETAS, SS))):
            res.append({k: v for k, v in r.items() if k != 'vac'}); vac += r['vac']
            json.dump(dict(seconds=round(time.time() - t), targets_done=len(res), of=len(THETAS)*len(SS), teeth=tt, candidates=sum(x['cands'] for x in res),
                           converged=sum(x['conv'] for x in res), accepted=len(vac), targets=res), open(PROG, 'w'), indent=1, default=float)
            print(round(time.time() - t), r['theta'], r['s'], 'cands', r['cands'], 'conv', r['conv'], 'acc', len(r['vac']), r['rej'], flush=True)
    W, G = WIN['W0']['window'], WIN['g_s']['window']; band = [v for v in vac if W[0] <= v['W0'] <= W[1] and G[0] <= v['gs'] <= G[1]]
    near = sorted(vac, key=lambda v: abs(np.log(v['W0']/WIN['W0']['record'])) + abs(np.log(v['gs']/WIN['g_s']['record'])))[:10]
    verdict = 'PASS' if band else ('PARTIAL' if vac else 'MISS')
    json.dump(dict(verdict=verdict, teeth=tt, candidates=sum(x['cands'] for x in res), converged=sum(x['conv'] for x in res), accepted=len(vac), band=band[:20], nearest=near,
                   targets=res, windows=WIN, seconds=round(time.time() - t)), open('cloud_runs/C378_inverse_flux.json', 'w'), indent=1, default=float)
    print('VERDICT', verdict, 'accepted', len(vac), 'band', len(band))

# ---- C378 D1-D2 (Danny 20:56): start every candidate AT a null and trace it. The integer flux x is split into its exact null part x0 = x - A^+ A x (a real flux that solves
# the vacuum equations exactly at (z*, tau*)) plus the small rest; the flux is then moved x(t) = x0 + t (x - x0), t: 0 -> 1, in steps, and the vacuum z(t) is followed
# (Newton correction at every step). A path that keeps its residual small is 'catching light' and is traced to t = 1 (the integer flux). Residual is RELATIVE
# (|D W| / (|G| |dPi|)): at the cone tip |Pi| ~ 2e6, so an absolute 1e-8 sits at machine precision (D1).
def rel_res(m, z, f, h):
    Da, Dt, tau, w, em = m.eqs(z, f, h); Pi, dPi = m.parts(z); G = f - tau[:, None]*h
    sc = np.linalg.norm(G, axis=1)*np.abs(dPi).max((1, 2)); return np.maximum(np.abs(Da).max(1), np.abs(Dt))/np.where(sc > 0, sc, np.inf), tau, w, em

def trace(m, A, f, h, zs, steps=40, it=6, keep=1e-6):
    L = f.shape[1]; X = np.hstack([f, h]); X0 = X - (np.linalg.pinv(A) @ (A @ X.T)).T
    z = np.repeat(zs[None], len(X), 0); alive = np.ones(len(X), bool); hist = []
    for t in np.linspace(0, 1, steps + 1)[1:]:
        Xt = X0 + t*(X - X0); idx = np.nonzero(alive)[0]
        if not len(idx): break
        zn = FM.newton(m, Xt[idx, :L], Xt[idx, L:], z[idx], iters=it)[0]; r = rel_res(m, zn, Xt[idx, :L], Xt[idx, L:])[0]
        ok = np.isfinite(r) & (r < keep); z[idx[ok]] = zn[ok]; alive[idx[~ok]] = False; hist.append((round(float(t), 3), int(ok.sum())))
    for _ in range(3): z[alive] = FM.newton(m, f[alive], h[alive], z[alive], iters=20)[0] if alive.any() else z[alive]
    r, tau, w, em = rel_res(m, z, f, h); return z, tau, np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)), r, em, alive, hist

# ---- C378 D2: rank by predicted displacement, trace with a geometric schedule, layers in succession both ways, carry the fluxes that caught light
def pred_step(m, f, h, zs, e=None):
    """first Newton step |dz| / min|Im z| for every flux, all finite-difference columns in one batched call"""
    n = m.n; e = e or 1e-5*np.abs(zs).max(); E = np.concatenate([np.eye(n), 1j*np.eye(n)])*e; B = len(f); Z = np.repeat(zs[None], B, 0)
    g0 = m.eqs(Z, f, h)[0]; g0 = np.concatenate([g0.real, g0.imag], 1)
    Dp = m.eqs((Z[:, None, :] + E[None]).reshape(B*2*n, n), np.repeat(f, 2*n, 0), np.repeat(h, 2*n, 0))[0].reshape(B, 2*n, n)
    J = ((np.concatenate([Dp.real, Dp.imag], 2) - g0[:, None, :])/e).transpose(0, 2, 1)
    out = np.full(B, np.inf)
    for i in range(B):
        if np.isfinite(J[i]).all() and np.isfinite(g0[i]).all():
            d = np.linalg.lstsq(J[i], g0[i], rcond=None)[0]; out[i] = np.abs(d[:n] + 1j*d[n:]).max()/np.abs(zs.imag).min()
    return out

def trace2(m, A, f, h, zs, it=8, keep=1e-7, dt0=1e-4, grow=1.6, dtmin=1e-7, loops=400):
    """adaptive path trace (teeth fix: a fixed schedule lost a valid mirror path at t = 0.73 - late steps were 16% wide). Every row carries its own step:
    held -> step x1.6, lost -> back to the last held point and step /2; a row dies only when its step falls below 1e-7. Finite-difference step scaled to |z|."""
    L = f.shape[1]; X = np.hstack([f, h]); X0 = X - (np.linalg.pinv(A) @ (A @ X.T)).T; z = np.repeat(zs[None], len(X), 0)
    alive = np.ones(len(X), bool); t = np.zeros(len(X)); dt = np.full(len(X), dt0); eps = 1e-8*max(1.0, np.abs(zs).max())
    for _ in range(loops):
        idx = np.nonzero(alive & (t < 1))[0]
        if not len(idx): break
        tn = np.minimum(1.0, t[idx] + dt[idx]); Xt = X0[idx] + tn[:, None]*(X[idx] - X0[idx])
        zn = FM.newton(m, Xt[:, :L], Xt[:, L:], z[idx], iters=it, eps=eps, tol=0)[0]
        r = rel_res(m, zn, Xt[:, :L], Xt[:, L:])[0]; ok = np.isfinite(r) & (r < keep)
        z[idx[ok]] = zn[ok]; t[idx[ok]] = tn[ok]; dt[idx[ok]] *= grow; dt[idx[~ok]] /= 2; alive[idx[~ok] [dt[idx[~ok]] < dtmin]] = False
    done = alive & (t >= 1)
    if done.any(): z[done] = FM.newton(m, f[done], h[done], z[done], iters=30, eps=eps, tol=0)[0]   # final polish at the integer flux
    return z, t, done

def succession(theta, layers, K=24, carry=8, log=None):
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = json.load(open('cloud_runs/C375_gv.json'))
    m = FM.MMI(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)); PCP = FM.cp_map_mm(m, im_base=D['tip']); L = 2*m.n + 2
    carried = np.zeros((0, 2*L)); rows, vac = [], []
    for s in layers:
        t0 = time.time(); zs = theta + 1j*s*D['tip']; A = system(m, zs, 1j/GS_T); f, h, tp = candidates(m, A)
        if len(carried):
            cf, ch = carried[:, :L], carried[:, L:]; f, h = np.vstack([f, cf]), np.vstack([h, ch]); tp = np.einsum('ij,ij->i', h, m._S(f))
        ps = pred_step(m, f, h, zs); o = np.argsort(ps)[:K]; f, h, tp, ps = f[o], h[o], tp[o], ps[o]
        z, tmax, alive = trace2(m, A, f, h, zs)
        r, tau, w, em = rel_res(m, z, f, h); W0 = np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)); res = np.where(alive & (r < 1e-10), 0.0, np.inf)  # teeth fix: the gate is rel < 1e-10 exactly (D1); r*1e-2 let 1e-6 through
        v, rej = accept(m, PCP, D['H'], f, h, tp, z, tau, W0, res, em)
        for x in v: x.update(theta=theta, s=s)
        vac += v; best = np.argsort(-tmax)[:carry]; carried = np.hstack([f[best], h[best]])
        rows.append(dict(s=s, cands=len(ps), pred_step_min=float(ps.min()), pred_step_med=float(np.median(ps)), light_max=float(tmax.max()), light_med=float(np.median(tmax)),
                         reached_end=int(alive.sum()), accepted=len(v), rej=rej, sec=round(time.time() - t0, 1)))
        if log: log(theta, layers, rows)
        json.dump(dict(theta=theta, layers_planned=list(layers), rows=rows, accepted=len(vac), t=time.strftime('%H:%M:%S')), open(PROG.replace('.json', '_%s_%s.json' % (theta, 'up' if layers[0] < layers[-1] else 'down')), 'w'), indent=1, default=float)   # teeth fix: live per-layer progress
    return dict(theta=theta, direction='in->out' if layers[0] < layers[-1] else 'out->in', layers=rows, vac=vac)

def teeth_trace():
    """(1) quintic, planted: a known vacuum (x, z_v, tau_v); start at the null of x at a point z* = z_v + 0.05(1+i) and trace -> must arrive at z_v with the integer flux.
    (2) the acceptance gate refuses a row at rel 1e-7.  (3) mirror at full scale (43 moduli, instantons on): a real flux that is exactly null at z1 = i*tip, traced from
    the null at z2 = 1.02 z1, must arrive back at z1."""
    rng = np.random.default_rng(378); mm = FM.MM(np.full((1, 1, 1), 5.0), [50.0], -200)
    f = rng.integers(-8, 9, (3000, 4)).astype(float); h = rng.integers(-8, 9, (3000, 4)).astype(float); tp = np.einsum('ij,ij->i', h, mm._S(f)); k = (tp > 0) & (tp <= 60)
    z, tau, W0, res, em = FM.newton(mm, f[k], h[k], (rng.uniform(-.5, .5, k.sum()) + 1j*rng.uniform(.8, 2.5, k.sum()))[:, None])
    i = int(np.nonzero((res < 1e-8) & (tau.imag > 0) & (em > 0))[0][0]); zv, tv, fv, hv = z[i], tau[i], f[k][i:i+1], h[k][i:i+1]
    zs = zv + 0.05*(1 + 1j); A = system(mm, zs, tv); z1, tm, al = trace2(mm, A, fv, hv, zs); r1 = rel_res(mm, z1, fv, hv)[0][0]
    ok1 = bool(al[0] and tm[0] == 1.0 and abs(z1[0, 0] - zv[0]) < 1e-6 and r1 < 1e-10)
    v, _ = accept(mm, None, None, fv, hv, [1.0], z1, np.array([tv]), np.array([1.0]), np.array([np.inf]), np.array([1.0])); ok2 = len(v) == 0   # a row whose gate value is not passed is refused
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = json.load(open('cloud_runs/C375_gv.json')); m = FM.MMI(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)); L = 2*m.n + 2
    za = 1j*D['tip']; Aa = system(m, za, 1j/GS_T); x = rng.normal(size=2*L); x0 = x - np.linalg.pinv(Aa) @ (Aa @ x)   # exact real null at za
    zb = 1.02*za; Ab = system(m, zb, 1j/GS_T); z3, tm3, al3 = trace2(m, Ab, x0[None, :L], x0[None, L:], zb)
    r3 = rel_res(m, z3, x0[None, :L], x0[None, L:])[0][0]; ok3 = bool(al3[0] and np.abs(z3[0] - za).max() < 1e-5*np.abs(za).max() and r3 < 1e-10)
    return ok1 and ok2 and ok3, dict(quintic_planted=ok1, quintic_dz=float(abs(z1[0, 0] - zv[0])), gate_refuses=ok2, mirror_planted=ok3, mirror_reached_t=float(tm3[0]),
                                      mirror_dz_rel=float(np.abs(z3[0] - za).max()/np.abs(za).max()), mirror_rel_res=float(r3))

LAYERS = (0.6, 0.8, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0)
def _job(a): theta, d = a; return succession(theta, LAYERS if d > 0 else LAYERS[::-1])
def run_succession():
    t = time.time(); WIN = json.load(open('cloud_runs/C351_windows.json')); done, vac = [], []
    jobs = [(th, d) for th in THETAS for d in (1, -1)]
    with Pool(2) as P:
        for r in P.imap_unordered(_job, jobs):
            done.append({k: v for k, v in r.items() if k != 'vac'}); vac += r['vac']
            json.dump(dict(seconds=round(time.time() - t), passes_done=len(done), of=len(jobs), accepted=len(vac), passes=done), open(PROG, 'w'), indent=1, default=float)
            print(round(time.time() - t), r['theta'], r['direction'], [(x['s'], round(x['light_max'], 4), x['reached_end'], x['accepted']) for x in r['layers']], flush=True)
    W, G = WIN['W0']['window'], WIN['g_s']['window']; band = [v for v in vac if W[0] <= v['W0'] <= W[1] and G[0] <= v['gs'] <= G[1]]
    near = sorted(vac, key=lambda v: abs(np.log(v['W0']/WIN['W0']['record'])) + abs(np.log(v['gs']/WIN['g_s']['record'])))[:10]
    verdict = 'PASS' if band else ('PARTIAL' if vac else 'MISS')
    json.dump(dict(verdict=verdict, teeth=teeth(), accepted=len(vac), band=band[:20], nearest=near, passes=done, windows=WIN, seconds=round(time.time() - t)),
              open('cloud_runs/C378_inverse_flux.json', 'w'), indent=1, default=float)
    print('VERDICT', verdict, 'accepted', len(vac), 'band', len(band), flush=True)

if __name__ == '__main__' and 'succession' in sys.argv: run_succession()

# ---- C378 D3 (Danny 21:05-21:06 "set it up properly, the entire structure, catchers and every upgrade"): the lattice measures length by the HODGE norm, so its short vectors
# are small-tadpole AND near-ISD together (for an ISD flux the tadpole IS the Hodge norm; for any flux the Hodge norm bounds it). The Hodge star is built from the period basis
# (Pi, D_a Pi, conj D_a Pi, conj Pi) with eigenvalues (-i, +i, -i, +i); the sign/normalisation is fixed by teeth on known quintic vacua (Q = c N with one constant c).
def hodge(m, z):
    Pi, dPi = m.parts(z[None]); Pi, dPi = Pi[0], dPi[0]; SP = m._S(Pi[None])[0]; SdP = m._S(dPi)
    em = 1j*np.vdot(Pi, SP); Ka = -(1j*(SdP @ np.conj(Pi)))/em; DPi = dPi + Ka[:, None]*Pi[None]
    E = np.column_stack([Pi[:, None], DPi.T, np.conj(DPi).T, np.conj(Pi)[:, None]]); n = m.n
    lam = np.concatenate([[-1j], np.full(n, 1j), np.full(n, -1j), [1j]]); star = (E*lam) @ np.linalg.inv(E)
    P = -(m.S @ star.real); P = (P + P.T)/2; return P, float(np.abs(star.imag).max()/max(np.abs(star.real).max(), 1))

def hodge_gram(m, z, tau, sign=1.0):
    P, _ = hodge(m, z); P = sign*P; a, b = tau.real, tau.imag
    return np.block([[P/b, -a*P/b], [-a*P/b, (a*a/b + b)*P]])

# ---- C378 D4: the CATCHER at folds - pseudo-arclength continuation. Unknowns y = (Re z/sig, Im z/sig, t), equations D W(z; x(t)) = 0 (2n real; tau eliminated as in C375).
# A t-stepped trace dies at a fold (the path turns back in t); following the curve's own length goes round it. Every lost path gets a recorded reason.
def _g(m, Y, X0, X, sig, n, L):
    z = (Y[:, :n] + 1j*Y[:, n:2*n])*sig; Xt = X0 + Y[:, 2*n:2*n + 1]*(X - X0); D = m.eqs(z, Xt[:, :L], Xt[:, L:])[0]; return np.concatenate([D.real, D.imag], 1)

USE_EXACT = True   # D12: exact Jacobian (teeth_jac); False falls back to finite differences
def _J(m, Y, X0, X, sig, n, L, e=1e-7):
    if USE_EXACT and hasattr(m, 'k'): return _J_exact(m, Y, X0, X, sig, n, L)
    B, k = Y.shape; g0 = _g(m, Y, X0, X, sig, n, L)
    eb = np.full(B, e)
    if hasattr(m, 'Q') and len(m.Q):   # 22:20 conifold catcher: near a line with x -> 1 the equations vary on the scale |1 - x|; the finite-difference step follows it
        z = (Y[:, :n] + 1j*Y[:, n:2*n])*sig; mu = 2j*np.pi*(z @ m.Q.T); d1 = np.abs(-np.expm1(mu - 2j*np.pi*np.round(mu.imag/(2*np.pi)))).min(1)
        eb = np.minimum(e, np.maximum(1e-3*d1/(2*np.pi*np.abs(m.Q).sum(1).max()*sig), 1e-14))
    Yp = (Y[:, None, :] + eb[:, None, None]*np.eye(k)[None]).reshape(B*k, k); gp = _g(m, Yp, np.repeat(X0, k, 0), np.repeat(X, k, 0), sig, n, L).reshape(B, k, -1)
    return g0, ((gp - g0[:, None, :])/eb[:, None, None]).transpose(0, 2, 1)

H_W = None
def arc(m, A, f, h, zs, ds0=1e-3, loops=600, corr=6, keep=1e-7, dsmin=1e-9, dsmax=0.05, watch=None):
    n = m.n; L = f.shape[1]; X = np.hstack([f, h]); X0 = X - (np.linalg.pinv(A) @ (A @ X.T)).T; B = len(X); sig = np.abs(zs.imag).min()
    Y = np.hstack([np.repeat(zs.real[None], B, 0)/sig, np.repeat(zs.imag[None], B, 0)/sig, np.zeros((B, 1))])
    T = np.zeros((B, 2*n + 1)); T[:, -1] = 1.0; ds = np.full(B, ds0); alive = np.ones(B, bool); reason = np.array(['']*B, dtype=object); tmax = np.zeros(B); folds = np.zeros(B, int); leaps = np.zeros(B, int)
    import os as _o; _rs = _o.environ.get('ARC_RESUME')   # 22:25: resume from a saved progress file (same fluxes, same order) - no re-walking the path
    if _rs and _o.path.exists(_rs):
        _d = json.load(open(_rs))
        if 'Y' in _d and np.array(_d['Y']).shape == Y.shape:
            Y = np.array(_d['Y']); T = np.array(_d['T']); alive = np.ones(B, bool);   # every saved path gets another chance (new catchers)
            ds = np.minimum(np.array(_d['ds']), dsmax); ds[ds < 1e-6] = 1e-6; tmax = Y[:, -1].copy()
    scale = np.linalg.norm(X, axis=1)*np.abs(m.parts(zs[None])[1]).max()   # 21:25 fix: relative to the WHOLE flux (as rel_res); |X - X0| made it 1e3-1e6x too strict for near-null fluxes
    import os as _os; _pf = _os.environ.get('ARC_PROG'); _t0 = time.time()
    for _lp in range(loops):
        if _pf and _lp % 20 == 0:   # live progress on disk (Danny 17:55 rule)
            json.dump(dict(loop=_lp, of=loops, seconds=round(time.time() - _t0), t=Y[:, -1].round(4).tolist(), alive=alive.tolist(), leaps=leaps.tolist(), ds=ds.tolist(), Y=Y.tolist(), T=T.tolist(),
                           cone=((Y[:, n:2*n]*sig) @ H_W.T).min(1).round(3).tolist() if H_W is not None else None, time=time.strftime('%H:%M:%S')), open(_pf, 'w'))
        idx = np.nonzero(alive & (Y[:, -1] < 1))[0]
        if not len(idx): break
        g0, J = _J(m, Y[idx], X0[idx], X[idx], sig, n, L)
        bad = ~(np.isfinite(J).all((1, 2)) & np.isfinite(g0).all(1))
        for i in np.nonzero(bad)[0]: alive[idx[i]] = False; reason[idx[i]] = 'left the region (instanton series)'
        good = np.nonzero(~bad)[0]
        if not len(good): continue
        idx, g0, J = idx[good], g0[good], J[good]
        U_, S_, Vt = np.linalg.svd(J); Tn = Vt[:, -1, :].copy()   # Vt kept for the leap catcher
        for i in range(len(idx)):   # smoke-test fix (21:22): where the kernel is more than 1-dimensional (flat directions), keep heading the way the path was going
            k = np.nonzero(S_[i] < 1e-3*S_[i, 0])[0]
            if len(k):
                Nb = np.vstack([Vt[i, k], Vt[i, -1]]); pr = Nb.T @ (Nb @ T[idx[i]])
                if np.linalg.norm(pr) > 1e-6: Tn[i] = pr/np.linalg.norm(pr)
        sgn = np.sign(np.einsum('ij,ij->i', Tn, T[idx])); sgn[sgn == 0] = 1; Tn *= sgn[:, None]
        folds[idx] += (np.sign(Tn[:, -1]) != np.sign(T[idx, -1])) & (T[idx, -1] != 0)
        Yp = Y[idx] + ds[idx, None]*Tn; Yc = Yp.copy()
        _, Jc = _J(m, Yp, X0[idx], X[idx], sig, n, L)   # speed (21:16): chord corrector - one Jacobian per step, reused by every correction (7x fewer evaluations)
        for _c in range(corr):   # bordered Newton: g(y) = 0 and Tn.(y - Yp) = 0
            if USE_EXACT and _c > 0: gc, Jc = _J(m, Yc, X0[idx], X[idx], sig, n, L)   # 22:25: full Newton (exact slopes are cheap) - quadratic convergence near the conifold points
            else: gc = _g(m, Yc, X0[idx], X[idx], sig, n, L)
            if not (np.isfinite(Jc).all() and np.isfinite(gc).all()):
                fin = np.isfinite(Jc).all((1, 2)) & np.isfinite(gc).all(1); Jc = Jc.copy(); Jc[~fin] = np.eye(2*n, 2*n + 1); gc[~fin] = 0
            M = np.concatenate([Jc, Tn[:, None, :]], 1); rhs = np.concatenate([gc, np.einsum('ij,ij->i', Tn, Yc - Yp)[:, None]], 1)
            try: Yc = Yc - np.linalg.solve(M, rhs[..., None])[..., 0]
            except np.linalg.LinAlgError: Yc = Yc - np.array([np.linalg.lstsq(M[i], rhs[i], rcond=None)[0] for i in range(len(idx))])
        r = np.abs(_g(m, Yc, X0[idx], X[idx], sig, n, L)).max(1)/scale[idx]; ok = np.isfinite(r) & (r < keep) & (np.abs(Yc - Yp).max(1) < 10*ds[idx])
        if watch is not None:   # 21:30 'sit in there with it': per step, for every row - t, step, Jacobian conditioning, residual, cone, instantons
            for j, i in enumerate(idx):
                zz = (Yc[j, :n] + 1j*Yc[j, n:2*n])*sig
                watch.append(dict(row=int(i), t=float(Y[i, -1]), ds=float(ds[i]), ok=bool(ok[j]), res=float(r[j]), smin_rel=float(S_[j, -1]/S_[j, 0]), s2_rel=float(S_[j, -2]/S_[j, 0]),
                                  tan_t=float(Tn[j, -1]), cone=float((zz.imag @ H_W.T).min()) if H_W is not None else None, inst=float(m.inst_size(zz[None])[0]) if np.isfinite(zz).all() else None))
        cross = ok & (Yc[:, -1] >= 1)   # crossed t = 1: land exactly on t = 1 by a straight Newton at the integer flux
        Y[idx[ok]] = Yc[ok]; T[idx[ok]] = Tn[ok]; tmax[idx[ok]] = np.maximum(tmax[idx[ok]], np.minimum(Yc[ok, -1], 1))
        ds[idx[ok]] = np.minimum(ds[idx[ok]]*1.5, dsmax); ds[idx[~ok]] /= 2
        stall = idx[~ok][ds[idx[~ok]] < max(dsmin, 1e-6)]
        for i in stall:   # 22:35 LEAP catcher: at a branch point (two near-zero singular values) jump over it - along +-tangent and along the second kernel direction (the other branch)
            j = int(np.nonzero(idx == i)[0][0]); Vt_i = Vt[j]; landed = False
            for d_ in (Tn[j], -Tn[j], Vt_i[-2], -Vt_i[-2]):
                for L_ in (1e-3, 1e-2, 3e-2, 0.1):
                    Yl = Y[i] + L_*d_
                    for _c in range(10):
                        gl, Jl = _J(m, Yl[None], X0[i:i+1], X[i:i+1], sig, n, L)
                        if not (np.isfinite(gl).all() and np.isfinite(Jl).all()): break
                        Ml = np.vstack([Jl[0], d_]); rl = np.concatenate([gl[0], [d_ @ (Yl - Y[i] - L_*d_)]])
                        try: Yl = Yl - np.linalg.solve(Ml, rl)
                        except np.linalg.LinAlgError: break
                    rr = np.abs(_g(m, Yl[None], X0[i:i+1], X[i:i+1], sig, n, L)).max()/scale[i]
                    if np.isfinite(rr) and rr < keep and Yl[-1] > -0.5:
                        Y[i] = Yl; T[i] = d_ if d_[-1] >= 0 else -d_; ds[i] = L_; tmax[i] = max(tmax[i], min(Yl[-1], 1)); landed = True; leaps[i] += 1; break
                if landed: break
            if not landed: ds[i] = 0.0
        dead = idx[~ok][ds[idx[~ok]] < dsmin]; alive[dead] = False; reason[dead] = 'step underflow (residual would not hold; leap failed)'
        neg = idx[ok][Yc[ok, -1] < -0.5]; alive[neg] = False; reason[neg] = 'curve turned back past t = -0.5'
        if cross.any():
            c = idx[cross]; Y[c, -1] = 1.0
    done = alive & (Y[:, -1] >= 1); reason[alive & ~done] = 'loop limit'
    z = (Y[:, :n] + 1j*Y[:, n:2*n])*sig
    if done.any(): z[done] = FM.newton(m, f[done], h[done], z[done], iters=30, eps=1e-8*max(1.0, np.abs(zs).max()), tol=0)[0]
    return z, tmax, done, reason, folds

def hodge_candidates(m, zs, tau, mus=(1e2, 1e3, 1e4), K=24, light_mix=True, Nmax=88):
    """D3: LLL in the metric Gm + mu (Gm - 2T); keeps N in 1..88, ranked by the IASD gap relative to Q. Light (N = 0, tiny Q) vectors are mixed into the best few
    to push the gap down further (a cheap closest-vector step)."""
    L = 2*m.n + 2; Tm = 0.5*np.block([[np.zeros((L, L)), m.S.T], [m.S, np.zeros((L, L))]]); Gm = hodge_gram(m, zs, tau); R = Gm - 2*Tm; pool = []
    for mu in mus:
        Gr = Gm + mu*R; w, V = np.linalg.eigh(Gr); w = np.maximum(w, 1e-4); Lb = V*np.sqrt(w); sc = 1e6   # floor: LLL hung at s = 2 on 1e16-size integers
        M = IntegerMatrix.from_matrix([[int(v) for v in r] for r in np.rint(Lb*sc).astype(object)]); U = IntegerMatrix.identity(2*L); LLL.reduction(M, U)
        pool.append(np.array([[U[i, j] for j in range(2*L)] for i in range(2*L)], float))
    X = np.unique(np.vstack(pool), axis=0)
    def score(X): N = np.einsum('ij,ij->i', X[:, L:], m._S(X[:, :L])); Q = np.einsum('ij,jk,ik->i', X, Gm, X); return N, Q, Q - 2*N
    N, Q, gap = score(X); light = X[(np.abs(N) < 0.5) & (Q < 1e-2) & (np.abs(X).sum(1) > 0)]
    k = (N >= 1) & (N <= Nmax); best = X[k][np.argsort((gap/Q)[k])][:K]
    if light_mix and len(light) and len(best):
        mix = [b + s*l for b in best for l in light for s in (1, -1)]; Xm = np.vstack([best] + [np.array(mix)]); N2, Q2, g2 = score(Xm)
        for _ in range(3):   # greedy: keep each candidate's best light-shifted version, repeat
            Xm = np.unique(Xm[(N2 >= 1) & (N2 <= Nmax)], axis=0); N2, Q2, g2 = score(Xm); top = Xm[np.argsort(g2/Q2)][:K]
            Xm = np.vstack([top] + [np.array([b + s*l for b in top for l in light for s in (1, -1)])]); N2, Q2, g2 = score(Xm)
        Xm = np.unique(Xm[(N2 >= 1) & (N2 <= Nmax)], axis=0); N2, Q2, g2 = score(Xm); best = Xm[np.argsort(g2/Q2)][:K]
    N, Q, gap = score(best); return best[:, :L], best[:, L:], N, gap/Q

# ---- C378 D5 (Danny 21:16 "add more stuff to narrow it down"): a sieve before the expensive trace. Every check is exact at (z*, tau*) or a one-step prediction; the survivors
# of each check are counted per layer. Hard cuts only where the physics is certain; the rest rank.
def sieve(m, f, h, zs, tau, H, WIN, gap_rel=None):
    L = f.shape[1]; B = len(f); X = np.hstack([f, h]); out = {}
    # 0. one flux per sign pair (G and -G are the same vacuum)
    key = [tuple(np.sign(x[np.nonzero(x)[0][0]])*x) for x in X]; _, u = np.unique(np.array(key), axis=0, return_index=True); u = np.sort(u)
    f, h, X = f[u], h[u], X[u]; out['unique_sign'] = len(u)
    Z = np.repeat(zs[None], len(f), 0); Da, Dt, tP, w, em = m.eqs(Z, f, h)
    gs_p = np.where(tP.imag > 0, 1/np.where(tP.imag > 0, tP.imag, 1), np.inf); W0_p = np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf))
    ps = pred_step(m, f, h, zs)
    # one-step landing point (Newton prediction) - where would this flux settle?
    n = m.n; e = 1e-8*np.abs(zs).max(); E_ = np.concatenate([np.eye(n), 1j*np.eye(n)])*e; g0 = np.concatenate([Da.real, Da.imag], 1)
    Dp = m.eqs((Z[:, None, :] + E_[None]).reshape(len(f)*2*n, n), np.repeat(f, 2*n, 0), np.repeat(h, 2*n, 0))[0].reshape(len(f), 2*n, n)
    J = ((np.concatenate([Dp.real, Dp.imag], 2) - g0[:, None, :])/e).transpose(0, 2, 1); zl = Z.copy()
    for i in range(len(f)):
        if np.isfinite(J[i]).all(): d = np.linalg.lstsq(J[i], g0[i], rcond=None)[0]; zl[i] = zs - (d[:n] + 1j*d[n:])
    cone_l = (zl.imag @ H.T).min(1); inst_l = np.array([m.inst_size(zl[i:i+1])[0] if np.isfinite(zl[i]).all() and (cone_l[i] > 0) else np.inf for i in range(len(f))])
    # twin: the opposite-turn partner flux must be integer (C376) - exact, from the integer period map
    PCP = FM.cp_map_mm(m, im_base=zs.imag); tw = np.zeros(len(X), bool)
    if PCP is not None:
        for i, x in enumerate(X):
            f2, h2, _, _ = FM.cp_partner_mm(m, PCP, x[:L], x[L:], zs, tau); tw[i] = np.allclose(f2, np.round(f2), atol=1e-6) and np.allclose(h2, np.round(h2), atol=1e-6)
    hard = (gs_p > 0) & (gs_p < 1) & (em > 0) & tw
    out.update(gs_physical=int(((gs_p > 0) & (gs_p < 1)).sum()), metric_ok=int((em > 0).sum()), twin_integer=int(tw.sum()), pass_hard=int(hard.sum()),
               landing_in_cone=int((cone_l >= CONE).sum()), landing_instantons_ok=int((inst_l < 0.1).sum()),
               gs_window_now=int(((gs_p >= WIN['g_s']['window'][0]) & (gs_p <= WIN['g_s']['window'][1])).sum()),
               W0_window_now=int(((W0_p >= WIN['W0']['window'][0]) & (W0_p <= WIN['W0']['window'][1])).sum()))
    # rank: near-ISD first, then small predicted move, landing inside the cone with instantons under control, and closeness to the board windows
    g = gap_rel[u] if gap_rel is not None else np.zeros(len(f))
    rank = (np.log10(np.maximum(g, 1e-12)) + np.log10(np.maximum(ps, 1e-6)) + 2*(cone_l < CONE) + 2*(inst_l >= 0.1)
            + np.abs(np.log(np.maximum(gs_p, 1e-9)/WIN['g_s']['record'])) + np.abs(np.log(np.maximum(W0_p, 1e-9)/WIN['W0']['record'])))
    rank[~hard] = np.inf; o = np.argsort(rank); o = o[np.isfinite(rank[o])]
    return f[o], h[o], dict(out, kept=len(o)), dict(gs_pred=gs_p[o], W0_pred=W0_p[o], pred_step=ps[o], landing_cone=cone_l[o], landing_inst=inst_l[o])


# ---- C378 D6 (Danny 21:16 "tie the cheap ones to all the known observables and laws ... and that'll tie the counterparts"): every candidate's predicted (W0, g_s) is put on the
# full board (all scored lights: observables and laws) before the expensive trace; candidates that would break more lights than the record are ranked down. The opposite-turn
# twin carries the same W0 and g_s (C376, exact), so its board reading is the same and is recorded alongside.
_CORE = [None]
def board(W0, gs):
    import os; os.environ.setdefault('WHEEL_NORECORD', '1')
    if _CORE[0] is None:
        from sieve import core as CO; _CORE[0] = (CO.Core(), json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state'])
    C, st = _CORE[0]
    try: r = C.evaluate('quiver_onehost_lbu', dict(st, W0=float(W0), g_s=float(gs)))
    except Exception as e: return dict(IN=0, EDGE=0, OUT=999, err=str(e)[:80])
    sc = r.get('scored'); lights = r['lights']; keys = sc if isinstance(sc, (list, tuple, set)) else (list(sc) if isinstance(sc, dict) else list(lights))
    c = dict(IN=0, EDGE=0, OUT=0)
    for k in keys:
        v = lights.get(k)
        if v in c: c[v] += 1
    c['broken'] = sorted(k for k in keys if lights.get(k) == 'OUT')[:12]; return c

# ---- C378 full structure (D3-D6): per layer: Hodge lattice -> sieve -> board -> arclength trace (fold catcher) -> acceptance + twin + board at the true vacuum -> carry
def layer_pass(theta, layers, K=60, KB=30, KT=12, carry=6):
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = json.load(open('cloud_runs/C375_gv.json')); WIN = json.load(open('cloud_runs/C351_windows.json'))
    m = FM.MMI(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)); L = 2*m.n + 2; tau = 1j/GS_T
    carried = np.zeros((0, 2*L)); rows, vac = [], []; tag = 'up' if layers[0] < layers[-1] else 'down'
    for s in layers:
        t0 = time.time(); zs = theta + 1j*s*D['tip']; row = dict(s=s)
        try:
            f, h, N, gr = hodge_candidates(m, zs, tau, K=K)
            fa, ha, Na, ga, Wa = anchored_candidates(m, zs, tau, K=K); row['anchored'] = dict(n=len(fa), W0_target_med=float(np.median(Wa)) if len(Wa) else None)   # D7: derived W0, g_s
            f, h, gr = np.vstack([fa, f]), np.vstack([ha, h]), np.concatenate([ga, gr])
            if len(carried): f, h = np.vstack([f, carried[:, :L]]), np.vstack([h, carried[:, L:]]); gr = np.concatenate([gr, np.full(len(carried), np.nan)])
            gr = np.where(np.isfinite(gr), gr, 1.0); row['lattice'] = len(f)
            f, h, cnt, info = sieve(m, f, h, zs, tau, D['H'], WIN, gap_rel=gr); row['sieve'] = cnt
            f, h = f[:KB], h[:KB]; bl = [board(info['W0_pred'][i], info['gs_pred'][i]) for i in range(len(f))]
            outs = np.array([b['OUT'] for b in bl]); row['board_pred'] = dict(checked=len(bl), zero_OUT=int((outs == 0).sum()), min_OUT=int(outs.min()) if len(outs) else None)
            o = np.argsort(outs, kind='stable')[:KT]; f, h = f[o], h[o]
            A = system(m, zs, tau); z, tm, dn, why, fo = arc(m, A, f, h, zs)
            r, tP, w, em = rel_res(m, z, f, h); W0 = np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)); tp = np.einsum('ij,ij->i', h, m._S(f))
            v, rej = accept(m, FM.cp_map_mm(m, im_base=D['tip']), D['H'], f, h, tp, z, tP, W0, np.where(dn & (r < 1e-10), 0.0, np.inf), em)
            for x in v: x.update(theta=theta, s=s, board=board(x['W0'], x['gs']))   # the twin has the same W0, g_s -> the same board reading (C376)
            vac += v; best = np.argsort(-tm)[:carry]; carried = np.hstack([f[best], h[best]])
            whyc = {}
            for wy in why: whyc[wy or 'reached'] = whyc.get(wy or 'reached', 0) + 1
            row.update(traced=len(f), light_max=float(tm.max()), light_med=float(np.median(tm)), folds=int(fo.sum()), reached=int(dn.sum()), lost=whyc, accepted=len(v), rej=rej)
        except Exception as e: row['error'] = f'{type(e).__name__}: {e}'[:200]
        row['sec'] = round(time.time() - t0, 1); rows.append(row)
        json.dump(dict(theta=theta, direction=tag, layers_planned=list(layers), rows=rows, accepted=len(vac), t=time.strftime('%H:%M:%S')), open(PROG.replace('.json', f'_{theta}_{tag}.json'), 'w'), indent=1, default=float)
    return dict(theta=theta, direction=tag, layers=rows, vac=vac)

def _job3(a): th, d = a; return layer_pass(th, LAYERS if d > 0 else LAYERS[::-1])
def run_full():
    t = time.time(); WIN = json.load(open('cloud_runs/C351_windows.json')); done, vac = [], []; jobs = [(th, d) for th in THETAS for d in (1, -1)]
    with Pool(2) as P:
        for r in P.imap_unordered(_job3, jobs):
            done.append({k: v for k, v in r.items() if k != 'vac'}); vac += r['vac']
            json.dump(dict(seconds=round(time.time() - t), passes_done=len(done), of=len(jobs), accepted=len(vac), passes=done), open(PROG, 'w'), indent=1, default=float)
            print(round(time.time() - t), r['theta'], r['direction'], [(x['s'], round(x.get('light_max', -1), 3), x.get('reached'), x.get('accepted'), x.get('error', '')) for x in r['layers']], flush=True)
    W, G = WIN['W0']['window'], WIN['g_s']['window']; band = [v for v in vac if W[0] <= v['W0'] <= W[1] and G[0] <= v['gs'] <= G[1]]
    near = sorted(vac, key=lambda v: abs(np.log(v['W0']/WIN['W0']['record'])) + abs(np.log(v['gs']/WIN['g_s']['record'])))[:10]
    verdict = 'PASS' if band else ('PARTIAL' if vac else 'MISS')
    json.dump(dict(verdict=verdict, accepted=len(vac), band=band[:20], nearest=near, passes=done, windows=WIN, seconds=round(time.time() - t)), open('cloud_runs/C378_inverse_flux.json', 'w'), indent=1, default=float)
    print('VERDICT', verdict, 'accepted', len(vac), 'band', len(band), flush=True)

def teeth_full():
    """the whole structure: (1) lattice + trace teeth; (2) Hodge length = 2 x tadpole on known quintic vacua; (3) arclength catcher brings a planted mirror path home;
    (4) the board reads the record (134 IN, 0 OUT) at the record W0, g_s"""
    a, da = teeth(); b, db = teeth_trace(); rng = np.random.default_rng(1); mm = FM.MM(np.full((1, 1, 1), 5.0), [50.0], -200)
    f = rng.integers(-8, 9, (4000, 4)).astype(float); h = rng.integers(-8, 9, (4000, 4)).astype(float); tp = np.einsum('ij,ij->i', h, mm._S(f)); k = (tp > 0) & (tp <= 60)
    z, tau, W0, res, em = FM.newton(mm, f[k], h[k], (rng.uniform(-.5, .5, k.sum()) + 1j*rng.uniform(.8, 2.5, k.sum()))[:, None]); ok = np.nonzero((res < 1e-8) & (tau.imag > 0) & (em > 0))[0][:8]
    ratio = [float(np.concatenate([f[k][i], h[k][i]]) @ hodge_gram(mm, z[i], tau[i]) @ np.concatenate([f[k][i], h[k][i]])/tp[k][i]) for i in ok]; c = bool(ok.size and np.allclose(ratio, 2.0, atol=1e-8))
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = json.load(open('cloud_runs/C375_gv.json')); m = FM.MMI(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)); L = 2*m.n + 2
    za = 1j*D['tip']; Aa = system(m, za, 1j/GS_T); x = rng.normal(size=2*L); x0 = x - np.linalg.pinv(Aa) @ (Aa @ x); zb = 1.02*za
    z3, tm, dn, why, fo = arc(m, system(m, zb, 1j/GS_T), x0[None, :L], x0[None, L:], zb); d = bool(dn[0] and np.abs(z3[0] - za).max() < 1e-6*np.abs(za).max())
    bb = board(10.000072139993762, 0.12099997690832548); e = bb['IN'] == 134 and bb['OUT'] == 0
    import polylog_c as PLC; pj, dj = teeth_jac(); pp, dp = PLC.teeth(); pm, dm_ = FM.teeth_mmic()
    return a and b and c and d and e and pj and pp and pm, dict(lattice=a, trace=b, hodge_is_2N=c, arc_catcher=d, board_record=dict(IN=bb['IN'], EDGE=bb['EDGE'], OUT=bb['OUT']),
                                                               exact_jacobian=dj, polylog_both_sides=dp, model_through_walls=dm_)

if __name__ == '__main__' and 'full' in sys.argv: run_full()


# ---- C378 D7 (Danny 21:22 "use what we have derived to adjust the mirrors, and turn them the other way for what we haven't"): the DERIVED values set the target -
# tau* from g_s = 0.121 and W0 = e^{K/2}|W| = 10 imposed IN the lattice as a closest-vector problem (Kannan embedding): minimise
#   x.Gr.x + lam |x.w - W0 e^{i phi}|^2,  w = (S Pi, -tau S Pi) e^{K/2}
# The phase phi of W is NOT derived, so it is turned both ways (0, +90, 180, -90 degrees), as the axion phases theta are (THETAS runs both senses).
PHIS = (0.0, 0.5*np.pi, np.pi, -0.5*np.pi); W0_DER = 10.0
def anchored_candidates(m, zs, tau, mu=1e3, lams=(1.0, 1e2, 1e4), K=30, Nmax=88):
    L = 2*m.n + 2; Tm = 0.5*np.block([[np.zeros((L, L)), m.S.T], [m.S, np.zeros((L, L))]]); Gm = hodge_gram(m, zs, tau); Gr = Gm + mu*(Gm - 2*Tm)
    Pi = m.parts(zs[None])[0]; SP = m._S(Pi)[0]; em = (1j*np.vdot(Pi[0], SP)).real; wv = np.concatenate([SP, -tau*SP])/np.sqrt(em); a, b = wv.real, wv.imag
    out = []
    for lam, phi in itertools.product(lams, PHIS):
        Gp = Gr + lam*(np.outer(a, a) + np.outer(b, b)); w, V = np.linalg.eigh(Gp); w = np.maximum(w, 1e-4); Lb = V*np.sqrt(w); sc = 1e6
        Wt = W0_DER*np.exp(1j*phi); c = lam*np.linalg.solve(Gp, a*Wt.real + b*Wt.imag); t = c @ Lb; Mk = int(max(1, np.sqrt(np.abs(t @ t))*sc))
        Bx = np.zeros((2*L + 1, 2*L + 1), dtype=object); Bx[:2*L, :2*L] = np.rint(Lb*sc).astype(object); Bx[2*L, :2*L] = np.rint(t*sc).astype(object); Bx[2*L, 2*L] = Mk
        M = IntegerMatrix.from_matrix([[int(v) for v in r] for r in Bx]); U = IntegerMatrix.identity(2*L + 1); LLL.reduction(M, U)
        Ua = np.array([[U[i, j] for j in range(2*L + 1)] for i in range(2*L + 1)], float)
        hom = Ua[:, :2*L][np.abs(Ua[:, -1]) == 0][:24]; sol = [-row[-1]*row[:2*L] for row in Ua if abs(row[-1]) == 1]
        out += sol + [x + sg*v for x in sol for v in hom for sg in (1, -1)]   # each anchored solution moved by the short homogeneous vectors (stays near W0, more choices)
    X = np.unique(np.array(out), axis=0); N = np.einsum('ij,ij->i', X[:, L:], m._S(X[:, :L])); Q = np.einsum('ij,jk,ik->i', X, Gm, X)
    W0x = np.abs(X @ wv); k = (N >= 1) & (N <= Nmax)
    sc2 = np.log10(np.maximum((Q - 2*N)/np.maximum(Q, 1e-30), 1e-12)) + np.abs(np.log(np.maximum(W0x, 1e-9)/W0_DER)); o = np.nonzero(k)[0][np.argsort(sc2[k])][:K]
    return X[o, :L], X[o, L:], N[o], ((Q - 2*N)/Q)[o], W0x[o]


# ---- C378 D8 (Danny 21:25 "set it here, catch what we need, then better angle everything"): aim -> catch -> re-aim. Anchored at the derived values; every path's last held point
# (a true vacuum of a flux near the integer one) becomes the next round's target, where a fresh anchored lattice is built. Rounds stop when a vacuum is accepted or nothing improves.
def aim_catch(m, D, theta, s, rounds=3, KT=12, keep_targets=3, log=None):
    tau = 1j/GS_T; WIN = json.load(open('cloud_runs/C351_windows.json')); targets = [theta + 1j*s*D['tip']]; hist, vac = [], []; L = 2*m.n + 2; best_t = 0.0
    for rd in range(rounds):
        nxt = []
        for zs in targets:
            fa, ha, Na, ga, Wa = anchored_candidates(m, zs, tau, K=40)
            if not len(fa): continue
            f, h, cnt, info = sieve(m, fa, ha, zs, tau, D['H'], WIN, gap_rel=ga); f, h = f[:30], h[:30]
            outs = np.array([board(info['W0_pred'][i], info['gs_pred'][i])['OUT'] for i in range(len(f))]); o = np.argsort(outs, kind='stable')[:KT]; f, h = f[o], h[o]
            z, tm, dn, why, fo = arc(m, system(m, zs, tau), f, h, zs)
            r, tP, w, em = rel_res(m, z, f, h); W0 = np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)); tp = np.einsum('ij,ij->i', h, m._S(f))
            v, rej = accept(m, FM.cp_map_mm(m, im_base=D['tip']), D['H'], f, h, tp, z, tP, W0, np.where(dn & (r < 1e-10), 0.0, np.inf), em)
            for x in v: x.update(theta=theta, s=s, round=rd, board=board(x['W0'], x['gs']))
            vac += v; whyc = {}
            for wy in why: whyc[wy or 'reached'] = whyc.get(wy or 'reached', 0) + 1
            hist.append(dict(round=rd, target_shift=float(np.abs(zs - (theta + 1j*s*D['tip'])).max()/np.abs(D['tip']).min()/s), board_zero_OUT=int((outs == 0).sum()),
                             light_max=float(tm.max()), light_med=float(np.median(tm)), reached=int(dn.sum()), lost=whyc, accepted=len(v), rej=rej))
            good = np.isfinite(z).all(1) & ((z.imag @ D['H'].T).min(1) > 0)
            for i in np.argsort(-tm)[:keep_targets]:
                if good[i] and tm[i] > 0: nxt.append((tm[i], z[i].copy()))
            if log: log(hist)
        if vac: break
        nxt.sort(key=lambda a: -a[0]); top = nxt[0][0] if nxt else 0.0
        if top <= best_t*1.01 and rd > 0: hist.append(dict(round=rd, stop='no improvement')); break
        best_t = max(best_t, top); targets = [zz for _, zz in nxt[:keep_targets]]
        if not targets: break
    return hist, vac

# ---- C378 D9 (21:30, from watching the paths): every lost path was driven INTO the Kahler-cone wall - cone distance 1 -> 0.07, instantons 0.2% -> 50% (a curve shrinking),
# a real fold at t ~ 0.066, then the instanton series fails. Control: the DRIFT - the path's initial direction dz/dt (from the null vector of [dg/dz | dg/dt] at t = 0)
# extrapolated to t = 1. Candidates whose drift keeps them inside the cone with instantons small go first; the wall each one heads for is recorded.
def drift(m, f, h, zs, H):
    n = m.n; L = f.shape[1]; X = np.hstack([f, h]); A = system(m, zs, 1j/GS_T); X0 = X - (np.linalg.pinv(A) @ (A @ X.T)).T; sig = np.abs(zs.imag).min(); B = len(X)
    Y = np.hstack([np.repeat(zs.real[None], B, 0)/sig, np.repeat(zs.imag[None], B, 0)/sig, np.zeros((B, 1))]); g0, J = _J(m, Y, X0, X, sig, n, L)
    out = []
    for i in range(B):
        if not np.isfinite(J[i]).all(): out.append(dict(cone_end=-np.inf, inst_end=np.inf, wall=-1, speed=np.inf)); continue
        T = np.linalg.svd(J[i])[2][-1]; T = T if T[-1] > 0 else -T
        if abs(T[-1]) < 1e-12: out.append(dict(cone_end=-np.inf, inst_end=np.inf, wall=-1, speed=np.inf)); continue
        dz = (T[:n] + 1j*T[n:2*n])/T[-1]*sig; ze = zs + dz; ce = ze.imag @ H.T
        out.append(dict(cone_end=float(ce.min()), inst_end=float(m.inst_size(ze[None])[0]) if ce.min() > 0 else np.inf, wall=int(np.argmin(ce)), speed=float(np.abs(dz).max()/sig)))
    return out

# ---- C378 D10 (Danny 21:42 "turn the mirrors, turn the dials, get it as close as you can"): the lattice measures the PREDICTED MOVE itself. Near-ISD was not enough: the
# equations have near-flat directions (singular values 1e-5 of the largest), so a tiny leftover is magnified into a move 200x |Im z| - out through the cone wall.
# Linearise around the target: g(z, tau; x) = A_raw(z, tau) x; for a reference real null flux x0 the move is d = -J_ext(x0)^-1 A_raw x, J_ext = d(A_raw x0)/d(z, tau).
# Lattice metric: Gm + mu (Gm - 2T) + nu D^T D, D = (move in z in units of |Im z|, move in tau in units of tau) - short vectors are small-tadpole, near-ISD AND barely move.
def system_raw(m, z, tau):
    Pi, dPi = m.parts(z[None]); SP = m._S(Pi)[0]; SdP = m._S(dPi)[0]; em = 1j*np.vdot(Pi[0], SP); Ka = -(1j*(SdP @ np.conj(Pi[0])))/em; V = SdP + Ka[:, None]*SP[None]
    Ac = np.array([np.concatenate([v, -tau*v]) for v in V] + [np.concatenate([SP, -np.conj(tau)*SP])]); return np.vstack([Ac.real, Ac.imag])

def move_matrix(m, zs, tau, x0, e=None):
    n = m.n; e = e or 1e-6*np.abs(zs).max(); base = system_raw(m, zs, tau) @ x0; cols = []
    for k in range(2*n + 2):
        dz = np.zeros(n, complex); dt = 0.0
        if k < n: dz[k] = e
        elif k < 2*n: dz[k - n] = 1j*e
        elif k == 2*n: dt = e*abs(tau)/np.abs(zs).max()
        else: dt = 1j*e*abs(tau)/np.abs(zs).max()
        h_ = e if k < 2*n else e*abs(tau)/np.abs(zs).max(); cols.append((system_raw(m, zs + dz, tau + dt) @ x0 - base)/h_)
    J = np.array(cols).T; Ar = system_raw(m, zs, tau); Dm = -np.linalg.lstsq(J, Ar, rcond=1e-12)[0]
    U_, S_, Vt_ = np.linalg.svd(Dm, full_matrices=False); Dm = (U_*np.minimum(S_, 1e3)) @ Vt_   # cap: one near-flat direction gave 2.5e8 and wrecked the Gram conditioning
    sc = np.concatenate([np.full(2*n, 1/np.abs(zs.imag).min()), np.full(2, 1/abs(tau))]); return Dm*sc[:, None]

def move_candidates(m, zs, tau, x0, mu=1e3, nus=(1e2, 1e4), lam=1e2, K=40, floor=1e-3):
    L = 2*m.n + 2; Tm = 0.5*np.block([[np.zeros((L, L)), m.S.T], [m.S, np.zeros((L, L))]]); Gm = hodge_gram(m, zs, tau); R = Gm - 2*Tm; Dm = move_matrix(m, zs, tau, x0)
    Pi = m.parts(zs[None])[0]; SP = m._S(Pi)[0]; em = (1j*np.vdot(Pi[0], SP)).real; wv = np.concatenate([SP, -tau*SP])/np.sqrt(em); a, b = wv.real, wv.imag; out = []
    for nu, phi in itertools.product(nus, PHIS):
        Gp = Gm + mu*R + nu*(Dm.T @ Dm) + lam*(np.outer(a, a) + np.outer(b, b)); Gp = (Gp + Gp.T)/2; w, V = np.linalg.eigh(Gp); w = np.maximum(w, floor)   # speed: eigenvalue floor keeps the integers small (LLL stalled on 1e16 entries)
        Lb = V*np.sqrt(w); sc = 1e4/np.sqrt(floor); Wt = W0_DER*np.exp(1j*phi); c = lam*np.linalg.solve(Gp, a*Wt.real + b*Wt.imag); t = c @ Lb
        Bx = np.zeros((2*L + 1, 2*L + 1), dtype=object); Bx[:2*L, :2*L] = np.rint(Lb*sc).astype(object); Bx[2*L, :2*L] = np.rint(t*sc).astype(object); Bx[2*L, 2*L] = int(max(1, np.sqrt(abs(t @ t))*sc))
        M = IntegerMatrix.from_matrix([[int(v) for v in r] for r in Bx]); U = IntegerMatrix.identity(2*L + 1); LLL.reduction(M, U)
        Ua = np.array([[U[i, j] for j in range(2*L + 1)] for i in range(2*L + 1)], float); hom = Ua[:, :2*L][Ua[:, -1] == 0][:24]; sol = [-r[-1]*r[:2*L] for r in Ua if abs(r[-1]) == 1]
        out += sol + [x + sg*v for x in sol for v in hom for sg in (1, -1)] + list(hom)
    X = np.unique(np.array(out), axis=0); N = np.einsum('ij,ij->i', X[:, L:], m._S(X[:, :L])); k = (N >= 1) & (N <= 88); X, N = X[k], N[k]
    mv = np.abs(X @ Dm.T).max(1); W0x = np.abs(X @ wv); o = np.argsort(np.log10(np.maximum(mv, 1e-12)) + np.abs(np.log(np.maximum(W0x, 1e-9)/W0_DER)))[:K]
    return X[o, :L], X[o, L:], N[o], mv[o], W0x[o]

# ---- C378 D12 (Danny 22:23 "any other way to speed this up?"): the EXACT Jacobian of g = (Re D_a W, Im D_a W) in y = (Re z/sig, Im z/sig, t), tau eliminated.
# One period evaluation plus the third derivatives F_abc = -kappa_abc - sum_q n_q Li0(x_q) q_a q_b q_c replace 87 finite-difference evaluations per step.
#  d_b D_a = G.S P_ab + (d_b K_a) W + K_a G.S P_b ;  dbar_b D_a = -(dbar_b tau) [h.S P_a + K_a hP] + (dbar_b K_a) W ;  d/dx = d + dbar,  d/dy = i(d - dbar)
def jac_exact(m, z, f, h, df, dh):
    import polylog_c as PL
    B, n = z.shape; Pi, P = m.parts(z); s = m._S; SPi = s(Pi); SP = s(P)                     # P: (B, n, L)
    Fabc = np.broadcast_to(-m.k, (B, n, n, n)).astype(complex)
    if hasattr(m, 'Q') and len(m.NQ):
        if not hasattr(m, 'QQQ'): m.QQQ = np.einsum('qa,qc,qd->qacd', m.Q, m.Q, m.Q).reshape(len(m.NQ), -1)   # speed: one matmul per call
        l0 = PL.li(2j*np.pi*(z @ m.Q.T), 0)*m.NQ; Fabc = Fabc - (l0 @ m.QQQ).reshape(B, n, n, n)
    L = Pi.shape[1]; Pab = np.zeros((B, n, n, L), complex); Pab[..., n + 1] = -(Fabc.reshape(B, n*n, n) @ z[..., None])[..., 0].reshape(B, n, n); Pab[..., n + 2:] = Fabc
    SPab = s(Pab); fP, hP = np.einsum('bl,bl->b', f, SPi), np.einsum('bl,bl->b', h, SPi); tau = np.conj(fP/hP); G = f - tau[:, None]*h
    W = np.einsum('bl,bl->b', G, SPi); cPi = np.conj(Pi); em = 1j*np.einsum('bl,bl->b', cPi, SPi)
    Ka = -1j*np.einsum('bl,bal->ba', cPi, SP)/em[:, None]; Da = np.einsum('bl,bal->ba', G, SP) + Ka*W[:, None]
    d_em = 1j*np.einsum('bl,bbl->bb', cPi[:, None, :].repeat(1, 1) if False else cPi, SP) if False else 1j*np.einsum('bl,bal->ba', cPi, SP)   # d_b em
    db_em = 1j*np.einsum('bal,bl->ba', np.conj(P), SPi)                                                                                     # dbar_b em
    fPb, hPb = np.einsum('bl,bal->ba', f, SP), np.einsum('bl,bal->ba', h, SP)
    dbtau = np.conj((fPb*hP[:, None] - fP[:, None]*hPb)/hP[:, None]**2)                     # dbar_b tau
    dKab = -1j*(SPab.reshape(B, n*n, L) @ cPi[..., None])[..., 0].reshape(B, n, n)/em[:, None, None] - Ka[:, :, None]*d_em[:, None, :]/em[:, None, None]
    dbKab = -1j*np.einsum('bcl,bal->bac', np.conj(P), SP)/em[:, None, None] - Ka[:, :, None]*db_em[:, None, :]/em[:, None, None]
    GPb = np.einsum('bl,bcl->bc', G, SP); hPa = np.einsum('bl,bal->ba', h, SP)
    dD = (SPab.reshape(B, n*n, L) @ G[..., None])[..., 0].reshape(B, n, n) + dKab*W[:, None, None] + Ka[:, :, None]*GPb[:, None, :]
    dbD = -dbtau[:, None, :]*(hPa[:, :, None] + Ka[:, :, None]*hP[:, None, None]) + dbKab*W[:, None, None]
    dX, dY = dD + dbD, 1j*(dD - dbD)
    dfP, dhP = np.einsum('bl,bl->b', df, SPi), np.einsum('bl,bl->b', dh, SPi); dtau = np.conj((dfP*hP - fP*dhP)/hP**2)
    dG = df - dtau[:, None]*h - tau[:, None]*dh; dDt = np.einsum('bl,bal->ba', dG, SP) + Ka*np.einsum('bl,bl->b', dG, SPi)[:, None]
    g0 = np.concatenate([Da.real, Da.imag], 1)
    J = np.concatenate([np.concatenate([dX.real, dY.real, dDt.real[:, :, None]], 2), np.concatenate([dX.imag, dY.imag, dDt.imag[:, :, None]], 2)], 1)
    return g0, J

def _J_exact(m, Y, X0, X, sig, n, L):
    z = (Y[:, :n] + 1j*Y[:, n:2*n])*sig; t = Y[:, 2*n:2*n + 1]; Xt = X0 + t*(X - X0); d = X - X0
    g0, J = jac_exact(m, z, Xt[:, :L], Xt[:, L:], d[:, :L], d[:, L:]); J = J.copy(); J[:, :, :2*n] *= sig; return g0, J

def teeth_jac():
    """exact Jacobian vs central finite differences: quintic, and the mirror with instantons inside the cone and past a flop wall"""
    import json as _j; out = {}; rng = np.random.default_rng(12)
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = _j.load(open('cloud_runs/C375_gv.json'))
    cases = [('quintic', FM.MM(np.full((1, 1, 1), 5.0), [50.0], -200), np.array([0.1 + 1.3j])),
             ('mirror_inside', FM.MMIC(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)), 0.25 + 1j*D['tip']*1.2),
             ('mirror_past_wall', FM.MMIC(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)), 0.25 + 1j*D['tip']*0.15)]
    for name, m, z in cases:
        n = m.n; L = 2*n + 2; X = rng.integers(-4, 5, (2, 2*L)).astype(float); X0 = X + rng.normal(0, 0.3, X.shape); sig = np.abs(z.imag).min()
        Y = np.hstack([np.repeat(z.real[None], 2, 0)/sig, np.repeat(z.imag[None], 2, 0)/sig, np.full((2, 1), 0.4)])
        g0, Je = _J_exact(m, Y, X0, X, sig, n, L); e = 1e-6; k = Y.shape[1]; Jf = np.zeros_like(Je)
        for j in range(k):
            E = np.zeros(k); E[j] = e; Jf[:, :, j] = (_g(m, Y + E, X0, X, sig, n, L) - _g(m, Y - E, X0, X, sig, n, L))/(2*e)
        out[name] = float(np.abs(Je - Jf).max()/np.abs(Jf).max()); out[name + '_g0'] = float(np.abs(g0 - _g(m, Y, X0, X, sig, n, L)).max()/np.abs(g0).max())
    return all(v < 1e-5 for v in out.values()), out

def newton_exact(m, f, h, z, iters=40, tol=1e-13):
    """22:50 endgame: Newton in z at FIXED flux with the exact Jacobian (no finite-difference floor near flat points); lstsq step (robust when nearly singular)"""
    n = m.n; z = z.copy(); zero = np.zeros_like(f)
    for _ in range(iters):
        g0, J = jac_exact(m, z, f, h, zero, zero); J = J[:, :, :2*n]
        r = rel_res(m, z, f, h)[0]
        if np.all(r < tol): break
        for b in range(len(z)):
            if not np.isfinite(J[b]).all(): continue
            d = np.linalg.lstsq(J[b], g0[b], rcond=1e-14)[0]; st = d[:n] + 1j*d[n:]; r0 = rel_res(m, z[b:b+1], f[b:b+1], h[b:b+1])[0][0]
            for lam in (1.0, 0.5, 0.25, 0.1, 0.03):   # damping: accept the first fraction that lowers the residual (the undamped jumps diverged)
                zt = z[b] - lam*st; rt = rel_res(m, zt[None], f[b:b+1], h[b:b+1])[0][0]
                if np.isfinite(rt) and rt < r0: z[b] = zt; break
    return z


# ---- C378 full run v2 (D11-D13): through-the-walls model, exact Jacobian, fold/conifold/leap catchers, endgame ladder; every reached path is classified
def endgame(m, X0, X, Y, sig, n, L, rungs=10):
    z = ((Y[:n] + 1j*Y[n:2*n])*sig)[None]; t0 = Y[-1]
    for t in [t0 + (1 - t0)*a for a in np.linspace(0, 1, rungs + 1)[1:]]:
        Xt = X0 + t*(X - X0); zn = newton_exact(m, Xt[None, :L], Xt[None, L:], z, iters=40); rr = rel_res(m, zn, Xt[None, :L], Xt[None, L:])[0][0]
        if not (np.isfinite(rr) and rr < 1e-7): return None, t
        z = zn
    return z[0], 1.0

def classify(m, D, f, h, z, WIN):
    Da, Dt, tP, w, em = m.eqs(z[None], f[None], h[None]); gs = 1/tP[0].imag if tP[0].imag > 0 else np.inf; W0 = abs(w[0])/np.sqrt(abs(em[0]))
    cone = float((z.imag @ D['H'].T).min()); ctl = float(m.control(z[None])[0]); inside = cone >= CONE
    phase = 'original cone' if cone >= 0 else ('neighbour phase' if cone > -10 else 'far phase / runaway')
    controlled = bool(em[0] > 0 and 0 < gs < 1 and ctl < 0.1 and (inside or cone > -10))
    inwin = bool(WIN['W0']['window'][0] <= W0 <= WIN['W0']['window'][1] and WIN['g_s']['window'][0] <= gs <= WIN['g_s']['window'][1])
    return dict(N=float(h @ m._S(f)), gs=float(gs), W0=float(W0), em=float(em[0]), cone=cone, control=ctl, phase=phase, controlled=controlled, in_windows=inwin,
                board=board(W0, gs) if controlled else None)

def layer_pass2(theta, layers, KT=10):
    D = np.load('cloud_runs/C375_mirror.npz'); Gv = json.load(open('cloud_runs/C375_gv.json')); WIN = json.load(open('cloud_runs/C351_windows.json')); global H_W; H_W = D['H']
    m = FM.MMIC(D['kap'], D['c2'], -72, np.array(Gv['Q'], float), np.array(Gv['N'], float)); n = m.n; L = 2*n + 2; tau = 1j/GS_T
    rows, found = [], []; tag = 'up' if layers[0] < layers[-1] else 'down'; pf = PROG.replace('.json', f'_v2_{theta}_{tag}.json')
    for s in layers:
        t0 = time.time(); zs = theta + 1j*s*D['tip']; row = dict(s=s)
        try:
            f, h, N, gr, W0 = anchored_candidates(m, zs, tau, K=60); d = drift(m, f, h, zs, D['H']); sp = np.array([x['speed'] for x in d])
            _, u = np.unique(np.round(sp, 6), return_index=True); u = u[np.argsort(sp[u])][:KT]; f, h = f[u], h[u]
            sig = np.abs(zs.imag).min(); A = system(m, zs, tau); X = np.hstack([f, h]); X0 = X - (np.linalg.pinv(A) @ (A @ X.T)).T
            import os as _o; _o.environ['ARC_PROG'] = pf.replace('.json', '_arc.json'); _o.environ.pop('ARC_RESUME', None)
            z, tm, dn, why, fo = arc(m, A, f, h, zs, loops=3000, dsmax=0.5, dsmin=1e-15)
            Yall = json.load(open(_o.environ['ARC_PROG']))['Y'] if _o.path.exists(_o.environ['ARC_PROG']) else None
            reached = []
            for i in range(len(f)):
                zi = z[i] if dn[i] else None
                if zi is None and Yall is not None: zi, _ = endgame(m, X0[i], X[i], np.array(Yall[i]), sig, n, L)
                if zi is not None: c = classify(m, D, f[i], h[i], zi, WIN); c.update(theta=theta, s=s, f=f[i].tolist(), h=h[i].tolist(), z=[[q.real, q.imag] for q in zi]); reached.append(c)
            found += reached
            row.update(traced=len(f), held_max=float(tm.max()), held_med=float(np.median(tm)), reached=len(reached), controlled=sum(r['controlled'] for r in reached),
                       in_windows=sum(r['in_windows'] for r in reached), phases=[r['phase'] for r in reached])
        except Exception as e: row['error'] = f'{type(e).__name__}: {e}'[:200]
        row['sec'] = round(time.time() - t0, 1); rows.append(row)
        json.dump(dict(theta=theta, direction=tag, rows=rows, reached=len(found), controlled=sum(r['controlled'] for r in found), t=time.strftime('%H:%M:%S')), open(pf, 'w'), indent=1, default=float)
    return dict(theta=theta, direction=tag, layers=rows, found=found)

THETAS2 = (0.125, 0.25, 0.375, 0.625); LAYERS2 = (0.7, 1.0, 1.5, 2.0)
def _job4(a): th, d = a; return layer_pass2(th, LAYERS2 if d > 0 else LAYERS2[::-1])
def run_full2():
    t = time.time(); done, found = [], []; jobs = [(th, d) for th in THETAS2 for d in (1, -1)]
    with Pool(2) as P:
        for r in P.imap_unordered(_job4, jobs):
            done.append({k: v for k, v in r.items() if k != 'found'}); found += r['found']
            json.dump(dict(seconds=round(time.time() - t), passes_done=len(done), of=len(jobs), reached=len(found), controlled=sum(x['controlled'] for x in found),
                           in_windows=sum(x['in_windows'] for x in found), passes=done), open(PROG.replace('.json', '_v2.json'), 'w'), indent=1, default=float)
            print(round(time.time() - t), r['theta'], r['direction'], [(x['s'], round(x.get('held_max', -1), 3), x.get('reached'), x.get('controlled'), x.get('error', '')) for x in r['layers']], flush=True)
    band = [x for x in found if x['controlled'] and x['in_windows']]; verdict = 'PASS' if band else ('PARTIAL' if any(x['controlled'] for x in found) else 'MISS')
    json.dump(dict(verdict=verdict, reached=len(found), controlled=[x for x in found if x['controlled']][:30], band=band, uncontrolled_examples=[{k: v for k, v in x.items() if k not in ('f', 'h', 'z')} for x in found if not x['controlled']][:20],
                   passes=done, seconds=round(time.time() - t)), open('cloud_runs/C378_inverse_flux.json', 'w'), indent=1, default=float)
    print('VERDICT', verdict, 'reached', len(found), 'controlled', sum(x['controlled'] for x in found), 'band', len(band), flush=True)

if __name__ == '__main__' and 'full2' in sys.argv: run_full2()
