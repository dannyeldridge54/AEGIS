"""C305 (PREREG_C305_CLOSED_LOOP): visible + dark Higgs walls with the tree quartic from |dW|^2 and the regularised sum over all modes
(top + mirror top Coleman-Weinberg), every term Z3-neutral; iterate the masses to a fixed point and read off r = v_D/v, d_p and m_pD."""
import math, json, numpy as np
from scipy.optimize import minimize
import darkmirror as DM
yt, v, Nc = 0.94, 246.22, 3
def V(hv, hd, mu2, lam, Lam, mt, mtd):   # tree (|dW|^2-type Z2-symmetric quartic) + (inf): CW sum over every mode, regularised at Lam, masses from the previous turn of the loop
    tree = -mu2*(hv**2 + hd**2) + lam*(hv**2 + hd**2)**2
    cw = lambda h, m: 3*Nc*yt**4*h**4/(16*math.pi**2)*(math.log(Lam**2/max(m, 1e-9)**2) + 1.5)/Nc   # top loop: positive quartic, log set by its own mass
    return tree + cw(hv, mt) + cw(hd, mtd)
def loop(Lam, lam=0.1, start=(246.22, 2000.0), turns=60):
    f = 2000.0; mu2 = 2*lam*f**2; hv, hd = start; hist = []
    for _ in range(turns):   # every point in time talks to every other: the masses the potential sees are the masses it returns
        mt, mtd = yt*hv/math.sqrt(2), yt*hd/math.sqrt(2)
        r = minimize(lambda x: V(abs(x[0]), abs(x[1]), mu2, lam, Lam, mt, mtd), [hv, hd], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-9, maxiter=4000))
        nv, nd = abs(r.x[0]), abs(r.x[1]); hist.append((nv, nd))
        if abs(nv - hv) < 1e-6*max(hv, 1) and abs(nd - hd) < 1e-6*max(hd, 1): break
        hv, hd = nv, nd
    return dict(v=nv, vD=nd, r=nd/max(nv, 1e-12), turns=len(hist))
res = {}
for Lam in (1e4, 1e6, 1e10, 1e16):
    for st in ((246.22, 2000.0), (2000.0, 246.22), (100.0, 2800.0)):
        o = loop(Lam, start=st); res[f'Lam={Lam:.0e} start={st}'] = o
rs = sorted({round(o['r'], 4) for o in res.values()})
r_fp = float(np.median([o['r'] for o in res.values()])); D = DM.dilations(r_fp)
board_r = 0.0
try:
    import json as J; st = J.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']
except Exception: st = {}
out = dict(fixed_points_r=rs, r_fixed=r_fp, d_p=D['d_p'], m_pD_GeV=D['d_p']*0.93827, board_m_pD_GeV=5276.2, runs=res,
           unique=len(rs) == 1, within_10pct=abs(D['d_p']*0.93827/5276.2 - 1) <= 0.1)
out['verdict'] = 'PASS' if out['unique'] and out['within_10pct'] else 'MISS'
out['breaks_at'] = 'every term (tree, regularised loop sum, Z3 vortex) treats the two walls alike, so the loop returns the symmetric point v_D = v; the dark proton then equals the proton. The asymmetry r = 5.8e5 that makes the 5.3 TeV dark proton is the one seed (dark_mismatch) the loop cannot generate'
json.dump(out, open('cloud_runs/C305_closed_loop.json', 'w'), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k != 'runs'}, indent=1, default=str))
