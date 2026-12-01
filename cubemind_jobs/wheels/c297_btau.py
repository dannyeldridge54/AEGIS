"""C297 (PREREG_C297_B_TAU): y_b/y_tau at M_PS from the measured M_Z values; SM to M_S, MSSM (tan beta matching) to M_PS. One loop (+ two-loop gauge cross-check)."""
import math, json
from scipy.integrate import solve_ivp
R = json.load(open('data_registry.json')); g_ = lambda k: R[k][0]
MZ, MS, MPS, TB = 91.1876, 1.6429118404e10, 1.988892365273285e15, 1.098114308544781
a3 = 0.118; ainv = 127.95; s2 = 0.2312
g1 = math.sqrt(5/3)*math.sqrt(4*math.pi/ainv/(1 - s2)); g2 = math.sqrt(4*math.pi/ainv/s2); g3 = math.sqrt(4*math.pi*a3)
def rhs(model, two):
    bSM, bMS = (41/10, -19/6, -7), (33/5, 1, -3)
    B2SM = ((199/50, 27/10, 44/5), (9/10, 35/6, 12), (11/10, 9/2, -26)); B2MS = ((199/25, 27/5, 88/5), (9/5, 25, 24), (11/5, 9, 14))
    def f(t, y):
        G = y[:3]; yt, yb, yl = y[3:]; k = 1/(16*math.pi**2); g1, g2, g3 = G
        b, B2 = (bSM, B2SM) if model == 'SM' else (bMS, B2MS)
        dg = [k*b[i]*G[i]**3 + (k*k*G[i]**3*sum(B2[i][j]*G[j]**2 for j in range(3)) if two else 0) for i in range(3)]
        if model == 'SM':
            Y2 = 3*yt**2 + 3*yb**2 + yl**2
            dt = yt*(1.5*yt**2 - 1.5*yb**2 + Y2 - 17/20*g1**2 - 9/4*g2**2 - 8*g3**2); db = yb*(1.5*yb**2 - 1.5*yt**2 + Y2 - 1/4*g1**2 - 9/4*g2**2 - 8*g3**2)
            dl = yl*(1.5*yl**2 + Y2 - 9/4*g1**2 - 9/4*g2**2)
        else:
            dt = yt*(6*yt**2 + yb**2 - 13/15*g1**2 - 3*g2**2 - 16/3*g3**2); db = yb*(6*yb**2 + yt**2 + yl**2 - 7/15*g1**2 - 3*g2**2 - 16/3*g3**2)
            dl = yl*(4*yl**2 + 3*yb**2 - 9/5*g1**2 - 3*g2**2)
        return dg + [k*dt, k*db, k*dl]
    return f
def run(two=False, tb=TB):
    y0 = [g1, g2, g3, g_('y_t'), g_('y_b'), g_('y_tau')]
    a = solve_ivp(rhs('SM', two), (math.log(MZ), math.log(MS)), y0, rtol=1e-9, atol=1e-12).y[:, -1]
    sb, cb = tb/math.sqrt(1 + tb*tb), 1/math.sqrt(1 + tb*tb); a = list(a[:3]) + [a[3]/sb, a[4]/cb, a[5]/cb]
    b = solve_ivp(rhs('MSSM', two), (math.log(MS), math.log(MPS)), a, rtol=1e-9, atol=1e-12).y[:, -1]
    return dict(R=b[4]/b[5], yt=b[3], yb=b[4], ytau=b[5], alpha_inv=[4*math.pi/x**2 for x in b[:3]])
one = run(False); two = run(True); lnR = math.log(one['R'])
out = dict(lock='PREREG_C297_B_TAU', one_loop=one, two_loop_gauge=two, lnR=lnR, light='IN' if abs(lnR) <= 0.10 else ('EDGE' if abs(lnR) <= 0.25 else 'OUT'),
           tanb_scan={tb: round(run(False, tb)['R'], 4) for tb in (1.1, 2, 5, 10, 30, 50)})
json.dump(out, open('cloud_runs/C297_btau.json', 'w'), indent=1); print(json.dumps(out, indent=1))
