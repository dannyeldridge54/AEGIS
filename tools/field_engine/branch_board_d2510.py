"""D2510: four branches on one board, fitter + independent tester (PREREG_D2510)."""
import json, math, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import shapes
LAM = 0.063298; RHO = complex(0.5, math.sqrt(3)/2)
ug = np.linspace(math.log(0.95), math.log(400.0), 6000)
E15 = np.array([shapes.E(complex(0.5, math.exp(u)), 1.5) for u in ug]); E2 = np.array([shapes.E(complex(0.5, math.exp(u)), 2.0) for u in ug])
E15r, E2r = shapes.E(RHO, 1.5), shapes.E(RHO, 2.0)
dl = lambda arr: np.gradient(np.log(arr), ug)                      # d ln E / d ln y = y d_y ln E
V = {'a': (4/9)*dl(E15)**2, 'c': (1/4)*dl(E2)**2}
e = LAM*(E2 - E2r); V['b'] = e/(1 + e); V['d'] = V['a']
Efun = {'a': (E15, E15r), 'd': (E15, E15r), 'b': (E2, E2r), 'c': (E2, E2r)}
def fitter(Varr):
    S = CubicSpline(ug, Varr); V0 = lambda u: float(S(u)); V1 = lambda u: float(S(u, 1)); V2 = lambda u: float(S(u, 2))
    eps = lambda u: 0.5*(2*V1(u)**2)/V0(u)**2                    # V_phi = sqrt2 V_u
    eta = lambda u: 2*V2(u)/V0(u)
    lo = ug[5]; grid = np.linspace(lo, ug[-200], 4000); ev = [eps(u) for u in grid]
    i = next(k for k in range(len(grid) - 1, 0, -1) if ev[k-1] >= 1 and ev[k] < 1) if any(x >= 1 for x in ev) else None
    uend = brentq(lambda u: eps(u) - 1, grid[i-1], grid[i]) if i else None
    if uend is None: return None
    N = lambda u: quad(lambda v: V0(v)/(2*V1(v)), uend, u, limit=400)[0]
    out = {'y_end': math.exp(uend)}
    for Ns in (50, 55, 70):
        u = brentq(lambda v: N(v) - Ns, uend + 1e-4, ug[-300]); out[f'N{Ns}'] = dict(y=math.exp(u), n_s=1 - 6*eps(u) + 2*eta(u), r=16*eps(u))
    return out
def tester(Varr, y70):
    S = CubicSpline(ug, Varr); R2 = math.sqrt(2)
    def rhs(N, Y):
        phi, p = Y; u = R2*phi; Vv = float(S(u)); Vp = R2*float(S(u, 1)); ep = 0.5*p*p
        return [p, -(3 - ep)*(p + Vp/Vv)]
    u0 = math.log(y70); Vv = float(S(u0)); p0 = -R2*float(S(u0, 1))/Vv
    def end(N, Y): return 0.5*Y[1]**2 - 1
    end.terminal = True; end.direction = 1
    sol = solve_ivp(rhs, [0, 5000], [u0/R2, p0], method='LSODA', rtol=1e-10, atol=1e-12, dense_output=True, events=[end])
    Ne = sol.t_events[0][0]; eps1 = lambda N: 0.5*sol.sol(N)[1]**2; out = {}
    for Ns in (50, 55):
        N = Ne - Ns; d = 1e-3; e1 = eps1(N); e2 = (math.log(eps1(N + d)) - math.log(eps1(N - d)))/(2*d)
        out[f'N{Ns}'] = dict(y=math.exp(R2*sol.sol(N)[0]), n_s=1 - 2*e1 - e2, r=16*e1)
    return out
board = {}
for b in ('a', 'b', 'c', 'd'):
    f = fitter(V[b]); t = tester(V[b], f['N70']['y']); ok = all(abs(f[N]['n_s'] - t[N]['n_s']) < 1e-3 and abs(f[N]['r']/t[N]['r'] - 1) < 0.05 for N in ('N50', 'N55'))
    row = dict(fit=f, test=t, R1_valid=ok)
    row['pull_SPA_N50_test'] = (t['N50']['n_s'] - 0.9684)/0.0030; row['pull_SPADESI_N50_test'] = (t['N50']['n_s'] - 0.9728)/0.0027
    E_, Er = Efun[b]
    def ns55(C):
        try: r_ = fitter(V[b]*(1 + C*(E_ - Er)))
        except Exception: return None
        return (r_['N55']['n_s'] - 0.9684) if r_ else None
    Cmax = 0.3/float(np.interp(math.log(f['N55']['y']), ug, E_ - Er))
    try:
        base = ns55(0.0); bracket = None
        for sg in (1, -1):
            prev = (0.0, base)
            for C_ in [sg*Cmax*10**(-k/4) for k in range(40, -1, -1)]:
                v_ = ns55(C_)
                if v_ is None: break
                if v_*prev[1] < 0: bracket = (prev[0], C_); break
                prev = (C_, v_)
            if bracket: break
        if not bracket: raise ValueError('no tilt of this form reaches n_s = 0.9684 at N* = 55 (base %.5f)' % (base + 0.9684))
        C = brentq(ns55, min(bracket), max(bracket), xtol=1e-16); ft = fitter(V[b]*(1 + C*(E_ - Er))); tt = tester(V[b]*(1 + C*(E_ - Er)), ft['N70']['y'])
        row['R2'] = dict(C=C, n_s_fit=ft['N55']['n_s'], r_fit=ft['N55']['r'], n_s_test=tt['N55']['n_s'], r_test=tt['N55']['r'], y55=ft['N55']['y'],
                         valid=abs(ft['N55']['n_s'] - tt['N55']['n_s']) < 1e-3 and abs(ft['N55']['r']/tt['N55']['r'] - 1) < 0.05)
    except Exception as ex: row['R2'] = dict(error=str(ex)[:200])
    board[b] = row; print(b, json.dumps({k: row[k] for k in ('R1_valid', 'pull_SPA_N50_test', 'pull_SPADESI_N50_test', 'R2')}, default=float), flush=True)
cited = {   # R3-R8, fixed in the lock: PASS / OPEN / FAIL with sources
 'R3_switch_on':      {'a': 'PASS (D2454)', 'b': 'FAIL (D2468, D2481)', 'c': 'FAIL (D2468, D2481)', 'd': 'PASS (D2454, D2509)'},
 'R4_visible_Dterm':  {'a': 'OPEN (visible sector unspecified)', 'b': 'PASS (D2489, D2494)', 'c': 'FAIL at v4 scale (D2493)', 'd': 'PASS (absent, D2509)'},
 'R5_function_origin':{'a': 'PASS (D2496, D2501)', 'b': 'OPEN (postulate, D2495)', 'c': 'OPEN (postulate, D2495)', 'd': 'PASS (D2496, D2501)'},
 'R6_SUSY_at_rho':    {'a': 'OPEN', 'b': 'PASS (D2483)', 'c': 'PASS (D2483)', 'd': 'OPEN (not singled out, D2509)'},
 'R7_control_at_rho': {'a': 'OPEN (F-theory route, D2497)', 'b': 'OPEN (S value, D2490)', 'c': 'OPEN (S value, D2490)', 'd': 'OPEN (F-theory route, D2497)'},
 'R8_three_families': {'a': 'OPEN', 'b': 'PASS (Z6 class, D2453)', 'c': 'PASS (Z6 class, D2453)', 'd': 'PASS (toy, D2509; tadpoles open)'}}
tally = {b: {k: sum(1 for r in cited.values() if r[b].startswith(k)) for k in ('PASS', 'OPEN', 'FAIL')} for b in board}
var = {'R1_n_s_N50_spread': max(board[b]['test']['N50']['n_s'] for b in board) - min(board[b]['test']['N50']['n_s'] for b in board),
       'R1_r_N50_ratio_max_min': max(board[b]['test']['N50']['r'] for b in board)/min(board[b]['test']['N50']['r'] for b in board),
       'R2_r_matched_ratio_max_min': (max(board[b]['R2'].get('r_fit', float('nan')) for b in board)/min(board[b]['R2'].get('r_fit', float('nan')) for b in board))}
missing = [k for k, r in cited.items() if all(v.startswith('OPEN') for v in r.values())]
out = dict(board=board, cited=cited, tally=tally, variance=var, missing_for_all=missing)
json.dump(out, open('field_tests/results/d2510_branch_board.json', 'w'), indent=1, default=float)
print(json.dumps(dict(tally=tally, variance=var, missing=missing), indent=1, default=float))
