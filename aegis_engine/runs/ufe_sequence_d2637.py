import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'tools/seed'))
import mh
out = {}
# ---------------- U13
def run1(mu, l0=mh.Y0[4]):
    k = mh.k
    def b(t, y):
        gp, g, g3, yt, l = y; g1s = 5/3*gp*gp
        dg = [math.sqrt(3/5)*(math.sqrt(g1s))**3*k*41/10, g**3*k*(-19/6), g3**3*k*(-7)]
        dyt = k*yt*(9/2*yt*yt - 8*g3*g3 - 9/4*g*g - 17/12*gp*gp)
        dl = k*(24*l*l - 6*yt**4 + 3/8*(2*g**4 + (g*g + gp*gp)**2) + l*(12*yt*yt - 9*g*g - 3*gp*gp))
        return dg + [dyt, dl]
    return solve_ivp(b, (math.log(mh.MT), math.log(mu)), mh.Y0[:4] + [l0], rtol=1e-10, atol=1e-12).y[:, -1]
def bdy_v1(y, tb, X): return mh.lam_bdy(y, tb, -X*tb)          # tool as written: xt = -c/tb -> c = -X tb gives xt = X
def bdy_v2(y, tb, X):
    gp, g, g3, yt, l = y; c2b = (1 - tb*tb)/(1 + tb*tb); return (g*g + gp*gp)/8*c2b**2 + 3*yt**4/(16*math.pi**2)*(X*X - X**4/12)
def solve_tb(y, f, X):
    g = lambda tb: f(y, tb, X) - y[4]
    try: return brentq(g, 1.0001, 60)
    except ValueError: return None
U13 = []
for MS in (2.72e12, 1e13, 1e14, 9.93e14):
    y2 = mh.run(MS); y1 = run1(MS); row = dict(M_S=MS, lam_SM_2loopish=float(y2[4]), lam_SM_1loop=float(y1[4]))
    for X in (0.0, math.sqrt(6), 3.5):
        row[f'X={X:.2f}'] = dict(V1_tool=solve_tb(y2, bdy_v1, X), V2_consistent=solve_tb(y2, bdy_v2, X), V3_consistent_1loop=solve_tb(y1, bdy_v2, X),
                                 thr_V1=float(bdy_v1(y2, 1e9, X)), thr_V2=float(bdy_v2(y2, 1e9, X)))
    U13.append(row)
out['U13'] = U13
# ---------------- U17
mN = 0.93827; v = [0.1200/0.02237*mN*28/11, 0.11933/0.02242*mN*28/11, 12.8]
m = float(np.median(v)); out['U17'] = dict(V1_planck18=v[0], V2_planck18_bao=v[1], V3_record=v[2], median=m, spread=max(abs(x - m) for x in v)/m, verdict='TRIANGULATED' if max(abs(x - m) for x in v)/m <= 0.01 else 'SPLIT')
# ---------------- U20
def run_as(a0, mu0, mu1, nf):
    b0 = 11 - 2*nf/3; b1 = 102 - 38*nf/3
    f = lambda t, a: [-(b0*a[0]**2/(4*math.pi) + b1*a[0]**3/(16*math.pi**2))*2]   # d a / d ln mu
    return solve_ivp(f, (math.log(mu0), math.log(mu1)), [a0], rtol=1e-12, atol=1e-14).y[0, -1]
def lam3(asMZ):
    a = run_as(asMZ, 91.1876, 4.18, 5); a = run_as(a, 4.18, 1.27, 4); mu = 1.27; nf = 3
    b0 = 11 - 2*nf/3; b1 = 102 - 38*nf/3
    # two-loop Lambda (MSbar): 1/(a b0/4pi) ... solve a(mu) = 4pi/(b0 L) [1 - b1 ln L/(b0^2 L)], L = ln(mu^2/Lambda^2)
    def a2(Lam): L = math.log(mu*mu/(Lam*Lam)); return 4*math.pi/(b0*L)*(1 - b1*math.log(L)/(b0*b0*L))
    return brentq(lambda Lam: a2(Lam) - a, 0.05, 0.9)
L1, L2, L3 = lam3(0.1177), lam3(0.1180), 0.343
ml = float(np.median([L1, L2, L3])); sp = max(abs(x - ml) for x in (L1, L2, L3))/ml
out['U20'] = dict(Lambda3_V1_UFE=L1, Lambda3_V2_PDG=L2, Lambda3_V3_FLAG=L3, median=ml, spread=sp, verdict='TRIANGULATED' if sp <= 0.05 else 'SPLIT',
                  m_p_from_UFE=2.735*L1*1000, m_p_light=('IN' if abs(2.735*L1*1000 - 938.27) <= 2.735*0.012*1000 else 'OUT'), note='m_p/Lambda3 = 2.735 is lattice input')
# ---------------- U21
cy = json.load(open(os.path.join(ROOT, 'geometry/cy_index_v2.json')))['by_hash']; cands = []
for h, s in cy.items():
    if s.get('P2') and s.get('hodge') and s['chi'] in (12, 16, 18, 20, -12, -16, -18, -20):
        h11, h21 = s['hodge']; chi2 = 2*(h11 - h21)
        cands.append(dict(hash=h, chi=s['chi'], hodge=[h11, h21], V2_chi_consistent=chi2 == s['chi'], V3_jacobian='not stored', weights=s['weights'], d=s['d'], dist_to_20=abs(abs(s['chi']) - 20), source=s.get('hodge_source')))
cands.sort(key=lambda c: (c['dist_to_20'], c['hodge'][0] + c['hodge'][1]))
out['U21'] = dict(n=len(cands), consistent=sum(c['V2_chi_consistent'] for c in cands), top=cands[:10])
out['empty_wheels'] = {'U2': 'species-scale derivation of V = V_inf |grad ln E|^2', 'U5': 'beta from K(T_b, X)', 'U12': 'magnetised-D7 Kahler metric for Z', 'U15': 'del Pezzo hidden stack', 'U16': 'family corrections to rank-1 Yukawa', 'U18': 'dark-energy carrier field', 'U21-L3': 'MSSM stack room on the candidates'}
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2637_ufe_sequence.json'), 'w'), indent=1, default=str)
for r in U13: print('U13', f"{r['M_S']:.2e}", 'lamSM %.4f (1L %.4f)' % (r['lam_SM_2loopish'], r['lam_SM_1loop']), {k: v for k, v in r.items() if k.startswith('X=')})
print('U17', out['U17']); print('U20', out['U20']); print('U21', out['U21']['n'], 'chi-consistent', out['U21']['consistent']); [print('  ', c['hash'], c['chi'], c['hodge'], c['V2_chi_consistent'], c['weights']) for c in out['U21']['top']]
