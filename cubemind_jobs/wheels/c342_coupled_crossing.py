"""C342 (PREREG_C342_COUPLED_CROSSING): minimum DM-DE coupling that makes the board's CPL dark energy a non-phantom field. Vectorised over the (c, n) grid."""
import json, numpy as np
Om = 0.1402/0.688**2; w0, wa = -0.7942708333333335, -0.791666666666667; zmax = 2.33
a = np.linspace(1/(1 + zmax), 1, 4001); la = np.log(a)
rde = (1 - Om)*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)); rc0 = Om; tot = rc0*a**-3 + rde
ap = a[np.argmax(rde)]
def beta_max(c, n):
    s = np.where(a < ap, 1 + c*np.clip(ap - a, 0, None)**n, 1.0); rphi = np.maximum(rde, rde.max())*s
    rphi = np.where(a >= ap, rde, rphi)
    Delta = rde - rphi; g = 1 + Delta*a**3/rc0
    if np.any(g <= 0) or np.any(rphi <= 0): return np.inf, None
    opw = -np.gradient(np.log(rphi), la)/3; opw = np.clip(opw, 0, None)
    dphi = np.sqrt(3*opw*rphi/tot); dlng = np.gradient(np.log(g), la)
    m = dphi > 1e-12; b = np.where(m, np.abs(dlng)/np.where(m, dphi, 1), np.where(np.abs(dlng) > 1e-12, np.inf, 0))
    return float(b.max()), dict(dphi_total=float(np.trapezoid(dphi, la)), g_min=float(g.min()), w_phi_min=float((opw - 1).min()))
teeth_cpl = abs(np.gradient(np.log(rde), la)[-1]/-3 - 1 - w0) < 1e-3   # w(today) from the density = w0
rows = []
for n in np.linspace(0.5, 4, 36):
    for c in np.geomspace(1e-4, 1e3, 141):
        b, info = beta_max(c, n)
        if info: rows.append(dict(c=float(c), n=float(n), beta_max=b, **info))
best = min(rows, key=lambda r: r['beta_max'])
out = dict(teeth_cpl_w0=bool(teeth_cpl), a_peak=float(ap), z_cross=float(1/ap - 1), best=best, bound=0.066, verdict='PASS' if best['beta_max'] <= 0.066 else 'MISS', grid=len(rows))
json.dump(out, open('cloud_runs/C342_coupled_crossing.json', 'w'), indent=1); print(json.dumps(out, indent=1))
