"""C379 arm C: perturbatively flat vacua (Demirtas-Kim-McAllister-Moritz 2019) on the C375 mirror (43 toric moduli, 46 degree-one lines).
Our convention W = (f - tau h).S.Pi, Pi = (1, z, F0, F_a), F = -kappa zzz/6 + A zz/2 + b z + xi  (A = (kappa_aab mod 2)/2, b = c2/24).
DKMM fluxes in this convention: f_X = (0, M), f_F = (b.M, A.M), h_F = (0, K), h_X = 0 (the overall sign is immaterial).
Conditions: N_ab = kappa_abc M^c invertible; p = N^-1 K strictly inside the Kahler cone; K.p = 0; A.M and b.M integral; tadpole 1..88.
Construction: integer p in the cone; M in the kappa(p,p,.)-orthogonal sublattice, where -kappa(M,M,p) is positive definite (Hodge index) -> LLL gives small-tadpole M;
K = kappa(M,p,.) is then integral and K.p = kappa(M,p,p) = 0 automatically."""
import json, numpy as np, itertools, math
from fpylll import IntegerMatrix, LLL
import fluxmm as FM

def load():
    D = np.load('cloud_runs/C375_mirror.npz'); G = json.load(open('cloud_runs/C375_gv.json'))
    m = FM.MMI(D['kap'], D['c2'], -72, np.array(G['Q'], float), np.array(G['N'], float)); m0 = FM.MM(D['kap'], D['c2'], -72); return D, m, m0

def fluxes(m, M, K):
    n = m.n; L = 2*n + 2; f = np.zeros(L); h = np.zeros(L)
    f[n + 2:] = M; f[0] = m.b @ M; f[1:n + 1] = m.A @ M          # f_X pairs with (1, z)?  -- set below by the convention check
    h[1:n + 1] = K
    return f, h

def flux_conv(m, M, K, variant):
    """the four sign/slot variants of the DKMM map into our S-pairing; the right one makes D_a W vanish identically along z = p tau (checked numerically)"""
    n = m.n; L = 2*n + 2; f = np.zeros(L); h = np.zeros(L); sF, sK = variant
    # X-slots: 0 (X^0), 1..n (X^a); F-slots: n+1 (F_0), n+2.. (F_a).  f.S.Pi = f_X.F - f_F.X
    f[n + 2:] = 0; f[1:n + 1] = M                  # f_X along a: pairs with F_a  (M^a F_a)
    f[n + 1] = sF*(m.b @ M); f[n + 2:] = sF*(m.A @ M)   # f_F: pairs with X (b.M X^0 + (A M)_a X^a)
    h[n + 2:] = sK*K                               # h_F: pairs with X^a  (K_a z^a)
    return f, h

def flat_check(m0, f, h, p, taus=(1.1j + 0.3, 2.3j - 0.2, 0.7j + 0.1)):
    """perturbative model (no instantons): D_a W along z = p tau must vanish identically, W too"""
    worst = 0.0
    for tau in taus:
        z = (p*tau)[None]; Pi, dPi = m0.parts(z); SP = m0._S(Pi)[0]; G = f - tau*h; W = G @ SP
        SdP = m0._S(dPi)[0]; em = 1j*np.vdot(Pi[0], SP); Ka = -(1j*(SdP @ np.conj(Pi[0])))/em; Da = SdP @ G + Ka*W
        sc = float(np.abs(G)@np.abs(SP)); scd = float((np.abs(SdP)@np.abs(G)).max())   # fix: scale by the size of the pieces (f.S.Pi itself vanishes on the flat direction)
        worst = max(worst, float(np.abs(Da).max()/max(scd, 1e-30)), float(abs(W)/max(sc, 1e-30)))
    return worst

def search(p, D, m, m0, nsol=40):
    n = m.n; kap = m.k; Qp = np.einsum('abc,c->ab', kap, p); v = Qp @ p      # kappa(p,p,.)
    # integer basis of {M : v.M = 0} (LLL on [v*big | I])
    big = 10**12; B = IntegerMatrix.from_matrix([[int(round(v[i]))*big] + [1 if j == i else 0 for j in range(n)] for i in range(n)]); LLL.reduction(B)
    Kb = np.array([[B[i, j] for j in range(n + 1)] for i in range(n)]); Kb = Kb[Kb[:, 0] == 0][:, 1:].astype(float)   # n-1 basis vectors
    G = -(Kb @ Qp @ Kb.T); w, V = np.linalg.eigh(G)
    if w.min() <= 0: return dict(error='form not positive on the slice (p not inside the cone?)', min_eig=float(w.min()))
    Lb = V*np.sqrt(w); sc = 1e4/np.sqrt(w.min()); M_ = IntegerMatrix.from_matrix([[int(x) for x in r] for r in np.rint(Lb*sc).astype(object)])
    U = IntegerMatrix.identity(len(Kb)); LLL.reduction(M_, U); Ua = np.array([[U[i, j] for j in range(len(Kb))] for i in range(len(Kb))], float)
    cands = [u @ Kb for u in Ua] ; cands += [ (Ua[i] + s*Ua[j]) @ Kb for i, j in itertools.combinations(range(min(15, len(Ua))), 2) for s in (1, -1)]
    out = []
    for M in cands:
        M = np.rint(M)
        if not M.any(): continue
        K = np.einsum('abc,b,c->a', kap, M, p); Nab = np.einsum('abc,c->ab', kap, M)
        tad2 = -M @ K   # = -kappa(M,M,p) > 0 on the slice;  DKMM tadpole = -M.K/2
        if not (0 < tad2/2 <= 88): continue
        if abs(np.linalg.det(Nab)) < 1e-9 and np.linalg.matrix_rank(Nab) < n: continue
        intA = np.allclose(m.A @ M, np.round(m.A @ M)); intb = abs(m.b @ M - round(m.b @ M)) < 1e-9
        out.append(dict(M=M.astype(int).tolist(), K=K.astype(int).tolist(), tadpole=float(tad2/2), Nrank=int(np.linalg.matrix_rank(Nab)), int_A=bool(intA), int_b=bool(intb)))
    out.sort(key=lambda d: d['tadpole']); return dict(found=out[:nsol], n_raw=len(cands))

def racetrack(m, f, h, p, D, Im_range=(0.5, 60)):
    """along z = p tau the perturbative W vanishes; the instantons leave W(tau). Solve d_tau W_eff = 0 (DKMM: D_tau W ~ d_tau W when W is small); tau on a grid, then Newton"""
    def W(tau):
        Pi, _ = m.parts((p*tau)[None]); return (f - tau*h) @ m._S(Pi)[0]
    def dW(tau, e=1e-6): return (W(tau + e) - W(tau - e))/(2*e)
    best = None
    for re in np.linspace(-0.5, 0.5, 11):
        for im in np.geomspace(*Im_range, 40):
            t = complex(re, im)
            for _ in range(40):
                d1 = dW(t); d2 = (dW(t + 1e-5) - dW(t - 1e-5))/2e-5
                if not np.isfinite(d1) or d2 == 0: break
                t = t - d1/d2
                if t.imag <= 0.2: break
            if t.imag > 0.2 and np.isfinite(dW(t)) and abs(dW(t)) < 1e-10*max(abs(W(t)), 1e-300):
                z = p*t; Pi, _ = m.parts(z[None]); em = (1j*np.vdot(Pi[0], m._S(Pi)[0])).real
                if em > 0:
                    W0 = abs(W(t))/math.sqrt(em); cand = dict(tau=[t.real, t.imag], gs=1/t.imag, W0=float(W0), cone=float((D['H'] @ z.imag).min()), inst=float(m.inst_size(z[None])[0]))
                    if best is None or cand['gs'] > best['gs']: best = cand
    return best

def teeth():
    """(1) a variant of the flux map makes D_a W vanish identically along z = p tau (to 1e-10) for a found (M, K, p); (2) the racetrack on a hand two-term superpotential
    W = A e^{2 pi i a t} - B e^{2 pi i b t} gives Im t = log(B b/(A a))/(2 pi (b - a))"""
    D, m, m0 = load(); p = np.array(json.load(open('cloud_runs/C379_pfv_p.json'))['p'], float); ok_flat = None; var = None; r = {}
    n = m.n; Qp = np.einsum('abc,c->ab', m.k, p); v = Qp @ p
    B = IntegerMatrix.from_matrix([[int(round(v[i]))*10**12] + [1 if j == i else 0 for j in range(n)] for i in range(n)]); LLL.reduction(B)
    Kb = np.array([[B[i, j] for j in range(n + 1)] for i in range(n)]); Kb = Kb[Kb[:, 0] == 0][:, 1:].astype(float)
    if len(Kb):
        M = Kb[0]; K = np.einsum('abc,b,c->a', m.k, M, p)
        for v in itertools.product((1, -1), (1, -1)):
            f, h = flux_conv(m0, M, K, v); w = flat_check(m0, f, h, p)
            if w < 1e-10: ok_flat, var = w, v; break
    A, B, a, b = 2.0, 3.0, 1.0, 1.5; Wf = lambda t: A*np.exp(2j*np.pi*a*t) - B*np.exp(2j*np.pi*b*t)
    dWf = lambda t: 2j*np.pi*(a*A*np.exp(2j*np.pi*a*t) - b*B*np.exp(2j*np.pi*b*t))
    t = 0.3j
    for _ in range(60): t = t - dWf(t)/((dWf(t + 1e-6) - dWf(t - 1e-6))/2e-6)
    exact = math.log(B*b/(A*a))/(2*math.pi*(b - a)); ok_rt = abs(t.imag - exact) < 1e-8
    return bool(ok_flat is not None and ok_rt), dict(flat_variant=var, flat_residual=ok_flat, racetrack_im=t.imag, exact=exact, n_found=len(r.get('found', [])), search=r.get('error'))
