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

if __name__ == '__main__':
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
