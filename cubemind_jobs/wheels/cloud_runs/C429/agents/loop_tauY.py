# Task 1: does a string-loop potential (CCQ 0708.1873 eq for extended no-scale; 0805.1029 eq 4.7/5.25) hold a D7 divisor at tau_Y ~ 84?
import sys, numpy as np
sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels'); import fold_board as FB
from scipy.optimize import linprog
c, W = FB.load('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
G = W.GJ[:12]; CR = W.CURVE_ROWS; Ke = W.Ke; lab = [tuple(x) for x in W.lab]; n = G.shape[0]   # rows 11,12 of GJ identical -> drop one (12 independent t)
CRr = CR[:, :12] + np.r_[np.zeros((0,))] if CR.shape[1] == 12 else None
# curve rows act on the 13 j-coords; merge column 12 into 11 since j11, j12 multiply the same class
CRr = CR[:, :12].copy(); CRr[:, 11] += CR[:, 12]
gs, W0, V0 = 0.1065, 3.79, 6.74e4
rng = np.random.default_rng(429); P = []
for _ in range(600):
    lp = linprog(rng.normal(size=n), A_ub=-CRr, b_ub=-1e-2*np.ones(len(CRr)), bounds=[(-60, 60)]*n, method='highs')
    if lp.status == 0: P.append(lp.x)
P = np.array(P); S = list(P)
for _ in range(6000):
    k = rng.integers(1, 5); w = rng.dirichlet(np.ones(k)); S.append(w @ P[rng.choice(len(P), k)])
S = np.array(S); S = S[(S @ CRr.T > 0).all(1)]
kap = np.einsum('ai,bj,ck,ijk->abc', G, G, G, Ke)
def geo(t):
    J = t @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); V = J @ KJ / 6; return J, 0.5*KJ, V
def scale(t):
    J, tau, V = geo(t); return t*(V0/V)**(1/3)
def Keff(t, Y):
    J, tau, V = geo(t); M = np.einsum('abc,c->ab', kap, t); tb = G @ tau     # basis tau
    Gt = -M/V + 2*np.outer(tb, tb)/V**2
    gY = G @ (Ke[Y] @ J)                                                      # d tau_Y / d t
    return 1/(gY @ np.linalg.solve(Gt, gY)), np.linalg.solve(Gt, gY), tau, V, J
pts = np.array([scale(t) for t in S]); taus = np.array([geo(t)[1] for t in pts])
pos = [i for i in range(len(lab)) if (taus[:, i] > 0).all()]
out = []
for Y in pos:
    win = np.where((taus[:, Y] >= 79) & (taus[:, Y] <= 89))[0]
    if len(win) == 0: continue
    rows = []
    for w_ in win[:40]:
        t0 = pts[w_]; K0, d, tau, V, J = Keff(t0, Y)
        # flow along metric gradient of tau_Y at fixed V: track K_eff(tau_Y), t_cap(tau_Y) with each intersecting partner
        tr = []
        for sgn in (-1, 1):
            t = t0.copy()
            for _ in range(14):
                _, d_, tau_, _, _ = Keff(t, Y); dt = d_*(tau_[Y]*0.04*sgn)/(G @ (Ke[Y] @ (t @ G)) @ d_)
                t = scale(t + dt)
                if not (t @ CRr.T > 0).all(): break
                Kv, _, tau_, _, J_ = Keff(t, Y); capv = np.array([Ke[Y, o] @ J_ for o in range(len(lab))])
                tr.append((tau_[Y], Kv, capv))
        Kv, _, tau_, _, J_ = Keff(t0, Y); tr.append((tau_[Y], Kv, np.array([Ke[Y, o] @ J_ for o in range(len(lab))])))
        tr.sort(key=lambda x: x[0])
        if len(tr) < 8: continue
        lt = np.log([x[0] for x in tr]); lK = np.log([x[1] for x in tr]); p = -np.polyfit(lt, lK, 1)[0]
        caps = np.array([x[2] for x in tr]); qs = {}
        for o in range(len(lab)):
            if o != Y and (caps[:, o] > 1e-6).all(): qs[o] = (np.polyfit(lt, np.log(caps[:, o]), 1)[0], np.exp(np.interp(np.log(84), lt, np.log(caps[:, o]))))
        Kat = np.exp(np.interp(np.log(84), lt, lK)) if lt.min() < np.log(84) < lt.max() else K0
        rows.append((p, Kat, qs, K0*84**2, K0*V0*np.sqrt(84)))
    if rows: out.append((Y, len(win), rows))
print('gs W0 Vol', gs, W0, V0)
summary = []
for Y, nw, rows in out:
    ps = np.array([r[0] for r in rows]); fib = np.array([r[3] for r in rows]); bu = np.array([r[4] for r in rows])
    # required winding coefficient for a minimum at tau=84: V = W0^2/V^2 [ gs^2 C_KK^2 K(tau) - 2 C_W/(V t_cap(tau)) ],  K~tau^-p, t_cap~tau^q
    # dV/dtau = 0 -> C_W/C_KK^2 = p gs^2 K(84) V t_cap(84) / (2 q)  (needs q>0 to bind against KK repulsion; minimum if p > -q... checked numerically)
    req = []
    for r in rows:
        p, Kat, qs = r[0], r[1], r[2]
        for o, (q, cap) in qs.items():
            if q > 0.05 and p > 0:
                # V(tau) = a tau^-p - b tau^-q  with a = gs^2 C_KK^2 K84 84^p, b = 2 C_W 84^q/(V cap): stationary at 84 iff a p = b q (in those units); minimum iff p > q
                ratio = p*gs**2*Kat*V0*cap/(2*q); req.append((ratio, p > q, o, q))
    good = [x for x in req if x[1]]
    rr = np.array([x[0] for x in good]) if good else np.array([np.nan])
    summary.append((lab[Y], nw, np.median(ps), np.median(fib), np.median(bu), len(good), np.nanmin(rr), np.nanmedian(rr), np.nanmax(rr)))
print('divisor  nwin  p(K~tau^-p)  K*tau^2  K*V*sqrt(tau)  n(partner,minimum)  C_W/C_KK^2 [min, median, max]')
for s in summary: print(s[0], s[1], f'{s[2]:.2f} {s[3]:.3g} {s[4]:.3g} {s[5]}  {s[6]:.3g} {s[7]:.3g} {s[8]:.3g}')
# natural window: C_W/C_KK^2 in [0.1,10]
nat = [s for s in summary if s[5] and s[6] <= 10 and s[8] >= 0.1]
print('divisors with a natural-coefficient loop minimum at 84 (some partner, ratio in [0.1,10]):', [s[0] for s in nat])
# control: pure K3-fibre toy V = sqrt(t1) t2 : K = 1/tau^2, t_cap ~ sqrt(tau) -> CCQ 5.25: tau^{3/2} = 4 A V / B
A = gs**2; B_needed = 4*A*V0/84**1.5; print('control fibre toy: B/A needed', 4*V0/84**1.5, ' => C_W/C_KK^2 =', B_needed/2, '(B = 2 C_W, sqrt(lambda)=1)')
print('--- (4,-1) partner detail: partner, q (t_cap~tau^q), t_cap(84), C_W/C_KK^2 needed')
Y4 = lab.index((4, -1))
for Y, nw, rows in out:
    if Y != Y4: continue
    agg = {}
    for r in rows:
        for o, (q, cap) in r[2].items():
            if q > 0.05 and r[0] > q: agg.setdefault(o, []).append((q, cap, r[0]*gs**2*r[1]*V0*cap/(2*q)))
    for o, v in agg.items():
        v = np.array(v); print(lab[o], 'n', len(v), 'q %.2f' % np.median(v[:, 0]), 't_cap %.3g' % np.median(v[:, 1]), 'ratio %.3g [%.3g, %.3g]' % (np.median(v[:, 2]), v[:, 2].min(), v[:, 2].max()))
    # numeric check of the minimum on one trajectory: V(tau) = gs^2 K(tau) - 2 r / (Vol t_cap(tau)) with r from the median partner
# sensitivity: tau_min as function of the ratio for a fibre-type (p=2, q=1/2): tau ∝ ratio^(-2/3)
for rat in (0.3, 1, 2, 4.28, 10): print('ratio', rat, '-> tau_min (scaled from 84 at 4.28):', 84*(rat/4.28)**(-2/3))
print('fraction of log-uniform ratio in [0.1,10] landing tau in [79,89]:', (np.log((89/84)**1.5) - np.log((79/84)**1.5))/np.log(100))
